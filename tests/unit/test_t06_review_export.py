import json
import subprocess
import sys
from pathlib import Path

from fine_tuning.dataset import jsonl, training_row
from fine_tuning.export_reviews import export, markdown, select


def row(key, source, label):
    return training_row(
        key,
        "curated",
        [
            {"role": "system", "content": "test"},
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "claim": key,
                        "dimension": "risk",
                        "listings": [
                            {
                                "id": key,
                                "url": f"https://{source}/item",
                                "excerpt": "source text",
                            }
                        ],
                    }
                ),
            },
            {
                "role": "assistant",
                "content": json.dumps(
                    {
                        "label": label,
                        "reason": "because",
                        "evidence_ids": [key] if label == "supported" else [],
                    }
                ),
            },
        ],
    )


def test_selection_balances_observed_categories_and_is_deterministic():
    rows = [
        row("a", "one.example", "supported"),
        row("b", "one.example", "supported"),
        row("c", "two.example", "insufficient"),
    ]
    chosen = select(rows, 2)
    assert {r["id"] for r in chosen} & {"a", "b"}
    assert "c" in {r["id"] for r in chosen}
    assert [r["id"] for r in chosen] == [
        r["id"] for r in select(list(reversed(rows)), 2)
    ]


def test_markdown_includes_sources_answers_and_supplied_anchors():
    item = row("a", "one.example", "supported")
    packet = markdown(
        export([item], "test"), "test", Path("anchors.md"), "Proposed anchors"
    ).decode()
    assert all(
        s in packet
        for s in (
            "Proposed anchors",
            "source text",
            "one.example",
            "because",
            item["content_sha256"],
            "test",
        )
    )
    assert "Decision: __________" in packet


