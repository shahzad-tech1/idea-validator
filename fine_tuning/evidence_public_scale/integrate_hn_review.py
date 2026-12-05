"""Item-by-item agent review of the 285 previously unselected HN comments."""

import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit

from fine_tuning.dataset import canonical, training_row, validate_splits
from fine_tuning.evidence_public_scale import archive_hn, collect, integrate_hn
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence, validate_evidence

# One code per prior not-selected observation, in prior assessment order.
# The bound prior assessment hash and exhaustive checks prevent silent drift.
BATCHES = [
    """g q p f a g f p q p r d f d g q q r r q
       p f f p p p q p q q f r q t r g r q q g
       a q g d q q r p d a""",
    """a d g p r d f f q r d g r f r f r g q f
       q g d q q g p f q q p g f g r f f r g p
       f g p q p q p r d t""",
    """q p g a q f f q r r p a p f f f d p f q
       q q p f p q p r f f f a g p g g p r p t
       g q p p q f f d r r""",
    """q p f f q p f f p d g f p p p p r f q a
       q f r q f q p p p p f p p q p f f r f q
       q q p d f r p q d p""",
    """p d g r p r a p q f q q f p r p q f g r
       r r f g f g q q p q p q q p a a p d g r
       d r r p f r d q q a""",
    """r r r q d d g p f p g p q p p p d p f q
       d a a p p q d q g a q f d a p""",
]

REASONS = {
    "g": "General reaction or social remark; it does not identify a specific scoring-relevant observation.",
    "q": "A question or uncertainty, rather than evidence that an answer or a condition is true.",
    "p": "A commenter gives an opinion or interpretation; it does not establish an independent fact.",
    "f": "A commenter offers specific feedback, request or reported issue; the claim is not independently verified.",
    "r": "A commenter describes an individual experience, preference or intended use; it is not population evidence.",
    "d": "A source-associated description or technical explanation; it does not independently establish outcomes.",
    "a": "A reference to another source, resource or alternative; the linked material is not independently assessed here.",
    "t": "The comment is tangential or lacks enough context to support a specific assessment of the linked idea.",
}

# Exact decoded source passages chosen because their connection and qualification
# survive excerpting. No selected passage creates a scored label.
ADDITIONAL = {
    "653b53568f50114bfaf06a5c": (
        "What I don't want is some library accessing sites",
        "One commenter expresses a consent preference about preloading.",
    ),
    "e72dec9021cdaed02e45e65e": (
        "Though the only thing I think needs improvement is the outlining ability - it does not feel very intuitive in Obsidian.",
        "A self-described user reports an outlining concern.",
    ),
    "c8438ecb26bdbf08d75ee15a": (
        "I'm a vegetarian so this chicken won't work",
        "One commenter describes a dietary need encountered while using the meal planner.",
    ),
    "9f5fdba59f09199355725253": (
        "I'd prefer ordinary `git pull/push/fetch/merge` to seamlessly handle syncing bugs around.",
        "A commenter expresses a preference for integrating bug sync with ordinary git commands.",
    ),
    "eddc9e13b97d19cb40154dc6": (
        "age's CLI is so much nicer and easier to integrate than gpg's.",
        "A commenter offers a comparative opinion about two command-line interfaces.",
    ),
    "ca6166587346363fb6836421": (
        "It took me almost an hour to find a bullshit-free solitaire game in the Play Store.",
        "A commenter reports time spent finding an ad-free game; the time is not independently verified.",
    ),
    "9cda9e95d0df585b8420b5ea": (
        "When opening the help menu, it wasn't obvious how to close it",
        "A commenter reports difficulty with the help menu.",
    ),
    "fffebc53b2e60ef35860cc0c": (
        "Only criticism I would say is to add some directions if possible",
        "A commenter requests clearer game directions.",
    ),
    "a5c2d02af37723ab7ee139ea": (
        "I would suggest making submitting a book easier through an online form",
        "A commenter requests an easier book submission workflow.",
    ),
    "862e9b1d678c2ba929c849bc": (
        "I never could figure out how I'd get companies to be up front and honest about that information.",
        "A commenter describes uncertainty about collecting reliable company culture information.",
    ),
    "1c1f415e19e49c1ea3d52b1c": (
        "the only results it returned are apples and cherries.",
        "A commenter reports limited local produce results; the claim is not independently checked.",
    ),
    "ef174cc485418dd1335bfdaf": (
        "Only one was actually anywhere near my zipcode",
        "A commenter reports location relevance problems; the claim is not independently checked.",
    ),
    "6c0896ddd5954cc89bfbb28f": (
        "it took me a long time to actually grok what the whole protocol was and how it worked",
        "A commenter describes difficulty learning WebRTC.",
    ),
    "c79eee0a636faaab389364d1": (
        "Took me some time to figure out that I should click slightly outside of the buttons to get the code",
        "A commenter reports difficulty discovering the click target.",
    ),
    "255cd4dd78b1fa2f9cb08a92": (
        "The first exercise seems to have lowercase/uppercase issue",
        "A commenter reports a filename case issue in an exercise; it is not independently reproduced.",
    ),
    "7e6ca7cd91740bd97579a581": (
        "there are only a few specific spots where you can actually see the world",
        "A commenter describes an apparent limitation of the interactive view.",
    ),
    "09c4294667e35ad7552507a2": (
        "I already take notes via a Bash script.",
        "A commenter describes an existing personal notes workflow.",
    ),
    "20ffa4c0f78c25fc7811c98d": (
        "Does it support Markdown? That's what I find lacking in many of these PM tools",
        "A commenter expresses a preference about formatting in project management tools.",
    ),
}

