"""Select additional archived YC descriptions and create an isolated v3 dataset."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from fine_tuning.dataset import canonical, jsonl, training_row, validate_splits
from fine_tuning.evidence_public_scale.collect import canonical as url_key
from fine_tuning.evidence_public_scale.collect import rows, split_data
from fine_tuning.evidence_public_scale.yc_alternative.build import HERE, sha
from fine_tuning.evidence_public_scale.yc_alternative.build import SELECT as PREVIOUS
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence, validate_evidence

SOURCE = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v2"
DEST = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v3"
LEDGER = HERE / "assessment-v3.jsonl"

# Exact passages selected from the named record, with no implied validation of
# performance, demand, safety or present-day availability.
PICKS = {
    "cda53ea43e7880b9cc0caf06": (
        "long_description",
        "Wevorce brings them together to work with a specially-trained attorney-mediator who guides the couple through a defined, but fully customized, settlement process.",
    ),
    "f91e9ff51b07c24a1a08c828": (
        "long_description",
        "Profig provides transcriptions, call tracking, voice broadcasting, CRM integration and other custom features to businesses.",
    ),
    "a79591b1e34e22251cf630df": (
        "long_description",
        "Everyme is the private social network.",
    ),
    "3f5e84d60920b4cf904adac1": (
        "long_description",
        "Mattermark collects and organizes comprehensive information on the world’s fastest growing companies.",
    ),
    "be6b0192de3979cabc2c5d83": (
        "long_description",
        "SoundFocus is a San Francisco, CA-based startup creating the next generation of personalized mobile audio products.",
    ),
    "90895cb75e20d2ba9f1e9054": (
        "long_description",
        "Ark.com is a search engine for people.",
    ),
    "c88c0e68662db3fdb1144932": (
        "long_description",
        "URX empowers publishers to monetize mobile content and enables advertisers to drive mobile commerce.",
    ),
    "cc23e3f538d449a3e0c1d0b5": (
        "long_description",
        "Shoobs is the leading destination to discover and book great urban culture events in the UK",
    ),
    "a886e348c23ecdbe6b012c98": (
        "long_description",
        "Curated by in-house dietitians, Zesty works with hundreds of\nthe best Bay Area restaurants",
    ),
    "d0ed190ddd53388f770828fc": (
        "long_description",
        "With one simple integration, Chargehound automates your entire dispute process.",
    ),
    "80496910a034860a8eb1aa72": (
        "long_description",
        "CrowdMed is an innovative healthcare startup harnessing the wisdom of crowds to help solve complicated medical cases more quickly and efficiently.",
    ),
    "84b04827d382352eedfcdff2": (
        "long_description",
        "One Degree is a technology driven nonprofit organization that helps individuals and families access the resources they need",
    ),
    "66fb76ff8611ff7f1ff52666": (
        "long_description",
        "Turn your smart phone into the ultimate push to talk walkie-talkie with TiKL.",
    ),
    "f67d7e9cdaa409555fb38c54": (
        "one_liner",
        "Real-time visibility into critical apps and services all in one place.",
    ),
    "f3215caadcb82f23df705bdf": (
        "long_description",
        "Layer By Layer is an online marketplace for the buying, selling, and sharing of printable 3D designs.",
    ),
    "6253c0b2537416442fc8be1f": (
        "long_description",
        "Kickstarter for physical products. Shop exclusive product launches.",
    ),
    "e543b57b991d691bee8f078b": (
        "long_description",
        "Custora is an advanced segmentation platform designed to help online retailers better understand and market to their customers.",
    ),
    "1da718f5994fafec137e0ebf": (
        "long_description",
        "VaycayHero has vacation rentals in major vacation destinations in the US and Mexico.",
    ),
    "7b58a8f136ce6a95adc67747": (
        "long_description",
        "Compose is a fully-managed platform used by developers to deploy, host, and scale databases",
    ),
    "7a9e88ff167cf603129fa1e3": (
        "long_description",
        "Our technology enables li-ion batteries to charge extremely fast while retaining long cycle life using smart control algorithms.",
    ),
    "48c32aebba1acf53c1468bf7": (
        "long_description",
        "Sift dynamically prevents fraud and abuse",
    ),
    "7f36ebc5eb1bbc15fd246197": (
        "long_description",
        "Plivo's platform helps businesses create and deploy Voice AI Agents for various roles like customer support, marketing engagement, lead qualification including channels like WhatsApp, Chat & SMS.",
    ),
    "4b09e6d7149d255040184cf9": (
        "long_description",
        "EasyPost is the missing API that makes it quick and painless to integrate shipping into your application.",
    ),
    "8b48a884bcbf6aaaf9253267": (
        "long_description",
        "ReadyForZero creates online financial tools for managing debt automatically.",
    ),
    "793f122ddbfefa7da9b656cd": (
        "one_liner",
        "The best way to communicate with users around downtime.",
    ),
    "96abab2f9733a899104a0b7b": (
        "long_description",
        "Exec is a house cleaning service that users can book from their iPhone or the web in real-time.",
    ),
    "cad443e6e9f731a84186c8e5": (
        "long_description",
        "The Recurse Center is a self-directed, educational retreat for people who want to get better at programming",
    ),
    "712c20d8bccd7215f4676f02": (
        "long_description",
        "Tremendous is a payouts platform for businesses to send money and gift cards to anyone, anywhere.",
    ),
    "5880fb8c52b375e273e7cf9f": (
        "long_description",
        "Posmetrics provides innovative iPad-based customer feedback surveys",
    ),
    "dc24fa65064f8ed57cdb9d33": (
        "long_description",
        "Tilt is a technology company that makes it easy for groups and communities to collect, fundraise, or pool money securely and effectively online.",
    ),
    "74c985c16993623b0f9e6a8f": (
        "long_description",
        "We're creating digital toys and tools that empower kids to create, learn & share their ideas through play.",
    ),
    "d7af01cfe5b667b735e1ac34": (
        "long_description",
        "userfox is a SaaS product that helps companies improve user retention through welcome, inactivity and custom trigger based emails.",
    ),
    "0a7edfc0117f5ec5182b1be4": (
        "long_description",
        "Everyday.me is an automatic journal that helps you to record your life and store it forever.",
    ),
    "f89f35a0e397ead8a89c8e3b": (
        "long_description",
        "discovering consumer photos and videos, both with visual and text search",
    ),
    "1d487a671f9d360416ff3fd5": (
        "long_description",
        "Etleap is an ETL solution for creating perfect data pipelines from day one.",
    ),
    "a00acdcb45e0bec81995fd3b": (
        "long_description",
        "we automate and simplify your payroll, benefits, and",
    ),
    "5aca333a00d902f6d77a61f4": (
        "long_description",
        "Simperium is a Y Combinator-funded company that builds a platform for syncing content among people and their devices.",
    ),
    "6a9ea81b1ee248f953cbeba8": (
        "long_description",
        'AirPair accelerates software development by "pairing” experts with your engineers in real-time via video and screen sharing',
    ),
    "1553e3a828039f1f783a131c": (
        "long_description",
        "TerrAvion provides high revisit rate aerial imagery for agriculture.",
    ),
    "6243317204c5572e83f2e4d8": (
        "long_description",
        "With Leaky, we let you compare both prices and personalized quality scores for the largest insurers in the US.",
    ),
    "15debab0c7b05f28d87a3e10": (
        "long_description",
        "99dresses allows women all across the U.S. to buy, sell & trade fashion",
    ),
    "b03b399ca1959117a97121b4": (
        "long_description",
        "Bitnami has automated the ability to package, deploy and maintain applications",
    ),
    "5618ec5810a14f8fc547babb": (
        "one_liner",
        "Platform for the greatest products from the past, present and future.",
    ),
    "a3f4db035fd4ed3a6467f2c5": (
        "long_description",
        "Kicksend is a web, mobile and desktop app that provides an easy solution for printing and sending photographs.",
    ),
    "e53d2db8d55acae4e3ac6989": (
        "one_liner",
        "Machine Learning personalization for dynamic digital properties",
    ),
    "85daf5b1ebbd3bb42bdd9c70": (
        "long_description",
        "We are a try before you buy service for consumer electronics.",
    ),
    "ca54cb11e849f55ac2b5f21f": (
        "long_description",
        "MicroEval will help you create modern, helpful performance reviews.",
    ),
    "c6aab402a73894766df9ef6b": (
        "long_description",
        "Merkle Loyalty Solutions, formerly 500friends,  is a leader in customer loyalty marketing solutions.",
    ),
    "cab4bd7893cfd4a6cc9e1b1a": (
        "long_description",
        "We help everyone invest in startups that they care about.",
    ),
    "e6363e17b7c67861e1b2395c": (
        "long_description",
        "Apigy is the developer of Lockitron, a device which can lock and unlock deadbolt locks via remote control or a mobile device.",
    ),
    "bdbfb1ba5fa2a0871603a5d9": (
        "one_liner",
        "Cratejoy is the platform for subscriptions",
    ),
    "8b136b3189e604978d89523a": (
        "long_description",
        "Airware offers commercial drone solutions",
    ),
    "130cbe0ca068d1e32d298814": (
        "long_description",
        "Screenhero lets you screen share any application with anyone, no matter where they are.",
    ),
    "7191aa79d7848b969d8a4297": (
        "long_description",
        "equip sales and marketing teams with custom B2B lead data",
    ),
}

EXCLUDED = {
    "3f15b4107cc0db45aef29f7e": "Long description describes Moki.TV, a different product; one-liner includes an unverified acquisition.",
    "e84b79a7b303d2383d37e8e0": "Backlift idea and Brace description may describe different products; relationship unverified.",
    "eba6ba3c8b9d51c1bd20065b": "Truncated idea only specifies a native client and acquisition; long description does not establish that client.",
    "493d9f34ddb3bd508cf6f3a2": "Idea only states an acquisition; available product description does not verify it.",
    "d95f6ea6bff8bad440ac6ed6": "Truncated one-liner and empty long description.",
    "a83f851446c69d8c0afd950a": "Idea primarily states an acquisition; long description does not verify it.",
    "1a35970e55695c3579c26367": "Truncated one-liner and empty long description.",
    "3b978513ebdb07e7f8c7bdff": "Truncated idea asserts HIPAA compliance; no matching precise archived passage was selected.",
    "a76845b659f1926881b04fd3": "Long description refers to 140Fire; relationship to All Screen is not established.",
    "f9c043684425d0d1b0306bea": "One-liner is a slogan; long description does not clearly tie to the stated use case.",
    "2d6c3bc317f2fd8710ffc139": "Current long description describes a design team, not the agency operating system in the idea.",
    "e941f805bd5f29b0941c8af7": "Slogan only and empty long description.",
}


def main():
    _, frozen, heldout = split_data()
    source_manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    hashes = {
        n: sha((SOURCE / (n + ".jsonl")).read_bytes())
        for n in ("train", "validation", "test")
    }
    if hashes != source_manifest["split_sha256"] or any(
        hashes[n] != frozen[n] for n in ("validation", "test")
    ):
        raise ValueError("source or heldout hashes mismatch")
    receipt = json.loads((HERE / "receipts.json").read_text(encoding="utf-8"))[-1]
    raw = (HERE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
    if (
        receipt["status"] != 200
        or sha(raw) != receipt["sha256"]
        or len(raw) != receipt["bytes"]
    ):
        raise ValueError("archive mismatch")
    if url_key(receipt["url"]) in heldout:
        raise ValueError("heldout archive URL")
    companies = {x["url"]: x for x in json.loads(raw)}
    splits = {n: rows(SOURCE / (n + ".jsonl")) for n in hashes}
    ledger = []
    for row in splits["train"]:
        if row["origin"] != "m9_rule_teacher" or row["id"] in PREVIOUS:
            continue
        request = json.loads(row["messages"][1]["content"])
        old = request["evidence"][0]
        if old["source"] != "yc":
            continue
        key = row["id"]
        company = companies[old["url"]]
        if url_key(company["url"]) in heldout:
            raise ValueError("heldout company")
        item = {
            "train_example_id": key,
            "company_name": company["name"],
            "company_url": company["url"],
            "directory_record_id": company["id"],
            "original_content_sha256": row["content_sha256"],
        }
        if key in EXCLUDED:
            item.update(disposition="excluded", reason=EXCLUDED[key])
            ledger.append(item)
            continue
        if key not in PICKS:
            raise ValueError("unreviewed target: " + key)
        field, quote = PICKS[key]
        if not quote or quote not in company[field]:
            raise ValueError("passage absent: " + key)
        binding = {
            "archive_sha256": receipt["sha256"],
            "company_id": company["id"],
            "field": field,
            "quote": quote,
        }
        new_id = "yc-directory-" + sha(canonical(binding).encode("utf-8"))
        request["evidence"] = [
            dict(
                old,
                evidence_id=new_id,
                quote=quote,
                source="yc_oss_directory",
                platform="yc",
                url=receipt["url"],
                retrieved_at=receipt["retrieved_utc"],
            )
        ]
        parsed = ScoreRequest.model_validate(request)
        if len(validate_evidence(parsed.evidence)) != 1:
            raise ValueError("invalid evidence")
        answer = score_evidence(parsed)
        result = training_row(
            key,
            row["origin"],
            [
                dict(row["messages"][0]),
                {"role": "user", "content": canonical(request)},
                {
                    "role": "assistant",
                    "content": canonical(answer.model_dump(mode="json")),
                },
            ],
        )
        item.update(
            disposition="selected",
            field=field,
            quote=quote,
            archive_sha256=receipt["sha256"],
            original_evidence_id=old["evidence_id"],
            corrected_evidence_id=new_id,
            scope="Historical directory claim; no independent verification, demand, outcome or quality implied.",
        )
        row.clear()
        row.update(result)
        ledger.append(item)
    if {x["train_example_id"] for x in ledger} != set(PICKS) | set(EXCLUDED) or len(
        ledger
    ) != 66:
        raise ValueError("target set mismatch")
    validate_splits(splits)
    if DEST.exists() or LEDGER.exists():
        raise ValueError("destination exists")
    DEST.mkdir()
    for n, split in splits.items():
        data = jsonl(split)
        if n != "train" and sha(data) != hashes[n]:
            raise ValueError("heldout changed")
        (DEST / (n + ".jsonl")).write_bytes(data)
    LEDGER.write_bytes(jsonl(ledger))
    manifest = {
        "source_dataset": str(SOURCE.relative_to(ROOT)).replace("\\", "/"),
        "source_split_sha256": hashes,
        "split_sha256": {n: sha((DEST / (n + ".jsonl")).read_bytes()) for n in splits},
        "archive_sha256": receipt["sha256"],
        "assessment_sha256": sha(LEDGER.read_bytes()),
        "selected": len(PICKS),
        "excluded": len(EXCLUDED),
        "method": "Manual archived-record passage selection; local rule scores regenerated.",
    }
    (DEST / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