def test_cli_unreviewed_splits_and_no_overwrite(tmp_path):
    for split in ("train", "validation", "test"):
        item = row(split, f"{split}.example", "supported")
        (tmp_path / f"{split}.jsonl").write_bytes(jsonl([item]))
    output = tmp_path / "packet.jsonl"
    cmd = [
        sys.executable,
        "-m",
        "fine_tuning.export_reviews",
        "--data-dir",
        str(tmp_path),
        "--reviews",
        str(tmp_path / "missing"),
        "--split",
        "test",
        "--output",
        str(output),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    packet = json.loads(output.read_text())
    assert packet["split"] == "test" and packet["example_id"] == "test"
    assert packet["reviewed"] is False and packet["review_decision"] is None
    assert packet["proposed_answer"]["evidence_ids"] == ["test"]
    before = output.read_bytes()
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    assert output.read_bytes() == before


def test_cli_scorer_filter_precedes_limit_and_uses_proposed_anchors(tmp_path):
    curated = row("classroom learning", "school.example", "supported")
    scorer = row("marine conservation", "ocean.example", "insufficient")
    scorer["origin"] = "m9_rule_teacher"
    (tmp_path / "train.jsonl").write_bytes(jsonl([curated, scorer]))
    (tmp_path / "validation.jsonl").write_bytes(
        jsonl([row("industrial manufacturing", "factory.example", "supported")])
    )
    (tmp_path / "test.jsonl").write_bytes(
        jsonl([row("astronomy observatory", "stars.example", "supported")])
    )
    output = tmp_path / "packet.md"
    cmd = [
        sys.executable,
        "-m",
        "fine_tuning.export_reviews",
        "--data-dir",
        str(tmp_path),
        "--reviews",
        str(tmp_path / "missing"),
        "--split",
        "train",
        "--scorer-only",
        "--limit",
        "1",
        "--format",
        "markdown",
        "--output",
        str(output),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["available"] == 1
    packet = output.read_text(encoding="utf-8")
    assert "marine conservation" in packet and "classroom learning" not in packet
    assert "rubric-v1-proposed.md" in packet and "draft, not approved" in packet


def test_hosted_scorer_packet_uses_post_label_review(tmp_path):
    hosted = row("marine conservation", "ocean.example", "supported")
    hosted["origin"] = "hosted_draft"
    teacher = row("classroom learning", "school.example", "supported")
    teacher["origin"] = "m9_rule_teacher"
    for split, rows in {
        "train": [hosted, teacher, row("city transit", "transit.example", "supported")],
        "validation": [row("industrial manufacturing", "factory.example", "supported")],
        "test": [row("astronomy observatory", "stars.example", "supported")],
    }.items():
        (tmp_path / f"{split}.jsonl").write_bytes(jsonl(rows))
    reviews = tmp_path / "reviews.jsonl"
    reviews.write_bytes(
        jsonl(
            [
                {
                    "example_id": hosted["id"],
                    "content_sha256": hosted["content_sha256"],
                    "reviewer_kind": "human",
                    "reviewer": "test reviewer",
                    "note": "test fixture",
                    "decision": "accepted",
                    "reviewed_on": "2026-01-01",
                    "attestation_ref": "test fixture",
                }
            ]
        )
    )
    output = tmp_path / "packet.jsonl"
    cmd = [
        sys.executable,
        "-m",
        "fine_tuning.export_reviews",
        "--data-dir",
        str(tmp_path),
        "--reviews",
        str(reviews),
        "--split",
        "train",
        "--scorer-only",
        "--output",
        str(output),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    packet = [json.loads(line) for line in output.read_text().splitlines()]
    assert {item["origin"] for item in packet} == {"hosted_draft", "m9_rule_teacher"}
    assert (
        next(item for item in packet if item["origin"] == "hosted_draft")["reviewed"]
        is True
    )
    unreviewed = tmp_path / "unreviewed.jsonl"
    cmd[cmd.index(str(output))] = str(unreviewed)
    result = subprocess.run(cmd + ["--unreviewed-only"], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert [
        json.loads(line)["origin"] for line in unreviewed.read_text().splitlines()
    ] == ["m9_rule_teacher"]
    only_hosted = tmp_path / "hosted.jsonl"
    cmd[cmd.index(str(unreviewed))] = str(only_hosted)
    result = subprocess.run(cmd + ["--hosted-only"], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert [
        json.loads(line)["origin"] for line in only_hosted.read_text().splitlines()
    ] == ["hosted_draft"]
    stale = json.loads(reviews.read_text())
    stale["content_sha256"] = "0" * 64
    reviews.write_bytes(jsonl([stale]))
    cmd[cmd.index(str(only_hosted))] = str(tmp_path / "stale.jsonl")
    result = subprocess.run(cmd, capture_output=True, text=True)
    assert result.returncode != 0 and "stale review" in result.stderr


def test_proposed_rubric_meets_approval_structure_without_approval(tmp_path):
    import pytest

    from fine_tuning.train import validate_rubric_approval

    record = tmp_path / "empty.json"
    record.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError, match="content-bound human approval"):
        validate_rubric_approval(Path("rubrics/rubric-v1-proposed.md"), record)


def test_interactive_decision_is_bound_and_defer_writes_nothing(tmp_path):
    from fine_tuning.dataset import load_reviewed_splits

    for split, key in (
        ("train", "marine conservation"),
        ("validation", "industrial manufacturing"),
        ("test", "astronomy observatory"),
    ):
        (tmp_path / f"{split}.jsonl").write_bytes(
            jsonl([row(key, f"{split}.example", "supported")])
        )
    output = tmp_path / "decisions.jsonl"
    cmd = [
        sys.executable,
        "-m",
        "fine_tuning.record_review",
        "--data-dir",
        str(tmp_path),
        "--reviews",
        str(tmp_path / "missing"),
        "--output",
        str(output),
        "--split",
        "test",
        "--id",
        "astronomy observatory",
    ]
    result = subprocess.run(cmd, input="defer\n", capture_output=True, text=True)
    assert result.returncode == 0 and not output.exists()
    result = subprocess.run(
        cmd,
        input="accepted\nReviewer\n2026-01-01\nChecked evidence\nrecord-1\n",
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert '"label": "supported"' in result.stdout
    splits, _ = load_reviewed_splits(tmp_path, output)
    assert splits["test"][0]["hand_checked"] is True
    assert splits["train"][0]["hand_checked"] is False
    assert (
        subprocess.run(
            cmd,
            input="rejected\nReviewer\n2026-01-01\nReason\nrecord-2\n",
            capture_output=True,
            text=True,
        ).returncode
        != 0
    )


def test_scorer_packet_and_batch_decisions_validate_hashes(tmp_path):
    from fine_tuning.dataset import load_reviewed_splits

    items = [
        row("marine conservation", "ocean.example", "supported"),
        row("classroom learning", "school.example", "supported"),
    ]
    answer = {
        "scores": [
            {
                "dimension": str(i),
                "score": i,
                "checks": ["check"],
                "evidence_ids": ["evidence"],
            }
            for i in range(6)
        ],
        "extra": "preserved",
    }
    items[0]["messages"][-1]["content"] = json.dumps(answer)
    from hashlib import sha256

    from fine_tuning.dataset import canonical

    items[0]["content_sha256"] = sha256(
        canonical(items[0]["messages"]).encode()
    ).hexdigest()
    for split, rows in {
        "train": items,
        "validation": [row("industrial manufacturing", "factory.example", "supported")],
        "test": [row("astronomy observatory", "stars.example", "supported")],
    }.items():
        (tmp_path / f"{split}.jsonl").write_bytes(jsonl(rows))
    worksheet = markdown(
        export(items, "train"), "train", Path("rubric"), "anchors"
    ).decode()
    assert (
        worksheet.count("Check score, reason, confidence, checks and cited evidence")
        == 6
    )
    assert '"checks"' in worksheet and '"extra": "preserved"' in worksheet
    packet = tmp_path / "packet.jsonl"
    packet.write_bytes(jsonl(export(items, "train")))
    output = tmp_path / "reviews.jsonl"
    cmd = [
        sys.executable,
        "-m",
        "fine_tuning.record_review",
        "--data-dir",
        str(tmp_path),
        "--reviews",
        str(tmp_path / "missing"),
        "--output",
        str(output),
        "--split",
        "train",
        "--packet",
        str(packet),
    ]
    bad = export(items, "train")
    bad[1]["content_sha256"] = "0" * 64
    packet.write_bytes(jsonl(bad))
    result = subprocess.run(cmd, input="", capture_output=True, text=True)
    assert result.returncode != 0 and "stale" in result.stderr and not output.exists()
    packet.write_bytes(jsonl(export(items, "train")))
    result = subprocess.run(
        cmd,
        input="accepted\nReviewer\n2026-01-01\nChecked\nfixture\ncorrect\n",
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    splits, _ = load_reviewed_splits(tmp_path, output)
    assert [r["hand_checked"] for r in splits["train"]] == [True, False]
    assert splits["test"][0]["hand_checked"] is False
