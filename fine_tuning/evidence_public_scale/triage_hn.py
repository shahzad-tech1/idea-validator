"""Record unverified lexical leads for HN observations, without labeling them."""

import json
import re
from collections import Counter
from hashlib import sha256

from fine_tuning.dataset import canonical
from fine_tuning.evidence_public_scale import archive_hn, collect

STOP = set(
    "about above after again against also and are around because been before being both but can could did does doing each even from good had has have having here how into just like look more most much need only other out really said same some than that their them then there these they thing this those through time using very want well were what when where which while who will with work would your".split()
)


def terms(text):
    return {s for s in re.findall(r"[a-z][a-z0-9]{3,}", text.lower()) if s not in STOP}


def triage():
    groups, hashes = archive_hn.targets()
    data, _, _ = collect.split_data()
    train = {row["id"]: row for row in data["train"]}
    decisions = []
    for comments in groups.values():
        for comment in comments:
            payload = json.loads(
                train[comment["train_example_id"]]["messages"][1]["content"]
            )
            idea = payload["idea"]["text"]
            overlap = sorted(
                terms(idea.split("Use case: ", 1)[-1]) & terms(comment["text"])
            )
            decisions.append(
                {
                    "observation_id": comment["id"],
                    "train_example_id": comment["train_example_id"],
                    "thread_url": comment["source_url"],
                    "comment_url": comment["url"],
                    "prior_m5_body_sha256": comment["m5_body_sha256"],
                    "idea": idea,
                    "matching_terms": overlap,
                    "disposition": "unverified_lexical_lead"
                    if len(overlap) >= 2
                    else "unverified_no_lexical_lead",
                    "interpretation": "Mechanical word overlap is not semantic relevance, demand evidence, or source verification.",
                }
            )
    if len(decisions) != 300 or len({x["observation_id"] for x in decisions}) != 300:
        raise ValueError("unexpected HN observation coverage")
    return decisions, hashes


if __name__ == "__main__":
    decisions, hashes = triage()
    data = "".join(canonical(item) + "\n" for item in decisions).encode()
    path = archive_hn.OUT / "unverified_triage.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as out:
        out.write(data)
    print(
        json.dumps(
            {
                "count": len(decisions),
                "dispositions": dict(Counter(x["disposition"] for x in decisions)),
                "triage_sha256": sha256(data).hexdigest(),
                "split_sha256": hashes,
            },
            indent=2,
        )
    )
