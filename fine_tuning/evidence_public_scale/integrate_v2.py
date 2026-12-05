"""Expanded source-backed README selection for the official draft builder."""

import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

from fine_tuning.dataset import canonical, training_row, validate_splits
from fine_tuning.evidence_public_scale import archive_readmes, collect, triage_v2
from fine_tuning.evidence_public_scale import integrate as v1
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence

APPROVED_MATCHES = set(
    """
0cae95b65afb6a41bcbc97da bff23877975f3d2b2ee6880a 44056a99b245a093c678c01c
fcdd476aaf4b03f170ccb414 489a0706e240cc4df2c81c0e 3342184b2a72b19914ca18f7
9025e170955faa80155e238b d176e23f421072292741939f ee6bbbbf3398e23a370df1d7
bd16c28e5911923fad6e9da1 d82ef3602a59d1c4dc9ea117 b8a1dc57df5dd5b300bf7836
1f47a227e8c86c0e3ac0bae3 44b596caf33f39a025bca409 88ac3d25ef14a595eced0ef5
7223f38189d03b141e8730c8 7b4b9233b8ff95d5d67e3204 4b77e434dcdc004e28048fee
414984097aad66bede3ffb94 6f9e107f9eccd1c0b4bd74a5 143bf932a4db00432e7a3165
d0bed8a67dca8b4f287ba1ef a284b5d2de57074ec000dd4e 05941e49559d29e65d384559
8651e2caa769632ad751cbba d383ecf0a207be448cf342fe b63911f91b5afdc06dad3b16
8e35371eb3b205c1dee0ae43 559494e22b0c84a118343121 0260197c4cff7964e85f9216
bfb63e46d9b0ac75fd10d89e 3d1f71147c0a02e0c5d077ad c6e18f3cd298ea1159b3f88a
""".split()
)

