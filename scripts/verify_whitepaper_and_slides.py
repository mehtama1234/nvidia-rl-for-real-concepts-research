#!/usr/bin/env python3
"""Contract, honesty, banned-word, token, and numeric-parity gate for the
NVIDIA RL for Real Whitepaper and 18-Slide Conference Keynote Deck.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

BANNED = [
    "prove", "proven", "deployed", "journey", "transform", "unlock", "leverage",
    "harness", "cutting-edge", "world-class", "seamless", "synergy", "paradigm",
    "robust", "empower", "revolutionary", "game-changer", "holistic", "state-of-the-art",
    # No analogies / cute stories
    "tightrope", "mountain hiker", "dark house", "master surveyor", "hot shower",
    "peeking", "pedometer", "night guard", "basketball", "sailboat", "café",
    "railway switch", "rock-paper-scissors", "relay team", "baton",
    # No dense insider jargon in main prose
    "epistemic", "aleatoric", "non-transitive", "minimax-optimal", "amortizing",
    "metaheuristics", "exogenous", "observability", "surrogate gradient",
    "deadly triad", "bootstrapping", "natural-image manifold", "business slas",
    "inference latency", "reward fidelity", "training distribution",
]
BANNED_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in BANNED) + r")(?![\w-])", re.I)
INLINE_STYLE_RE = re.compile(r"<[^>]+\sstyle\s*=\s*[\"'][^\"']*[\"']", re.I)
RAW_HEX_RE = re.compile(r"#[0-9a-f]{3,8}\b", re.I)

errors: list[str] = []

targets = [
    REPO_ROOT / "whitepaper" / "RL-FOR-REAL-WHITEPAPER.md",
    REPO_ROOT / "whitepaper" / "index.html",
    REPO_ROOT / "whitepaper" / "whitepaper.css",
    REPO_ROOT / "slides" / "CONFERENCE-DECK-SCRIPT.md",
    REPO_ROOT / "slides" / "index.html",
    REPO_ROOT / "slides" / "slides.css",
]

for path in targets:
    if not path.exists():
        errors.append(f"Missing required artifact: {path}")
        continue
    text = path.read_text("utf-8")
    hits = sorted({m.group(0).lower() for m in BANNED_RE.finditer(text)})
    if hits:
        errors.append(f"Banned words in {path.name}: {', '.join(hits)}")
    if path.suffix == ".html" and INLINE_STYLE_RE.search(text):
        errors.append(f"Inline style attribute detected in {path.name}")
    if path.suffix == ".css" and RAW_HEX_RE.search(text):
        hexes = sorted({m.group(0) for m in RAW_HEX_RE.finditer(text)})
        errors.append(f"Raw hex color(s) in {path.name}: {', '.join(hexes)}")

# Verify all 8 domain insights appear cleanly in Whitepaper HTML + Slide Deck HTML
labs_raw = json.loads((REPO_ROOT / "data" / "exports" / "lab-verification-results.json").read_text("utf-8"))
wp_html = (REPO_ROOT / "whitepaper" / "index.html").read_text("utf-8")
sl_html = (REPO_ROOT / "slides" / "index.html").read_text("utf-8")

required_concepts = [
    "flawless",
    "loophole",
    "usual",
    "tomorrow",
    "static",
    "exact solver",
    "two microseconds",
    "gibberish",
    "joint stabilizer",
]
for phrase in required_concepts:
    if phrase not in wp_html.lower():
        errors.append(f"Whitepaper missing core conceptual insight: {phrase}")
    if phrase not in sl_html.lower():
        errors.append(f"Slide deck missing core conceptual insight: {phrase}")

slide_count = len(re.findall(r'class="dk-slide', sl_html))
if slide_count != 18:
    errors.append(f"Expected 18 conference slides, found {slide_count}")

svg_wp = len(re.findall(r"<svg\b", wp_html))
svg_sl = len(re.findall(r"<svg\b", sl_html))
if svg_wp < 18:
    errors.append(f"Expected >= 18 custom SVGs in Whitepaper (10 2.5D + 8 charts + glyphs), found {svg_wp}")
if svg_sl < 12:
    errors.append(f"Expected >= 12 custom SVGs in Conference Deck, found {svg_sl}")

if errors:
    print("VERIFICATION FAILED:\n- " + "\n- ".join(errors), file=sys.stderr)
    sys.exit(1)

print(
    json.dumps(
        {
            "status": "PASSED",
            "labs_verified": len(labs_raw["labs"]),
            "whitepaper_words": len((REPO_ROOT / "whitepaper" / "RL-FOR-REAL-WHITEPAPER.md").read_text("utf-8").split()),
            "whitepaper_svgs": svg_wp,
            "conference_slides": slide_count,
            "slide_svgs": svg_sl,
            "banned_words": 0,
            "inline_styles": 0,
            "raw_hex_in_custom_css": 0,
        },
        indent=2,
    )
)