# Contiguous, decoded source excerpts include the qualifications and immediate
# context needed to interpret each observation. The earlier fragments are kept
# above as historical selection anchors; these are the passages integrated.
CONTEXT = {
    "653b53568f50114bfaf06a5c": "What I don't want is some library accessing sites without my permission. I usually place mouse over links to see what URL it points to and I sometimes do not wish to click.",
    "e72dec9021cdaed02e45e65e": "Though the only thing I think needs improvement is the outlining ability - it does not feel very intuitive in Obsidian. This is the reason I use LogSeq along with Obsidian.",
    "c8438ecb26bdbf08d75ee15a": "Then I see the meals generated and I think, well, I'm a vegetarian so this chicken won't work, but then BAM I see the vegetarian button.",
    "9f5fdba59f09199355725253": "The one thing that I'm not sure about is the separate `git bug push/pull` commands. I guess it makes sense, but I'd prefer ordinary `git pull/push/fetch/merge` to seamlessly handle syncing bugs around.",
    "eddc9e13b97d19cb40154dc6": "age has been an alternative plugin to gpg for transparent file encryption and decryption for the chezmoi dotfile manager for a couple of years now. age's CLI is so much nicer and easier to integrate than gpg's.",
    "ca6166587346363fb6836421": "It took me almost an hour to find a bullshit-free solitaire game in the Play Store. It took exactly 3 seconds here.",
    "9cda9e95d0df585b8420b5ea": "When opening the help menu, it wasn't obvious how to close it (I think the only way is by pressing '?')",
    "fffebc53b2e60ef35860cc0c": "Only criticism I would say is to add some directions if possible, even though for most people it's common sense it took me a little while to figure out I needed to use my keyboard :P.",
    "a5c2d02af37723ab7ee139ea": "I would suggest making submitting a book easier through an online form, though. The process of forking, editing a raw JSON file, and submitting a pull request seems a little primitive, and has a high cost to those who want to contribute.",
    "862e9b1d678c2ba929c849bc": "I almost built a slightly similar website as a side project, but never found the time to actually do it. The idea was similar (to include the tech stack and benefits), but I was going to focus entirely on work culture and communication as the differentiator to other job boards. I never could figure out how I'd get companies to be up front and honest about that information.",
    "1c1f415e19e49c1ea3d52b1c": "No, not quite accurate -- the only results it returned are apples and cherries. Apples are 100% correct. Cherries are not. And there are a plethora of squashes and pumpkins recently harvested, as we just had our first frost last week, so the list is clearly incomplete.",
    "ef174cc485418dd1335bfdaf": "I put in my Southern Indiana zip code and got 12 results back. Only one was actually anywhere near my zipcode (or even in my state). The rest were anywhere from 200 - 500 miles away.",
    "6c0896ddd5954cc89bfbb28f": "I remember working on a simple peer-peer chat using WebRTC [1] and it took me a long time to actually grok what the whole protocol was and how it worked, even with off-the-shelf libraries available. This would have saved me so much time!",
    "c79eee0a636faaab389364d1": "Took me some time to figure out that I should click slightly outside of the buttons to get the code (highlighting is barely visible on my MBP screen).",
    "255cd4dd78b1fa2f9cb08a92": "The first exercise seems to have lowercase/uppercase issue where it expects 01-HelloWorld-solution.js but the file is actually named 01-helloWorld-solution.js.",
    "7e6ca7cd91740bd97579a581": 'It isn\'t quite what I expected from the idea of "street view" though; it definitely has a very full map, but it seems like there are only a few specific spots where you can actually see the world (i.e. the "street view" part versus the "Google Maps" part), and it seems like there isn\'t any way to move when in the "world" view compared to the "map" view.',
    "09c4294667e35ad7552507a2": 'My approach is similar. I already take notes via a Bash script. I configure a particular "label" for any todos and (essentially) just grep for them, excluding those that are crossed out (with Markdown tildes).',
    "20ffa4c0f78c25fc7811c98d": "Does it support Markdown? That's what I find lacking in many of these PM tools - they either use some custom, complicated markup, or wysiwyg, which makes it hard to format text properly and copy and paste text.",
}
if set(CONTEXT) != set(ADDITIONAL):
    raise ValueError("context coverage differs from selected observations")


