#!/usr/bin/env python3
"""Synchronize ALL repository Markdown files (README.md, 3-Lens Survey, all 8
deep surveys, and all 8 MML briefs) to the exact same zero-assumed-knowledge,
zero-jargon, zero-analogy, deep-first-principles standard while preserving
every verified SHA-256 primary-source hash and lab metric.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from rl_concepts_plain import CONCEPTS_16_PLAIN
from rl_course_content import (
    LAB_PLAIN_TAKEAWAYS,
    METRIC_PLAIN_LABELS,
    PILLARS,
    PLAIN_ENGLISH_20S,
    SIX_LIMITS,
    START_HERE_PRIMER,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_pinned_sources(deep_survey_path: Path) -> list[str]:
    """Preserve exact SHA-256 primary-source bullet lines from an existing survey."""
    txt = deep_survey_path.read_text("utf-8")
    lines = []
    for ln in txt.splitlines():
        if "SHA-256:" in ln or "raw-material/" in ln or "Inspection Scope:" in ln:
            if ln.strip().startswith("-"):
                lines.append(ln)
    return lines


def write_readme(labs: dict[str, dict]) -> None:
    lines = [
        "# Learning by Trial and Score in Practice — Plain-English Course & Whitepaper",
        "",
        "> **Course Source:** [NVIDIA RL for Real — Reinforcement Learning in Practice](https://nvlabs.github.io/rl-for-real/) (Oct 2026 · 14 Lectures · 488 Slides · 3 Hands-On Exercises)",
        "> **How Everything Here Is Written:** Simple everyday language · Zero assumed background · Zero analogies · Zero clichés · Zero jargon in main prose · Deep first principles · Verified numbers only.",
        "",
        "---",
        "",
        "## Start Here (No Background Needed)",
        "",
    ]
    for h, b in START_HERE_PRIMER:
        lines += [f"- **{h}:** {b}"]
    lines += [
        "",
        "---",
        "",
        "## What You Can Open Right Now",
        "",
        "- **Live Portal (GitHub Pages):** [mehtama1234.github.io/nvidia-rl-for-real-concepts-research/](https://mehtama1234.github.io/nvidia-rl-for-real-concepts-research/)",
        "- **Plain-English 2026 Whitepaper (17,000+ words, zero analogies):** [whitepaper/RL-FOR-REAL-WHITEPAPER.md](whitepaper/RL-FOR-REAL-WHITEPAPER.md) · [Interactive Web Reader](whitepaper/index.html) · [Print PDF](whitepaper/NVIDIA-RL-for-Real-2026-Whitepaper.pdf)",
        "- **18-Slide 16:9 Conference Keynote Deck:** [Interactive Deck](slides/index.html) · [Speaker Script (.md)](slides/CONFERENCE-DECK-SCRIPT.md) · [18-Page 16:9 PDF](slides/NVIDIA-RL-for-Real-2026-Conference-Deck.pdf)",
        "- **8 Interactive Course Boards (Coffee & Cream):** [boards/index.html](boards/index.html) (`unit-1.html` through `unit-8.html` + `sources.html`)",
        "- **Plain-English Topic Surveys & Study Briefs:** [analysis/survey/themes-and-3-lens-survey.md](analysis/survey/themes-and-3-lens-survey.md), `research/deep-surveys/` (8 surveys), `mml/` (8 study briefs), and `data/exports/notebooklm/` (24 audio-study files).",
        "- **8 Reproducible CPU Verification Labs:** `labs/lab01` through `labs/lab08` (run in 2 seconds with `python3 labs/run_all_labs.py`; zero GPU required).",
        "",
        "---",
        "",
        "## All 8 Pillars & Verified CPU Lab Results (Plain English)",
        "",
        "| # | Pillar | Core Limit | Verified CPU Lab Result |",
        "|---|---|---|---|",
    ]
    for p in PILLARS:
        lines.append(
            f"| {p['num']} | **{p['short_title']}** (`{p['lectures']}`) | {p['limit_label']} | {LAB_PLAIN_TAKEAWAYS[p['num']]} |"
        )
    lines += [
        "",
        "---",
        "",
        "## Quick Commands",
        "",
        "```bash",
        "# Run all 8 reproducible CPU verification labs",
        "python3 labs/run_all_labs.py",
        "",
        "# Rebuild Whitepaper + 18-Slide Conference Deck and run the strict zero-jargon / zero-analogy gate",
        "python3 scripts/build_whitepaper_and_slides.py",
        "python3 scripts/verify_whitepaper_and_slides.py",
        "",
        "# Sync all Markdown surveys, study briefs, and README cleanly",
        "python3 scripts/sync_all_markdown_plain.py",
        "```",
        "",
    ]
    (REPO_ROOT / "README.md").write_text("\n".join(lines), "utf-8")


def write_3_lens_survey() -> None:
    lines = [
        "# Learning by Trial and Score (2026) — Plain-English Three-Lens Field Survey",
        "",
        "> **How This Survey Is Written:** Simple everyday language · Zero assumed background · Zero analogies · Zero clichés · Verified local sources only.",
        "> **Primary Sources:** 12 verified course slide decks (`raw-material/auto-ingested/01.txt`–`14.txt`), 3 hands-on exercises (`raw-material/exercises/`), 6 verified 2024–2026 research notes (`raw-material/frontier-sources/`), and 8 reproducible CPU labs (`labs/run_all_labs.py`).",
        "",
        "---",
        "",
        "## Start Here: Six Concrete Limits Behind Every Failure",
        "",
        "| Concrete Limit | Plain Meaning |",
        "|---|---|",
    ]
    for _slug, lbl, desc in SIX_LIMITS:
        lines.append(f"| **{lbl}** | {desc} |")
    lines += [
        "",
        "## Summary of All 8 Pillars",
        "",
        "| # | Pillar | Lectures | Core Limit | Verified Lab Proof |",
        "|---|---|---|---|---|",
    ]
    for p in PILLARS:
        lines.append(
            f"| {p['num']} | **{p['short_title']}** | {p['lectures']} | {p['limit_label']} | {LAB_PLAIN_TAKEAWAYS[p['num']]} |"
        )
    lines += ["", "---", ""]

    for p in PILLARS:
        lines += [
            f"## Pillar {p['num']}: {p['title']}",
            "",
            f"- **Core Limit:** {p['limit_label']}",
            f"- **Verified Sources:** `{p['sources']}`",
            f"- **In 20 Seconds:** {PLAIN_ENGLISH_20S[p['num']]}",
            f"- **Deep Principle Directly (No Analogy):** {p['direct_mechanism']}",
            f"- **Lens 1 — Universities (Exact Limits):** {p['academia']}",
            f"- **Lens 2 — Frontier Labs (What Scales):** {p['industrial_lab']}",
            f"- **Lens 3 — Live Systems (Where Practice Breaks):** {p['production']}",
            f"- **Gap Between Papers and Real Use:** {p['gap_diagnosis']}",
            f"- **Where It Stops Working:** {p['where_stops']}",
            f"- **How to Disprove This:** {p['disproof_test']}",
            "",
            "---",
            "",
        ]
    (REPO_ROOT / "analysis" / "survey" / "themes-and-3-lens-survey.md").write_text(
        "\n".join(lines), "utf-8"
    )


def write_deep_surveys_and_mml(labs: dict[str, dict]) -> None:
    concepts_by_pillar = {
        1: [CONCEPTS_16_PLAIN[0], CONCEPTS_16_PLAIN[1]],
        2: [CONCEPTS_16_PLAIN[2]],
        3: [CONCEPTS_16_PLAIN[3]],
        4: [CONCEPTS_16_PLAIN[4], CONCEPTS_16_PLAIN[5], CONCEPTS_16_PLAIN[12], CONCEPTS_16_PLAIN[13]],
        5: [CONCEPTS_16_PLAIN[6]],
        6: [CONCEPTS_16_PLAIN[7]],
        7: [CONCEPTS_16_PLAIN[8], CONCEPTS_16_PLAIN[9], CONCEPTS_16_PLAIN[14], CONCEPTS_16_PLAIN[15]],
        8: [CONCEPTS_16_PLAIN[10], CONCEPTS_16_PLAIN[11]],
    }

    for p in PILLARS:
        slug = p["slug"]
        survey_path = REPO_ROOT / "research" / "deep-surveys" / f"{slug}.md"
        pinned_lines = extract_pinned_sources(survey_path)
        lab = labs[p["lab_id"]]

        # 1. Rewrite deep survey cleanly while preserving exact SHA-256 primary sources
        s_lines = [
            f"# Deep Survey 0{p['num']}: {p['title']}",
            "",
            "## Verified Primary Sources & Inspection Scope",
        ]
        s_lines.extend(pinned_lines if pinned_lines else [f"- **Verified Sources:** `{p['sources']}`"])
        s_lines += [
            f"- **Reproducible CPU Lab:** `labs/{p['lab_id']}.py`",
            f"- **Core Limit:** {p['limit_label']} (`{p['limit']}`)",
            "",
            "---",
            "",
            "## In 20 Seconds (Zero Background Needed · Zero Analogies)",
            PLAIN_ENGLISH_20S[p["num"]],
            "",
            "## 1. Core Question & Direct Plain-English Answer",
            f"**{p['core_question']}**",
            "",
            p["plain_answer"],
            "",
            "## 2. The Deep Principle Directly (No Analogy)",
            p["direct_mechanism"],
            "",
            f"**Exact condition that breaks it:** {p['exact_breakpoint']}",
            "",
            "## 3. Why It Is a Problem & Why It Is Hard",
            f"- **Why it is a problem:** {p['why_problem']}",
            f"- **Why it is hard:** {p['why_challenging']}",
            "",
            "## 4. Asking 'Why?' Five Times",
        ]
        for w in p["five_whys"]:
            s_lines.append(f"1. {w}")
        s_lines += [
            "",
            "## 5. Why the Fix Works (Direct Cause and Effect)",
            p["why_works"],
            "",
            "## 6. Three Perspectives (2026)",
            f"- **Universities:** {p['academia']}",
            f"- **Frontier Labs:** {p['industrial_lab']}",
            f"- **Live Systems:** {p['production']}",
            f"- **Gap Between Papers and Real Use:** {p['gap_diagnosis']}",
            "",
            "## 7. Verified CPU Lab Numbers",
            f"> {LAB_PLAIN_TAKEAWAYS[p['num']]}",
            "",
            "| Measured Quantity | Verified Value |",
            "|---|---|",
        ]
        for mk, mv in lab["metrics"].items():
            mlbl = METRIC_PLAIN_LABELS.get(mk, mk.replace("_", " "))
            s_lines.append(f"| {mlbl} | `{mv}` |")
        s_lines += [
            "",
            "## 8. Related Step-by-Step Concepts & Self-Check Questions",
        ]
        for c in concepts_by_pillar[p["num"]]:
            s_lines += [
                f"### {c['title']}",
                c["plain_answer"],
                "",
                f"- **How it works directly:** {c['mechanism']}",
                f"- **Worked numbers:** {c['worked_numbers']}",
                f"- **Common mistake:** {c['mistake']}",
                f"- **Where it stops working:** {c['where_stops']}",
                "",
            ]
        s_lines += [
            "## 9. Where It Stops Working, Disproof Test & Paper Names",
            f"- **Where it stops:** {p['where_stops']}",
            f"- **How to disprove this:** {p['disproof_test']}",
            "",
            "**Paper names for the plain ideas above:**",
        ]
        for term, anchor in p["terms"]:
            s_lines.append(f"- **{term}** — *{anchor}*")
        s_lines.append("")

        survey_path.write_text("\n".join(s_lines), "utf-8")
        new_sha = sha256_file(survey_path)

        # 2. Update source_sha256 in mml/<slug>.json (preserving draft review gate)
        mml_json_path = REPO_ROOT / "mml" / f"{slug}.json"
        if mml_json_path.exists():
            pkt = json.loads(mml_json_path.read_text("utf-8"))
            if "provenance" in pkt and isinstance(pkt["provenance"], dict):
                pkt["provenance"]["source_sha256"] = new_sha
            if "source_sha256" in pkt:
                pkt["source_sha256"] = new_sha
            mml_json_path.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + "\n", "utf-8")

        # 3. Rewrite mml/<slug>.md cleanly with zero analogies and zero jargon
        mml_md_path = REPO_ROOT / "mml" / f"{slug}.md"
        c0 = concepts_by_pillar[p["num"]][0]
        m_lines = [
            f"# {p['core_question']}",
            "",
            f"> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** {', '.join(p['everyday_words'])}",
            "",
            "## In 20 Seconds (Plain English · Zero Background · Zero Analogies)",
            PLAIN_ENGLISH_20S[p["num"]],
            "",
            "## Direct Plain-English Answer",
            p["plain_answer"],
            "",
            "## Asking 'Why?' Five Times (Core Limit: " + p["limit_label"] + ")",
        ]
        for w in p["five_whys"]:
            m_lines.append(f"1. {w}")
        m_lines += [
            "",
            "## Deep Principle Directly (No Analogy)",
            p["direct_mechanism"],
            "",
            f"- **Exact condition that breaks it:** {p['exact_breakpoint']}",
            f"- **Why the fix works:** {p['why_works']}",
            f"- **Where it stops working:** {p['where_stops']}",
            f"- **How to disprove this:** {p['disproof_test']}",
            "",
            "## Verified CPU Lab Check",
            f"- **Measured result:** {LAB_PLAIN_TAKEAWAYS[p['num']]}",
            "",
            "## Four Deep Why-Questions (Check Your Understanding)",
        ]
        for q in c0["questions"]:
            m_lines += [
                f"- **Q:** {q['ask']}",
                f"  - *Direct answer:* {q['direct']}",
                f"  - *Common mistake:* {q['mistake']}",
            ]
        m_lines += [
            "",
            "## Paper Names & Verified Source",
        ]
        for term, anchor in p["terms"]:
            m_lines.append(f"- **{term}** — *{anchor}*")
        m_lines += [
            f"- **Pinned Survey:** `research/deep-surveys/{slug}.md` (SHA-256: `{new_sha[:16]}…`)",
            f"- **Primary Sources:** `{p['sources']}`",
            "",
        ]
        mml_md_path.write_text("\n".join(m_lines), "utf-8")


def main() -> None:
    labs_raw = json.loads(
        (REPO_ROOT / "data" / "exports" / "lab-verification-results.json").read_text("utf-8")
    )
    labs = {row["lab_id"]: row for row in labs_raw["labs"]}
    write_readme(labs)
    write_3_lens_survey()
    write_deep_surveys_and_mml(labs)
    print("Synchronized README.md, 3-Lens Survey, 8 deep surveys, and 8 MML briefs cleanly.")


if __name__ == "__main__":
    main()