# Individually selected exact passages where matching wording is not contiguous.
MANUAL = {
    "6267bd5c1b2ac7f2d9e5ff1d": "A flow & process orientated diagramming library",
    "08ce16a1b769f1990b038acb": "Navidrome is an open source web-based music collection server and streamer.",
    "1779075cf5173d4619892efc": "Gantt, schedule, timeline and calendar components all in one!",
    "daf39a3724980637b3c9acd8": "This project aims to make interacting with the Microsoft api, and related apis, easy to do in a Pythonic way.",
    "aa620fbe7a4670dda96894b9": "`fragmject` 是一个为初学者准备的上手项目。",
    "418d70c8d908c01f606f7bd5": "A system design simulator where every number is measured.",
    "52f32cd99c865b7445dc74fd": "左右滑动切换上下周月，上下滑动切换周月模式",
    "495cc3e19a05a10045e680cd": "clip (the _command line illustration processor_) is an open-source command line\nprogram and software library for creating charts and other data-driven\nillustrations.",
    "f2580eb831fc6e8105e9afb4": "A private, automatic work journal for Mac.",
    "85448bb824ec47b3a4f3c2ea": "An agent skill that draws diagrams as one self-contained HTML + SVG file",
    "a8e087733f1c6c905054252d": "一款开源简洁高颜值的酷狗第三方客户端",
    "fd18c54e544bf1c1f4a8f27c": "Offers calendar synchronisation between Outlook and Google, including attendees and reminders.",
    "e13c1d3b1db4bd61099f53e0": "Folia是一个以全屏沉浸式歌词播放为核心的在线音乐播放器",
    "8c13cd8d2669350b2807f37b": "cobalt is a media downloader",
    "c0daacdefce1855f30239a17": "The open-source platform for monitoring and observability",
    "38c20a176ff8a4f2eb1f670f": "Redefining the YouTube Music Experience on Android.",
    "b0be8239c315a22d8ac4d9ff": "accessing holidays from **over 200 countries** with Nager.Date",
    "45bb2f1f5d5e29106b54cdb7": "lunar是一款无第三方依赖的公历(阳历)、农历(阴历、老黄历)、佛历和道历工具",
    "e14871af81b18377872924d1": "聚合多平台音源、本地曲库、自建音乐服务器（预览版）与逐字歌词的原生 Android 音频播放器",
    "8227aa43fbfcc25ce405df4c": "An agent skill that turns textbooks into narrated, interactive web lessons",
    "0530a18bee8ce2fff3b9f4a5": "Create Interactive Gantt Charts with AI: No Code Required.",
    "efc6a4dc80c6f06242e8475f": "A collection of classic data structures and algorithms",
    "3afb5a3ba3b5911d0396c9fc": "Gradio: Build Machine Learning Web Apps — in Python",
    "6269fe07ce9dfeb16fc7ee7b": "CalendarKit** is a Swift calendar UI library for iOS and Mac Catalyst.",
    "44de8504b165cce3425266b9": "ElegantCalendar is an efficient and customizable full screen calendar written in SwiftUI.",
    "3d611ddbe2f5cf242fc2797b": "is a JavaScript and TypeScript library for creating and manipulating diagrams, charts, and graphs.",
    "78d3f4ed64404fafe98f4ee1": "An Obsidian plugin that embeds AI coding agents (Claude Code, Codex, Grok Build, Antigravity CLI, OpenCode, Pi, DeepSeek Harness, and more to come) in your vault.",
    "6dd204f20ae9b5c1768a5dd9": "A powerful and streamlined music player for the desktop.",
    "54db041d1be75bb2082cbdfb": "FlowGram comes with a suite of built-in tools for workflow development: flow canvas, node configuration form, variable scope chain, and ready-to-use materials",
    "b7ff18c958fc8f00ac8f91e1": "CTFd is a Capture The Flag framework focusing on ease of use and customizability.",
    "7f880c95722746a2d66066ff": "Finamp is a **free** Jellyfin music player for Android, iOS and Desktop.",
    "b78761b9d154f725efbc5fd0": "G6: A Graph Visualization Framework in TypeScript",
    "5e8f8389fe27a3a316f6ac32": "An open-source mail, calendar, contacts and tasks program, written from scratch in Rust.",
    "b6db52a0f899c0432875b0a6": "Jiff is a datetime library for Rust",
    "466d02a2b400e633f0a55ed0": "Universal API for requesting permissions and reading their status",
    "7e4e3221c193a9838e9b3b85": "The self-hosted family planner.",
    "00aa3ff442407d25bfe382c6": "Kotlin Multiplatform** Music Downloader ,supports **Spotify, Youtube, Gaana, Jio-Saavn and SoundCloud",
    "e29328caf4ddf660581eb0ae": "Simple Calendar 2023 is a highly customizable, offline monthly calendar app for Android.",
    "2ad4a55fed2a6b56fe3c97f9": "Wox is a **fully native**, open-source launcher for Windows, macOS, and Linux",
    "16f5618a6bdd08b22dbacc81": "JTCalendar is an easily customizable calendar control for iOS.",
    "98b09fa9fdbc7a478641c5bf": "its a sleek modern cool music player for android",
    "b84a066d5fa0ad9a4caf5974": "Simple JavaScript library to create HTML time sheets.",
    "895b7bfb1d79e7a5fb225aab": "is a music theory library for building composition tools",
    "7dfad13a5fef1dcd8f9844ae": "A Full view calendar based on Twitter Bootstrap.",
    "4c6a55ae4e7aab4022ab28a7": "JPlag finds pairwise similarities among a set of multiple programs.",
    "ce10b7dfdb830f77b5fe1d20": "This is a 100% free and interactive course for people to teach themselves programming in Python, especially complete beginners at programming.",
    "bdd8527eaaa454b4ab6debab": "VIM Master is an interactive, browser-based game designed to teach Vim commands through short, focused lessons, progressive difficulty, and gamification.",
    "2a689e1d4ef1a52c7f033c58": "The source code from Astrid's open source Android app serves as the basis of Tasks.",
}


