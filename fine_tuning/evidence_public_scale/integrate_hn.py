"""Integrate selected archived HN self-reports into a new unreviewed draft."""

import html
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit

from fine_tuning.dataset import canonical, training_row, validate_splits
from fine_tuning.evidence_public_scale import archive_hn, collect, integrate_v2
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence, validate_evidence

# Hand-selected passages: one person's opinion, experience, or request, never a population claim.
SELECTED = {
    "3bf6128d04623b7f47ccd0ce": (
        "Of the top ten accounts listed for my name two of them are me.",
        "A commenter reports their personal result from the account-matching tool.",
    ),
    "8bbc81c358b3dcba882201ab": (
        "only to realize most of them were an absolute horror show of IAPs and requiring internet connectivity for no apparent reason.",
        "A commenter describes their experience looking for mobile games; this is one opinion.",
    ),
    "3cac86604f5200b4fcccb4de": (
        "making all the text in the code regions extremely blurry.",
        "A commenter reports a display issue when using the font comparison tool; it is not independently reproduced.",
    ),
    "fbbbd7e4f5d63fecd6966073": (
        "My main usecase for find is not only finding files, but to do actions on them through -exec.",
        "A commenter describes a personal command-line workflow.",
    ),
    "ec1399a508d17978f2ded1be": (
        "Tried registering, but the password input in the Android app doesn't support pasting text",
        "A commenter reports a registration issue; it is not independently reproduced.",
    ),
    "a4b3f68888b62a6aec869cd2": (
        "the listing for the company I work for has a wildly inaccurate tech stack",
        "A commenter alleges an inaccurate company listing; the claim is not independently verified.",
    ),
    "f7756a7870fa4bb151796531": (
        "the CSS is a bit janky with multiple scrollbars at least on Firefox.",
        "A commenter reports a browser display issue; it is not independently reproduced.",
    ),
    "e84c1152c557fb841b2c154d": (
        "Had in mind to build something like this for quite some time to quickly explore undocumented APIs",
        "A commenter describes interest in exploring undocumented APIs.",
    ),
    "a963afa94d290abdcaa9b2eb": (
        "Obsidian is by far the best — it's become my personal journal, my knowledge base, a quick and dirty blog, a place to keep loose notes.",
        "A commenter reports personal uses and a favorable opinion of Obsidian.",
    ),
    "2fc50a861d523afbd4631a2d": (
        "Started running into problems where because I didn't have visibility on the battery level they would die on me during focused work or meetings",
        "A commenter reports a personal headphone battery visibility problem.",
    ),
    "c267efadd3bb9c097df02a24": (
        "I wonder if the nature of embedding the bug reports in the repo makes it largely inaccessible to your typical QA and support personnel",
        "A commenter raises a possible accessibility limitation; it is a question, not an established defect.",
    ),
    "c06d4b607b91bf897b48fdf1": (
        "Not sure if I'm getting unlucky or the results are cached but quite a few of the streamers who popped up were offline.",
        "A commenter reports an uncertain observation while trying the service.",
    ),
    "8c24f3161e2eee6e69c91a78": (
        "Please release a simple playable demo. The video is enough to intrigue me, but not enough to get me to buy.",
        "A commenter requests a demo and describes their own purchase consideration.",
    ),
    "2eb0ac7352d539e9c3a974e4": (
        "Would love to see support for TypeScript as well.",
        "A commenter requests a TypeScript feature.",
    ),
    "9e85445eeac865558a57c131": (
        "The main thing that confuses me with age so far is it feels like there's no way to have private keys that are automatically detected and also encrypted on disk.",
        "A commenter expresses uncertainty about a key-management limitation; the limitation is not independently established.",
    ),
}


