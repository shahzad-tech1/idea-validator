"""Match source passages against linked briefs without inferring scores."""

import json
import re
from difflib import SequenceMatcher

from fine_tuning.evidence_public_scale import archive_readmes, collect

STOP = set(
    "the and for with from this that your into using are was use can all any has have its our their you not but over each across built based free open source simple project library tool".split()
)
WORD = re.compile(r"[a-z0-9]+", re.I)


def tokens(text):
    return [(m.group().lower(), m.start(), m.end()) for m in WORD.finditer(text)]


def match_passage(candidate):
    idea = candidate["input"]["idea"]["text"].split("Use case: ", 1)[-1]
    source = candidate["input"]["evidence"][-1]["quote"]
    idea_tokens = [t[0] for t in tokens(idea)]
    best = None
    offset = 0
    for line in source.splitlines(keepends=True):
        line_start = offset
        offset += len(line)
        if (
            len(line) > 1000
            or "http" in line
            or line.lstrip().startswith(("```", "|", "<img", "!["))
        ):
            continue
        words = tokens(line)
        if not words:
            continue
        matcher = SequenceMatcher(
            None, idea_tokens, [x[0] for x in words], autojunk=False
        )
        for match in matcher.get_matching_blocks():
            shared = idea_tokens[match.a : match.a + match.size]
            content = [
                w for w in shared if len(w) >= 4 and w not in STOP and not w.isdigit()
            ]
            if match.size < 5 or len(content) < 3:
                continue
            start = line_start + words[match.b][1]
            end = line_start + words[match.b + match.size - 1][2]
            excerpt = source[start:end]
            if (
                len(excerpt) > 350
                or "\n" in excerpt
                or "<" in excerpt
                or ">" in excerpt
            ):
                continue
            rank = (len(content), len(shared), len(excerpt))
            if best is None or rank > best[0]:
                best = (rank, excerpt, shared)
    return best


if __name__ == "__main__":
    for index, candidate in enumerate(collect.rows(archive_readmes.INPUTS)):
        match = match_passage(candidate)
        print(
            json.dumps(
                {
                    "index": index,
                    "id": candidate["train_example_id"],
                    "idea": candidate["input"]["idea"]["text"],
                    "match": match[1] if match else None,
                },
                ensure_ascii=True,
            )
        )
