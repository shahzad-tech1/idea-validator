"""Versioned lexical cue sets shared by the analyst, debate agents and scorer lanes.

Cues locate candidate passages. Every downstream claim cites the exact excerpt
containing the cue, so a reviewer can check the passage; a cue match is not
proof of the underlying fact.
"""

from __future__ import annotations

import re

CUES_VERSION = "cues-v1"


def _rx(*words: str) -> re.Pattern[str]:
    return re.compile(r"\b(?:" + "|".join(words) + r")", re.IGNORECASE)


PAIN = _rx(r"problem", r"pain", r"frustrat", r"struggl", r"annoy", r"hard to", r"difficult",
           r"complain", r"tedious", r"time[- ]consuming", r"waste", r"hate", r"broken", r"confus")
FREQUENCY = _rx(r"daily", r"every day", r"weekly", r"every week", r"constantly", r"always",
                r"each time", r"every time", r"recurring", r"regularly", r"often")
WORKAROUND = _rx(r"workaround", r"spreadsheet", r"manually", r"by hand", r"pay for", r"paid",
                 r"subscription", r"hack", r"script", r"copy[- ]past")
COMMITMENT = _rx(r"would pay", r"i'?d pay", r"signed up", r"waitlist", r"pre-?order", r"bought",
                 r"paying customers", r"customers pay", r"backers")
ALTERNATIVE = _rx(r"alternative", r"competitor", r"already exist", r"existing (?:tool|app|product|solution)s?",
                  r"similar to", r"like \w+ but", r"instead of", r"compared to", r"vs\.?")
DISSATISFIED = _rx(r"frustrat", r"hate", r"wish", r"lacks", r"missing", r"too expensive", r"expensive",
                   r"too complex", r"bloated", r"slow", r"clunky", r"outdated")
GAP = _rx(r"missing", r"lack", r"no way to", r"wish", r"doesn'?t support", r"does not support",
          r"can'?t", r"cannot", r"unsupported", r"no (?:good|simple|easy|free)", r"limitation")
VALUE = _rx(r"would love", r"would pay", r"need", r"want", r"useful", r"helpful", r"saves? time")
BARRIER = _rx(r"patent", r"exclusive", r"network effect", r"monopol", r"dominant", r"lock-?in")
PROTOTYPE = _rx(r"weekend", r"side project", r"built (?:this|it|a)", r"show hn", r"prototype", r"mvp")
ACCESSIBLE = _rx(r"open source", r"\bapi\b", r"open data", r"public dataset", r"free tier", r"sdk")
INACCESSIBLE = _rx(r"proprietary", r"no api", r"closed api", r"scrap", r"rate[- ]limit", r"paywall")
LEGAL = _rx(r"copyright", r"licens", r"lawsuit", r"terms of service", r"\btos\b", r"illegal",
            r"piracy", r"gambling", r"regulat", r"compliance")
PRIVACY = _rx(r"privacy", r"personal data", r"health record", r"medical record", r"children",
              r"location track", r"biometric", r"gdpr", r"hipaa", r"surveillance")
SAFETY = _rx(r"weapon", r"self-harm", r"medical diagnos", r"drug", r"autonomous vehicle", r"explosive")
SEVERE = _rx(r"weapon", r"illegal", r"piracy", r"explosive", r"self-harm")
PLATFORM = _rx(r"scrap", r"unofficial api", r"instagram", r"tiktok", r"whatsapp", r"linkedin",
               r"terms of service", r"app store review")
GPU = _rx(r"train(?:ing)? (?:a |the )?model", r"fine-?tun", r"deep learning", r"\bgpu", r"\bllm",
          r"neural", r"video process", r"computer vision", r"diffusion")
COMPLEX = _rx(r"real-?time", r"mobile app", r"blockchain", r"hardware", r"marketplace", r"payment",
              r"machine learning", r"\bml\b", r"\bai\b", r"multiplayer", r"distributed", r"embedded")
INTEGRATION = _rx(r"integrat", r"\bapi\b", r"sync", r"plugin", r"extension", r"webhook", r"oauth")
ARTIFACT = _rx(r"\bapp\b", r"tool", r"platform", r"dashboard", r"\bapi\b", r"website", r"\bbot\b",
               r"extension", r"library", r"plugin", r"service", r"tracker", r"planner", r"assistant")
PRIVATE_ARTIFACT = _rx(r"internal", r"confidential", r"proprietary")

TECHNOLOGIES = (
    "python", "javascript", "typescript", "react", "vue", "node", "sql", "postgres", "sqlite",
    "docker", "kubernetes", "html", "css", "rust", "go", "java", "kotlin", "swift", "flutter",
    "django", "flask", "fastapi", "pytorch", "tensorflow", "llm", "nlp", "computer vision",
    "machine learning", "aws", "firebase", "graphql", "redis", "android", "ios",
)


def first_match(pattern: re.Pattern[str], text: str) -> str | None:
    match = pattern.search(text)
    return match.group(0) if match else None


def technologies_in(text: str) -> set[str]:
    lowered = text.lower()
    return {tech for tech in TECHNOLOGIES if re.search(r"\b" + re.escape(tech) + r"\b", lowered)}


def excerpt_around(text: str, pattern: re.Pattern[str], width: int = 200) -> str | None:
    """Return an exact substring of ``text`` around the first cue match."""
    match = pattern.search(text)
    if not match:
        return None
    start = max(0, match.start() - width // 2)
    return text[start:start + width].strip() or None