def decisions():
    previous, archive = integrate_hn.decisions()
    remaining = [x for x in previous if x["disposition"] == "not_selected"]
    codes = [code for batch in BATCHES for code in batch.split()]
    order_hash = sha256(
        "\n".join(x["observation_id"] for x in remaining).encode()
    ).hexdigest()
    if (
        len(remaining) != 285
        or len(codes) != 285
        or set(codes) - set(REASONS)
        or order_hash
        != "6a2a7c01d2978741f4b70f8339ad86ff818d2fae54828683da96a95946cbe888"
    ):
        raise ValueError(
            f"bad review coverage: {len(remaining)} records, {len(codes)} decisions"
        )
    observations = {
        o["id"]: o for group in archive_hn.targets()[0].values() for o in group
    }
    triage = {
        r["observation_id"]: r
        for r in collect.rows(archive_hn.OUT / "unverified_triage.jsonl")
    }
    receipts = {
        r["request_url"]: r
        for r in collect.rows(archive_hn.RECEIPTS)
        if r.get("outcome") == "archived"
    }
    result = []
    for item, code in zip(remaining, codes, strict=True):
        key = item["observation_id"]
        obs = observations[key]
        receipt = receipts[obs["request_url"]]
        entry = {
            **item,
            "idea": triage[key]["idea"],
            "observed_text": obs["text"],
            "review_method": "agent read of linked idea and normalized comment; archive verified",
            "assessment_code": code,
            "assessment_reason": REASONS[code],
            "disposition": "additional_selected"
            if key in ADDITIONAL
            else "reviewed_not_selected",
        }
        # The prior reason described an unadjudicated, unselected record and
        # contradicts this completed review, especially for selected records.
        entry.pop("reason", None)
        if key in ADDITIONAL:
            _, reason = ADDITIONAL[key]
            quote = CONTEXT[key]
            raw = (
                archive_hn.OUT / "bodies" / (receipt["raw_sha256"] + ".body")
            ).read_bytes()
            root = json.loads(raw.decode("utf-8"))
            cid = urlsplit(obs["url"]).query.removeprefix("id=")
            child = next(c for c in root["children"] if str(c.get("id")) == cid)
            if quote not in obs["text"] or quote not in collect.clean(
                child.get("text")
            ):
                raise ValueError(
                    "selected text absent from original and archived comment: " + key
                )
            entry.update(
                quote=quote,
                selection_reason=reason,
                author=obs["author"],
                published=obs["published"],
                retrieved_utc=receipt["retrieved_utc"],
                quote_normalization="HTML tags removed, entities decoded, whitespace collapsed",
            )
        result.append(entry)
    if {
        r["observation_id"] for r in result if r["disposition"] == "additional_selected"
    } != set(ADDITIONAL):
        raise ValueError("missing selected observation")
    return result, archive


def integrate(splits):
    base = integrate_hn.integrate(splits)
    report, _ = decisions()
    train = {row["id"]: row for row in splits["train"]}
    for item in report:
        if item["disposition"] != "additional_selected":
            continue
        row = train[item["train_example_id"]]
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
    data = "".join(canonical(x) + "\n" for x in report).encode()
    return {
        "previous_public_evidence": base,
        "additional_hn_observations": len(ADDITIONAL),
        "agent_reviewed_observations": len(report),
        "review_sha256": sha256(data).hexdigest(),
        "prior_assessment_sha256": sha256(
            (archive_hn.OUT / "assessment.jsonl").read_bytes()
        ).hexdigest(),
        "selection_code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    report, _ = decisions()
    output = archive_hn.OUT / "relevance_review_context_corrected_v2.jsonl"
    with output.open("xb") as stream:
        stream.write("".join(canonical(x) + "\n" for x in report).encode())
    print(
        json.dumps(
            {
                "reviewed": len(report),
                "assessment_codes": dict(Counter(x["assessment_code"] for x in report)),
                "dispositions": dict(Counter(x["disposition"] for x in report)),
            },
            indent=2,
        )
    )