def screen():
    candidates = collect.rows(archive_readmes.INPUTS)
    original = {x["id"]: x for x in collect.rows(collect.OUT / "readme_evidence.jsonl")}
    result = []
    for candidate in candidates:
        key = candidate["train_example_id"]
        item = original[candidate["readme_evidence_id"]]
        text = item["text"]
        match = triage_v2.match_passage(candidate)
        record = {
            "observation_id": item["id"],
            "train_example_id": key,
            "idea": candidate["input"]["idea"]["text"],
            "source_url": item["url"],
            "archive_sha256": candidate["archive_sha256"],
            "original_content_sha256": candidate["original_content_sha256"],
            "exact_match_screen": match[1] if match else None,
            "method": "exact token-sequence screening against source text; explicit selection",
        }
        if key in v1.SELECTED:
            quote, reason = v1.SELECTED[key]
        elif key in MANUAL:
            quote = MANUAL[key]
            reason = "Source-specific passage describes the project and its linked idea use case; wording may differ."
        elif key in APPROVED_MATCHES:
            if not match:
                raise ValueError("selected lexical match disappeared: " + key)
            quote = next(line.strip() for line in text.splitlines() if match[1] in line)
            # Bound one long paragraph and avoid repeating an unsupported superlative.
            if key == "414984097aad66bede3ffb94":
                quote = quote.split(". ", 1)[0] + "."
            if key == "8e35371eb3b205c1dee0ae43":
                quote = match[1]
            reason = "Project description matches the linked idea use case; it describes an existing alternative."
        else:
            record.update(
                disposition="requires_individual_review",
                reason="No passage selected by the conservative exact-match and explicit-selection screen; this is not an irrelevance finding.",
            )
            result.append(record)
            continue
        raw = (
            archive_readmes.OUT / "bodies" / (candidate["archive_sha256"] + ".body")
        ).read_bytes()
        if not quote or quote not in text or quote.encode("utf-8") not in raw:
            raise ValueError(
                "selected passage missing from observation or archive: " + key
            )
        record.update(
            disposition="selected",
            quote=quote,
            reason=reason,
            scope="Project-authored description only; no score, demand, quality, or independent verification implied.",
        )
        result.append(record)
    expected = APPROVED_MATCHES | set(v1.SELECTED) | set(MANUAL)
    if (
        len(result) != 95
        or {r["train_example_id"] for r in result if r["disposition"] == "selected"}
        != expected
    ):
        raise ValueError("missing or duplicate archive targets")
    return result


def integrate(splits):
    collect.verify()
    archive_readmes.verify()
    report = screen()
    candidates = {
        c["train_example_id"]: c for c in collect.rows(archive_readmes.INPUTS)
    }
    train = {r["id"]: r for r in splits["train"]}
    for decision in report:
        if decision["disposition"] != "selected":
            continue
        key = decision["train_example_id"]
        row, candidate = train[key], candidates[key]
        if (
            row["origin"] != "m9_rule_teacher"
            or row.get("hand_checked")
            or row["content_sha256"] != candidate["original_content_sha256"]
        ):
            raise ValueError("selected row changed or has a review")
        payload = json.loads(row["messages"][1]["content"])
        evidence = dict(candidate["input"]["evidence"][-1])
        evidence["quote"] = decision["quote"]
        payload["evidence"].append(evidence)
        answer = score_evidence(ScoreRequest.model_validate(payload))
        messages = [
            dict(row["messages"][0]),
            {"role": "user", "content": canonical(payload)},
            {"role": "assistant", "content": canonical(answer.model_dump(mode="json"))},
        ]
        replacement = training_row(key, row["origin"], messages)
        row.clear()
        row.update(replacement)
    validate_splits(splits)
    raw_report = "".join(canonical(item) + "\n" for item in report).encode()
    return {
        "method": "archived excerpt matching and explicit selection, rule scorer regenerated",
        "screened_readmes": len(report),
        "dispositions": dict(Counter(x["disposition"] for x in report)),
        "readme_assessment_sha256": sha256(raw_report).hexdigest(),
        "archive_manifest_sha256": sha256(
            archive_readmes.MANIFEST.read_bytes()
        ).hexdigest(),
        "selection_code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "matcher_code_sha256": sha256(
            Path(triage_v2.__file__).read_bytes()
        ).hexdigest(),
    }


if __name__ == "__main__":
    collect.verify()
    archive_readmes.verify()
    decisions = screen()
    output = collect.OUT / "readme_assessment_v2.jsonl"
    with output.open("x", encoding="utf-8", newline="\n") as stream:
        stream.writelines(canonical(item) + "\n" for item in decisions)
    print(json.dumps(dict(Counter(x["disposition"] for x in decisions)), indent=2))
