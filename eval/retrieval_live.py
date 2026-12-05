"""Record live retrieval alongside original and conservative snapshot baselines.

No relevance labels are inferred from model similarities. Review this artifact
before reporting precision, which requires separate relevance judgments.
"""

import json
import os
import time
from pathlib import Path

import httpx

import services.workflow_providers as providers
from services.knowledge.semantic import encoder
from services.shared.schemas import SearchRequest

CASES = [
    ("student_team", "What opportunities exist for helping university students find compatible teammates for course projects?"),
    ("passwords", "A self hosted password manager for small business teams"),
    ("solar", "Solar panel fault detection for commercial rooftop installations"),
    ("health", "Remote blood glucose monitoring for patients with diabetes"),
    ("ambiguous", "A bank fraud detection service for credit card transactions"),
    ("unsupported", "Quantum whale translation for underwater lawyers"),
]


def main():
    output = []
    model_path = os.environ["KB_EMBEDDING_PATH"]
    dynamic = os.environ.pop("KB_DYNAMIC_DB", None)
    os.environ.pop("KB_EMBEDDING_PATH")
    relevant, terms = providers.retrieval_relevant, providers.retrieval_terms
    try:
        for name, query in CASES:
            request = SearchRequest(query=query)
            providers.retrieval_relevant = lambda query_terms, text: bool(query_terms & providers.relevance_tokens(text))
            providers.retrieval_terms = providers.niche_tokens
            original = providers.search_cards(request)
            providers.retrieval_relevant, providers.retrieval_terms = relevant, terms
            filtered = providers.search_cards(request)
            started = time.monotonic()
            response = httpx.post("http://localhost:8005/search", json=request.model_dump(), timeout=180)
            response.raise_for_status()
            completed = response.json()
            seconds = time.monotonic() - started
            vector = encoder(model_path).encode(query)
            for item in completed["results"]:
                item["semantic_similarity"] = float(vector @ encoder(model_path).encode(item["quote"]))
            output.append({"case": name, "query": query,
                           "original": original.model_dump(mode="json"),
                           "conservative": filtered.model_dump(mode="json"),
                           "completed": completed, "latency_seconds": seconds,
                           "assessment_status": "requires independent relevance labeling"})
            print(name, "sources", len(completed["results"]), "seconds", round(seconds, 2), flush=True)
        Path("/tmp/retrieval-live.json").write_text(json.dumps(output, indent=2), encoding="utf-8")
    finally:
        providers.retrieval_relevant, providers.retrieval_terms = relevant, terms
        os.environ["KB_EMBEDDING_PATH"] = model_path
        if dynamic:
            os.environ["KB_DYNAMIC_DB"] = dynamic


if __name__ == "__main__":
    main()