def decisions():
    archive_report = archive_hn.verify()
    observations = {
        o["id"]: o for values in archive_hn.targets()[0].values() for o in values
    }
    receipts = collect.rows(archive_hn.RECEIPTS)
    matches = {}
    for receipt in receipts:
        if receipt.get("kind") != "thread" or receipt.get("outcome") != "archived":
            continue
        for result in receipt["comment_results"]:
            matches[result["observation_id"]] = (receipt, result)
    report = []
    for key, obs in observations.items():
        record = {
            "observation_id": key,
            "train_example_id": obs["train_example_id"],
            "comment_url": obs["url"],
            "thread_url": obs["source_url"],
        }
        match = matches.get(key)
        if match:
            receipt, result = match
            record.update(
                archive_sha256=receipt["raw_sha256"], verification=result["outcome"]
            )
        else:
            record["verification"] = "not_refetched"
        if key in SELECTED:
            if (
                not match
                or match[1]["outcome"] != "matched_normalized_text_and_attribution"
            ):
                raise ValueError("selected comment has not been verified: " + key)
            quote, reason = SELECTED[key]
            raw = (
                archive_hn.OUT / "bodies" / (receipt["raw_sha256"] + ".body")
            ).read_bytes()
            thread = json.loads(raw.decode("utf-8"))
            comment_id = urlsplit(obs["url"]).query.removeprefix("id=")
            child = next(
                x for x in thread["children"] if str(x.get("id")) == comment_id
            )
            if quote not in obs["text"] or quote not in html.unescape(
                child.get("text", "")
            ):
                raise ValueError(
                    "selected quotation is not present in original comment text: " + key
                )
            record.update(
                disposition="selected",
                quote=quote,
                reason=reason,
                author=obs["author"],
                published=obs["published"],
                retrieved_utc=receipt["retrieved_utc"],
                scope="HTML entities decoded; personal experience or opinion, not evidence of population demand or independent fact.",
            )
        else:
            record.update(
                disposition="not_selected",
                reason="No passage has been selected for integration; relevance is not adjudicated.",
            )
        report.append(record)
    if len(report) != 300 or not set(SELECTED).issubset(observations):
        raise ValueError("unexpected HN observation set")
    return report, archive_report


def integrate(splits):
    base = integrate_v2.integrate(splits)
    report, archive_report = decisions()
    train = {row["id"]: row for row in splits["train"]}
    for item in report:
        if item["disposition"] != "selected":
            continue
        row = train[item["train_example_id"]]
        if row["origin"] != "m9_rule_teacher" or row.get("hand_checked"):
            raise ValueError("selected row is not an unchecked scorer draft")
        payload = json.loads(row["messages"][1]["content"])
        payload["evidence"].append(
            {
                "card_id": row["id"],
                "evidence_id": "hn:" + item["observation_id"],
                "quote": item["quote"],
                "source": "hackernews_comment",
                "platform": "hackernews",
                "url": item["comment_url"],
                "retrieved_at": item["retrieved_utc"],
            }
        )
        request = ScoreRequest.model_validate(payload)
        if len(validate_evidence(request.evidence)) != len(request.evidence):
            raise ValueError("duplicate evidence source")
        answer = score_evidence(request)
        messages = [
            dict(row["messages"][0]),
            {"role": "user", "content": canonical(payload)},
            {"role": "assistant", "content": canonical(answer.model_dump(mode="json"))},
        ]
        replacement = training_row(row["id"], row["origin"], messages)
        row.clear()
        row.update(replacement)
    validate_splits(splits)
    data = "".join(canonical(item) + "\n" for item in report).encode()
    return {
        "readme_selection": base,
        "hn_selected": len(SELECTED),
        "hn_archive_summary": archive_report,
        "hn_assessment_sha256": sha256(data).hexdigest(),
        "hn_receipts_sha256": sha256(archive_hn.RECEIPTS.read_bytes()).hexdigest(),
        "selection_code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    report, archive = decisions()
    path = archive_hn.OUT / "assessment.jsonl"
    with path.open("xb") as out:
        out.write("".join(canonical(item) + "\n" for item in report).encode())
    print(
        json.dumps(
            {
                "dispositions": dict(Counter(x["disposition"] for x in report)),
                "verification": dict(Counter(x["verification"] for x in report)),
                "archive": archive,
            },
            indent=2,
        )
    )
