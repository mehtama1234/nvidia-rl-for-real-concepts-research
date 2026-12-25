"""Zero-dependency canonical Markdown loader for content/course/*.md.

Single source of truth for the NVIDIA RL for Real Whitepaper, 18-Slide Conference
Keynote Deck, 8 Deep Surveys, 8 MML Briefs, 3-Lens Survey, and README.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = REPO_ROOT / "content" / "course"


def _parse_frontmatter(raw: str, source_label: str) -> tuple[dict[str, Any], str]:
    m = re.match(r"^---json\s*\n([\s\S]*?)\n---\s*\n([\s\S]*)$", raw)
    if not m:
        raise ValueError(f"{source_label}: missing ---json frontmatter block")
    return json.loads(m.group(1)), m.group(2).strip()


def _split_h2(body: str) -> tuple[str, str, dict[str, str]]:
    title = ""
    summary = ""
    sections: dict[str, str] = {}
    cur_name: str | None = None
    cur_lines: list[str] = []

    for line in body.splitlines():
        if line.startswith("# ") and not title:
            title = line[2:].strip()
            continue
        if line.startswith("> ") and not summary and cur_name is None:
            summary = line[2:].strip()
            continue
        if line.startswith("## "):
            if cur_name is not None:
                sections[cur_name] = "\n".join(cur_lines).strip()
            cur_name = line[3:].strip()
            cur_lines = []
            continue
        if cur_name is not None:
            cur_lines.append(line)

    if cur_name is not None:
        sections[cur_name] = "\n".join(cur_lines).strip()
    return title, summary, sections


def _parse_kv_bullets(block: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in block.splitlines():
        m = re.match(r"^\s*-\s+\*\*([^*]+?):\*\*\s*(.+?)\s*$", line)
        if m:
            out[m.group(1).strip().lower()] = m.group(2).strip()
    return out


def _parse_table(block: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in block.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        rows.append(cells)
    return rows[1:] if len(rows) > 1 else []


def _strip_backticks(text: str) -> str:
    s = text.strip()
    if s.startswith("`") and s.endswith("`"):
        return s[1:-1].strip()
    return s


def load_start_here() -> tuple[list[tuple[str, str]], list[tuple[str, str, str]], dict[str, str]]:
    path = CONTENT_DIR / "00-start-here-and-limits.md"
    _, body = _parse_frontmatter(path.read_text("utf-8"), str(path))
    _, _, sections = _split_h2(body)

    primer: list[tuple[str, str]] = []
    cur_h: str | None = None
    cur_p: list[str] = []
    for line in sections["Four-Part Start-Here Primer"].splitlines():
        if line.startswith("### "):
            if cur_h is not None:
                primer.append((cur_h, " ".join(cur_p).strip()))
            cur_h = line[4:].strip()
            cur_p = []
        elif line.strip():
            cur_p.append(line.strip())
    if cur_h is not None:
        primer.append((cur_h, " ".join(cur_p).strip()))

    limits: list[tuple[str, str, str]] = []
    for row in _parse_table(sections["Six Concrete Limits Behind Every Failure"]):
        limits.append((_strip_backticks(row[0]), row[1].strip(), row[2].strip()))

    metric_labels: dict[str, str] = {}
    for row in _parse_table(sections["Plain Labels for Measured Lab Quantities"]):
        metric_labels[_strip_backticks(row[0])] = row[1].strip()

    return primer, limits, metric_labels


def _parse_concepts_section(block: str) -> list[tuple[int, dict[str, Any]]]:
    concepts: list[tuple[int, dict[str, Any]]] = []
    chunks = re.split(r"(?m)^### ", block)
    for chunk in chunks[1:]:
        lines = chunk.splitlines()
        header = lines[0].strip()
        m = re.match(r"^(.+?)\s*\[([a-z0-9-]+)\s*\|\s*(u\d+)\s*\|\s*(\d+)\]\s*$", header)
        if not m:
            raise ValueError(f"Invalid concept heading format: {header}")
        title, cid, unit, order_str = m.group(1).strip(), m.group(2), m.group(3), m.group(4)
        body = "\n".join(lines[1:]).strip()

        sub_parts = re.split(r"(?m)^#### ", body)
        kv = _parse_kv_bullets(sub_parts[0])
        steps: list[str] = []
        questions: list[dict[str, str]] = []

        for sub in sub_parts[1:]:
            slines = sub.splitlines()
            sname = slines[0].strip().lower()
            sbody = "\n".join(slines[1:]).strip()
            if sname == "steps":
                for ln in sbody.splitlines():
                    sm = re.match(r"^\s*\d+\.\s+(.+?)\s*$", ln)
                    if sm:
                        steps.append(sm.group(1).strip())
            elif sname == "deep why-questions":
                cur_q: dict[str, str] | None = None
                for ln in sbody.splitlines():
                    qm = re.match(r"^\s*-\s+\*\*Q:\*\*\s*(.+?)\s*$", ln)
                    dm = re.match(r"^\s*-\s+\*\*Direct:\*\*\s*(.+?)\s*$", ln)
                    mm = re.match(r"^\s*-\s+\*\*Mistake:\*\*\s*(.+?)\s*$", ln)
                    if qm:
                        if cur_q:
                            questions.append(cur_q)
                        cur_q = {"ask": qm.group(1).strip(), "direct": "", "mistake": ""}
                    elif dm and cur_q is not None:
                        cur_q["direct"] = dm.group(1).strip()
                    elif mm and cur_q is not None:
                        cur_q["mistake"] = mm.group(1).strip()
                if cur_q:
                    questions.append(cur_q)

        concepts.append(
            (
                int(order_str),
                {
                    "unit": unit,
                    "id": cid,
                    "title": title,
                    "limit": kv["limit"],
                    "plain_answer": kv["plain answer"],
                    "mechanism": kv["mechanism"],
                    "steps": steps,
                    "what_changed": kv["what changed"],
                    "why_it_helps": kv["why it helps"],
                    "why_it_matters": kv["why it matters"],
                    "mistake": kv["common mistake"],
                    "worked_numbers": kv["worked numbers"],
                    "where_stops": kv["where it stops"],
                    "questions": questions,
                },
            )
        )
    return concepts


def load_pillars_and_concepts() -> tuple[
    list[dict[str, Any]],
    dict[int, str],
    dict[int, str],
    list[dict[str, Any]],
]:
    pillars: list[dict[str, Any]] = []
    plain_20s: dict[int, str] = {}
    lab_takeaways: dict[int, str] = {}
    ordered_concepts: list[tuple[int, dict[str, Any]]] = []

    pillar_files = sorted(
        p for p in CONTENT_DIR.glob("0[1-8]-*.md")
    )
    if len(pillar_files) != 8:
        raise ValueError(f"Expected 8 course pillar markdown files in {CONTENT_DIR}, found {len(pillar_files)}")

    for path in pillar_files:
        meta, body = _parse_frontmatter(path.read_text("utf-8"), str(path))
        title, summary, sections = _split_h2(body)

        cq_lines = [ln.strip() for ln in sections["Core Question & Direct Answer"].splitlines() if ln.strip()]
        core_question = re.sub(r"^\*\*|\*\*$", "", cq_lines[0]).strip()
        plain_answer = " ".join(cq_lines[1:]).strip()

        mech_lines = [ln.strip() for ln in sections["Underlying Mechanism"].splitlines() if ln.strip()]
        exact_breakpoint = ""
        mech_paras: list[str] = []
        for ln in mech_lines:
            bm = re.match(r"^\*\*Exact condition that breaks it:\*\*\s*(.+)$", ln)
            if bm:
                exact_breakpoint = bm.group(1).strip()
            else:
                mech_paras.append(ln)
        direct_mechanism = " ".join(mech_paras).strip()

        prob_kv = _parse_kv_bullets(sections["Why It Is a Problem & Why It Is Hard"])

        five_whys: list[str] = []
        for ln in sections["Five-Why Chain"].splitlines():
            wm = re.match(r"^\s*\d+\.\s+(.+?)\s*$", ln)
            if wm:
                five_whys.append(wm.group(1).strip())

        why_works = " ".join(ln.strip() for ln in sections["Why the Fix Works"].splitlines() if ln.strip())
        views_kv = _parse_kv_bullets(sections["Three Views (Universities, Frontier Labs, Live Systems)"])
        stops_section = sections.get("Where It Stops & What Would Show This Is Wrong") or sections["Where It Stops & Disproof Check"]
        stops_kv = _parse_kv_bullets(stops_section)

        terms = [
            (_strip_backticks(r[0]), r[1].strip())
            for r in _parse_table(sections["Technical Terms Reference"])
        ]

        ordered_concepts.extend(_parse_concepts_section(sections["Related Deep-Dive Concepts"]))

        num = int(meta["num"])
        plain_20s[num] = summary
        lab_takeaways[num] = meta["lab_takeaway"]

        pillars.append(
            {
                "num": num,
                "key": meta["key"],
                "slug": meta["slug"],
                "title": title,
                "short_title": meta["short_title"],
                "lectures": meta["lectures"],
                "glyph": meta["glyph"],
                "glyph2": meta["glyph2"],
                "limit": meta["limit"],
                "limit_label": meta["limit_label"],
                "lab_id": meta["lab_id"],
                "everyday_words": meta["everyday_words"],
                "core_question": core_question,
                "plain_answer": plain_answer,
                "direct_mechanism": direct_mechanism,
                "exact_breakpoint": exact_breakpoint,
                "why_problem": prob_kv["why it is a problem"],
                "why_challenging": prob_kv["why it is hard"],
                "five_whys": five_whys,
                "why_works": why_works,
                "academia": views_kv["universities"],
                "industrial_lab": views_kv["frontier labs"],
                "production": views_kv["live systems"],
                "gap_diagnosis": views_kv["gap diagnosis"],
                "where_stops": stops_kv["where it stops"],
                "disproof_test": stops_kv.get("what would show this is wrong") or stops_kv["disproof check"],
                "terms": terms,
                "sources": meta["sources"],
            }
        )

    ordered_concepts.sort(key=lambda pair: pair[0])
    concepts = [c for _, c in ordered_concepts]
    return pillars, plain_20s, lab_takeaways, concepts


def load_slide_scripts() -> list[dict[str, Any]]:
    path = CONTENT_DIR / "deck-18-slides.md"
    _, body = _parse_frontmatter(path.read_text("utf-8"), str(path))
    slides: list[dict[str, Any]] = []
    chunks = re.split(r"(?m)^## Slide ", body)
    for chunk in chunks[1:]:
        lines = [ln.strip() for ln in chunk.splitlines() if ln.strip()]
        hm = re.match(r"^(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+)$", lines[0])
        if not hm:
            raise ValueError(f"Invalid slide header in {path}: {lines[0]}")
        no = int(hm.group(1))
        time_str = hm.group(2).strip()
        kicker = hm.group(3).strip()
        title = ""
        notes_lines: list[str] = []
        for ln in lines[1:]:
            if ln.startswith("### ") and not title:
                title = ln[4:].strip()
            else:
                notes_lines.append(ln)
        slides.append(
            {
                "no": no,
                "time": time_str,
                "kicker": kicker,
                "title": title,
                "notes": " ".join(notes_lines).strip(),
            }
        )
    if len(slides) != 18:
        raise ValueError(f"Expected 18 slides in {path}, found {len(slides)}")
    return slides
