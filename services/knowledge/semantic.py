"""Offline MiniLM sentence embeddings with a persistent, model-keyed cache."""

from __future__ import annotations

import os
import re
import sqlite3
from functools import lru_cache
from hashlib import sha256
from importlib import import_module
from pathlib import Path
from threading import Lock

from services.knowledge.cards import Card
from services.knowledge.retrieval import RetrievalHit
from services.shared.schemas import EvidenceItem

MAX_PASSAGES_PER_CARD = 8
MAX_CANDIDATE_CARDS = 128


class Encoder:
    def __init__(self, path: str):
        ort = import_module("onnxruntime")
        Tokenizer = import_module("tokenizers").Tokenizer

        root = Path(path)
        self.version = sha256((root / "model.onnx").read_bytes()).hexdigest()
        options = ort.SessionOptions()
        options.intra_op_num_threads = 2
        self.session = ort.InferenceSession(str(root / "model.onnx"), options,
                                           providers=["CPUExecutionProvider"])
        self.tokenizer = Tokenizer.from_file(str(root / "tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=256)
        self.tokenizer.enable_padding()
        self.lock = Lock()

    def encode(self, text: str):
        np = import_module("numpy")

        with self.lock:
            item = self.tokenizer.encode(text)
            values = {"input_ids": np.array([item.ids], dtype=np.int64),
                      "attention_mask": np.array([item.attention_mask], dtype=np.int64),
                      "token_type_ids": np.array([item.type_ids], dtype=np.int64)}
            outputs = self.session.run(None, {key: values[key] for key in
                                             (field.name for field in self.session.get_inputs())})[0]
        mask = values["attention_mask"][..., None]
        vector = (outputs * mask).sum(axis=1)[0] / max(mask.sum(), 1)
        return (vector / max(np.linalg.norm(vector), 1e-12)).astype(np.float32)


@lru_cache(maxsize=1)
def encoder(path: str) -> Encoder:
    return Encoder(path)


def passages(text: str, query_terms: set[str] | None = None) -> list[str]:
    from services.workflow_providers import relevance_tokens

    # Preserve exact substrings, including original source punctuation.
    boundaries = [0] + [match.end() for match in re.finditer(r"[.!?]\s+|<p>", text)]
    candidates = list(dict.fromkeys(quote for start in boundaries
                                    if (quote := text[start:start + 280]).strip()))
    if len(candidates) <= MAX_PASSAGES_PER_CARD:
        return candidates
    # Always embed the opening passage so a strong paraphrase needs no literal
    # overlap. Fill the remaining budget by overlap, breaking ties in source order.
    terms = query_terms or set()
    ranked = sorted(enumerate(candidates[1:], 1),
                    key=lambda item: (-len(terms & relevance_tokens(item[1])), item[0]))
    return [candidates[0]] + [quote for _, quote in ranked[:MAX_PASSAGES_PER_CARD - 1]]


def search(query: str, cards: list[Card], top_k: int) -> list[RetrievalHit]:
    if top_k <= 0 or not cards:
        return []

    np = import_module("numpy")
    from services.workflow_providers import relevance_tokens, retrieval_terms

    query_terms = retrieval_terms(query)
    # Scan lexical signals without encoding the full input corpus. Stable input
    # order resolves ties, including cards with no literal query overlap.
    candidates = sorted(((card, len(query_terms & relevance_tokens(card.text))) for card in cards),
                        key=lambda item: -item[1])[:MAX_CANDIDATE_CARDS]
    model = encoder(os.environ["KB_EMBEDDING_PATH"])
    cache_path = os.getenv("KB_VECTOR_DB", "/tmp/knowledge/vectors.sqlite3")
    Path(cache_path).parent.mkdir(parents=True, exist_ok=True)
    query_vector = model.encode(query)
    ranked = []
    with sqlite3.connect(cache_path, timeout=30) as database:
        database.execute("CREATE TABLE IF NOT EXISTS vectors (key TEXT PRIMARY KEY, value BLOB NOT NULL)")
        for card, overlap in candidates:
            best_score, best_quote = -1.0, ""
            for quote in passages(card.text, query_terms):
                key = sha256((model.version + quote).encode()).hexdigest()
                row = database.execute("SELECT value FROM vectors WHERE key=?", (key,)).fetchone()
                if row:
                    vector = np.frombuffer(row[0], dtype=np.float32)
                else:
                    vector = model.encode(quote)
                    database.execute("INSERT OR IGNORE INTO vectors VALUES (?, ?)", (key, vector.tobytes()))
                similarity = float(vector @ query_vector)
                if similarity > best_score:
                    best_score, best_quote = similarity, quote
            # Conservative default; evaluation must distinguish retrieval
            # similarity from proof of demand or any scoring judgment.
            # Require a second topic signal for marginal semantic matches.
            # Strong paraphrases can qualify without literal word overlap.
            supported = len(query_terms) <= 2 or overlap >= 2 or best_score >= 0.65
            if supported and best_score >= float(os.getenv("KB_SEMANTIC_MIN", "0.5")):
                ranked.append(RetrievalHit(card, best_score, EvidenceItem(
                    evidence_id=card.card_id + "#" + sha256(best_quote.encode()).hexdigest()[:16],
                    card_id=card.card_id, quote=best_quote, source=card.source,
                    url=card.url, retrieved_at=card.retrieved_at,
                    published_at=card.published_at)))
    return sorted(ranked, key=lambda hit: (-hit.score, hit.card.card_id))[:top_k]
