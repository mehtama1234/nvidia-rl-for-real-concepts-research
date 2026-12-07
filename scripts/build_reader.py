#!/usr/bin/env python3
"""Build self-contained editorial Signal-Desk Reader (site/index.html) for NVIDIA RL for Real."""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parent.parent
GITHUB_BASE = "https://github.com/mehtama1234/nvidia-rl-for-real-concepts-research/blob/main"
GITHUB_REPO = "https://github.com/mehtama1234/nvidia-rl-for-real-concepts-research"
DRIVE_NOTEBOOKLM_URL = "https://drive.google.com/drive/folders/1uvCCQCL2ibm3getlljEKVzmK2q93fxYA"

SIX_LIMITS = [
    ("incentive_or_proxy_gap", "Incentive / Proxy Gap"),
    ("feedback_or_delay", "Feedback / Delay"),
    ("boundary_constraint", "Boundary Constraint"),
    ("sample_support", "Sample Support"),
    ("waiting_or_movement", "Waiting / Movement"),
    ("information", "Information"),
]

LIMIT_LABELS = dict(SIX_LIMITS)


def _esc(text: Any) -> str:
    return html.escape("" if text is None else str(text), quote=True)


def _md_inline_to_html(text: str) -> str:
    """Convert minimal inline markdown (bold, code, italics) to safe HTML."""
    s = _esc(text)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def parse_three_lens_survey(md_path: Path) -> Dict[str, Dict[str, str]]:
    """Extract Academia, Industrial Lab, Industry Production, and Gap Diagnosis per pillar slug."""
    text = md_path.read_text(encoding="utf-8")
    sections: Dict[str, Dict[str, str]] = {}
    pillar_pattern = re.compile(r"^##\s+Pillar\s+\d+:\s+`([^`]+)`\s*$", re.MULTILINE)
    matches = list(pillar_pattern.finditer(text))

    for i, m in enumerate(matches):
        slug = m.group(1).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]

        def extract_bullet(label: str) -> str:
            pat = re.compile(
                rf"^-\s+\*\*{re.escape(label)}:\*\*\s*(.*?)(?=^-\s+\*\*|^---\s*$|\Z)",
                re.MULTILINE | re.DOTALL,
            )
            hit = pat.search(block)
            if not hit:
                return ""
            raw = hit.group(1).strip()
            lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
            cleaned = []
            for ln in lines:
                ln = re.sub(r"^-\s+", "", ln)
                cleaned.append(ln)
            return " ".join(cleaned)

        sections[slug] = {
            "academia": extract_bullet("Academia Signal"),
            "industrial_lab": extract_bullet("Industrial Lab Signal"),
            "industry": extract_bullet("Industry Production Signal"),
            "gap_diagnosis": extract_bullet("Gap Diagnosis"),
        }

    return sections


def load_mml_packets(mml_dir: Path) -> List[Dict[str, Any]]:
    packets: List[Dict[str, Any]] = []
    for path in sorted(mml_dir.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["_slug"] = path.stem
        data["_num"] = path.stem.split("-")[0]
        packets.append(data)
    return packets


def load_labs(lab_json_path: Path) -> Dict[str, Dict[str, Any]]:
    payload = json.loads(lab_json_path.read_text(encoding="utf-8"))
    by_num: Dict[str, Dict[str, Any]] = {}
    for lab in payload.get("labs", []):
        lab_id = lab.get("lab_id", "")
        m = re.match(r"lab(\d+)_", lab_id)
        if m:
            by_num[m.group(1)] = lab
    return by_num


def format_metric_name(key: str) -> str:
    return key.replace("_", " ").strip().title()


def render_theme_card(
    pkt: Dict[str, Any],
    lens: Dict[str, str],
    lab: Dict[str, Any] | None,
) -> str:
    slug = pkt["_slug"]
    num = pkt["_num"]
    wl = pkt.get("why_ladder", {})
    limit_key = wl.get("fundamental_limit", "information")
    limit_label = LIMIT_LABELS.get(limit_key, limit_key)
    rev = pkt.get("revision_data", {})
    review_status = rev.get("review_status", "draft_awaiting_meaning_review")
    claims_allowed = rev.get("claims_allowed", False)
    status_label = "Verified" if claims_allowed else "Draft · Meaning Review Pending"
    status_cls = "status-verified" if claims_allowed else "status-draft"

    title = pkt.get("title", slug)
    question = pkt.get("question_and_purpose", "")
    layer1 = pkt.get("layer_1_plain_answer", "")
    cond = pkt.get("answer_changing_condition") or pkt.get("boundary", "")
    words = pkt.get("everyday_words", [])
    words_html = "".join(f'<span class="word-chip">{_esc(w)}</span>' for w in words)

    # Lab metrics rows
    lab_html = '<p class="muted">No Zero-GPU lab archived for this theme.</p>'
    lab_link_html = ""
    if lab:
        lab_id = lab.get("lab_id", "")
        lab_topic = lab.get("topic", "")
        lab_takeaway = lab.get("takeaway", "")
        rows = []
        for k, v in lab.get("metrics", {}).items():
            rows.append(
                f"<tr><td>{_esc(format_metric_name(k))}</td>"
                f'<td class="num"><code>{_esc(v)}</code></td></tr>'
            )
        lab_html = (
            f'<div class="lab-header"><strong>{_esc(lab_id)}</strong> — {_esc(lab_topic)}</div>'
            f'<div class="lab-takeaway">{_esc(lab_takeaway)}</div>'
            f'<table class="metrics-table"><thead><tr><th>Metric</th><th class="num">Verified Value</th></tr></thead>'
            f"<tbody>{''.join(rows)}</tbody></table>"
        )
        lab_link_html = (
            f'<a class="card-link" href="{GITHUB_BASE}/labs/{_esc(lab_id)}.py" '
            f'target="_blank" rel="noopener">Lab ({_esc(lab_id[:5])}.py)</a>'
        )

    # Analogy + Precise terms
    fam = pkt.get("familiar_situation", {})
    terms = pkt.get("precise_terms", [])
    terms_rows = "".join(
        f"<tr><td><strong>{_esc(t.get('term', ''))}</strong></td>"
        f"<td>{_esc(t.get('plain_anchor', ''))}</td></tr>"
        for t in terms
    )
    ev = pkt.get("evidence", {})
    sha = ev.get("source_sha256", "")
    sha_short = sha[:12] + "…" if len(sha) > 12 else sha

    # 3-Lens panel
    lens_items = [
        ("Academia Signal", lens.get("academia", "")),
        ("Industrial Lab Signal", lens.get("industrial_lab", "")),
        ("Industry Production Signal", lens.get("industry", "")),
        ("Gap Diagnosis", lens.get("gap_diagnosis", "")),
    ]
    lens_html = "".join(
        f'<div class="lens-block"><div class="lens-label">{_esc(lbl)}</div>'
        f"<p>{_md_inline_to_html(val) if val else '<em>See 3-lens survey.</em>'}</p></div>"
        for lbl, val in lens_items
    )

    search_blob = " ".join(
        [
            slug,
            title,
            question,
            layer1,
            limit_key,
            limit_label,
            " ".join(words),
            wl.get("what_changed", ""),
            wl.get("why_it_helps", ""),
            lens.get("academia", ""),
            lens.get("industrial_lab", ""),
            lens.get("industry", ""),
        ]
    ).lower()

    card_id = f"theme-{num}"
    return f"""
    <article class="theme-card" id="{card_id}" data-limit="{_esc(limit_key)}" data-search="{_esc(search_blob)}">
      <div class="card-top">
        <div class="card-badges">
          <span class="pillar-num">Pillar {_esc(num)}</span>
          <span class="limit-badge" data-limit="{_esc(limit_key)}">{_esc(limit_label)}</span>
          <span class="status-badge {status_cls}" title="{_esc(review_status)}">{_esc(status_label)}</span>
        </div>
        <div class="slug-label"><code>{_esc(slug)}</code></div>
      </div>

      <h2 class="card-title">{_esc(title)}</h2>
      <p class="card-question">{_esc(question)}</p>

      <div class="layer1-box">
        <div class="layer1-head">
          <span class="eyebrow">Layer 1 · Everyday-Words Plain Answer</span>
          <div class="word-chips">{words_html}</div>
        </div>
        <p class="layer1-text">{_esc(layer1)}</p>
        <div class="cond-line"><strong>Answer-Changing Condition:</strong> {_esc(cond)}</div>
      </div>

      <div class="tabs" role="tablist" aria-label="Theme details for {_esc(slug)}">
        <button class="tab-btn active" role="tab" aria-selected="true" data-tab="why-{num}">5-Rung Why-Ladder</button>
        <button class="tab-btn" role="tab" aria-selected="false" data-tab="lens-{num}">3-Lens Triangulation</button>
        <button class="tab-btn" role="tab" aria-selected="false" data-tab="lab-{num}">Zero-GPU Lab Metrics</button>
        <button class="tab-btn" role="tab" aria-selected="false" data-tab="terms-{num}">Analogy &amp; Precise Terms</button>
      </div>

      <div class="tab-panel active" id="why-{num}">
        <dl class="why-grid">
          <div class="why-item"><dt>1. What Changed</dt><dd>{_esc(wl.get("what_changed", ""))}</dd></div>
          <div class="why-item"><dt>2. Why It Helps (Causal Mechanism)</dt><dd>{_esc(wl.get("why_it_helps", ""))}</dd></div>
          <div class="why-item"><dt>3. Why That Matters ({_esc(limit_key)})</dt><dd>{_esc(wl.get("why_that_matters", ""))}</dd></div>
          <div class="why-item"><dt>4. Simple Picture</dt><dd>{_esc(wl.get("simple_picture", ""))}</dd></div>
          <div class="why-item why-wide"><dt>5. Disproof Test</dt><dd>{_esc(wl.get("disproof_test", ""))}</dd></div>
        </dl>
      </div>

      <div class="tab-panel" id="lens-{num}">
        <div class="lens-grid">{lens_html}</div>
      </div>

      <div class="tab-panel" id="lab-{num}">
        {lab_html}
      </div>

      <div class="tab-panel" id="terms-{num}">
        <div class="analogy-box">
          <p><strong>Familiar Situation:</strong> {_esc(fam.get("example", ""))}</p>
          <p><strong>What the Analogy Does Not Preserve:</strong> {_esc(fam.get("what_analogy_does_not_preserve", ""))}</p>
        </div>
        <table class="metrics-table">
          <thead><tr><th>Formal Term</th><th>Plain-Language Anchor</th></tr></thead>
          <tbody>{terms_rows}</tbody>
        </table>
        <div class="provenance-line">
          <span>Source: <code>{_esc(ev.get("source", ""))}</code></span>
          <span>SHA-256: <code>{_esc(sha_short)}</code></span>
        </div>
      </div>

      <div class="card-footer">
        <a class="card-link primary-link" href="learn.html">Practice in Active Workbench &rarr;</a>
        <a class="card-link" href="{GITHUB_BASE}/research/deep-surveys/{_esc(slug)}.md" target="_blank" rel="noopener">Deep Survey (.md)</a>
        <a class="card-link" href="{GITHUB_BASE}/mml/{_esc(slug)}.md" target="_blank" rel="noopener">MML Brief (.md)</a>
        <a class="card-link" href="{GITHUB_BASE}/mml/{_esc(slug)}.json" target="_blank" rel="noopener">MML JSON</a>
        {lab_link_html}
        <a class="card-link" href="{DRIVE_NOTEBOOKLM_URL}" target="_blank" rel="noopener">NotebookLM Drive</a>
      </div>
    </article>
    """


def build_html() -> str:
    survey_path = REPO_ROOT / "analysis" / "survey" / "themes-and-3-lens-survey.md"
    mml_dir = REPO_ROOT / "mml"
    lab_path = REPO_ROOT / "data" / "exports" / "lab-verification-results.json"
    ingested_path = REPO_ROOT / "raw-material" / "auto-ingested" / "index.json"
    frontier_path = REPO_ROOT / "raw-material" / "frontier-sources" / "index.json"

    three_lens = parse_three_lens_survey(survey_path)
    packets = load_mml_packets(mml_dir)
    labs = load_labs(lab_path)
    ingested = json.loads(ingested_path.read_text(encoding="utf-8"))
    frontier = json.loads(frontier_path.read_text(encoding="utf-8"))

    total_pages = sum(int(item.get("pages", 0)) for item in ingested)
    limit_counts: Dict[str, int] = {k: 0 for k, _ in SIX_LIMITS}
    for p in packets:
        lk = p.get("why_ladder", {}).get("fundamental_limit", "")
        if lk in limit_counts:
            limit_counts[lk] += 1

    filter_chips = [
        f'<button class="filter-chip active" data-filter="all">All Themes <span class="chip-count">{len(packets)}</span></button>'
    ]
    for key, label in SIX_LIMITS:
        cnt = limit_counts.get(key, 0)
        empty_cls = " empty-chip" if cnt == 0 else ""
        filter_chips.append(
            f'<button class="filter-chip{empty_cls}" data-filter="{_esc(key)}">'
            f'{_esc(label)} <span class="chip-count">{cnt}</span></button>'
        )

    cards_html = "\n".join(
        render_theme_card(p, three_lens.get(p["_slug"], {}), labs.get(p["_num"]))
        for p in packets
    )

    ingested_rows = "\n".join(
        f"<tr>"
        f"<td><code>{_esc(it.get('key', ''))}</code></td>"
        f"<td><a href=\"{_esc(it.get('url', ''))}\" target=\"_blank\" rel=\"noopener\">{_esc(it.get('file', ''))}</a></td>"
        f"<td class=\"num\">{_esc(it.get('pages', 0))}</td>"
        f"<td><code>{_esc(str(it.get('sha256', ''))[:16])}…</code></td>"
        f"</tr>"
        for it in ingested
    )

    frontier_rows = "\n".join(
        f"<tr>"
        f"<td><a href=\"{GITHUB_BASE}/{_esc(it.get('file', ''))}\" target=\"_blank\" rel=\"noopener\">{_esc(it.get('title', ''))}</a></td>"
        f"<td><code>{_esc(it.get('lens', ''))}</code></td>"
        f"<td><code>{_esc(str(it.get('sha256', ''))[:16])}…</code></td>"
        f"</tr>"
        for it in frontier
    )

    built_date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NVIDIA RL for Real — Signal-Desk Editorial Reader</title>
<style>
  :root {{
    --bg: #f7f4ee;
    --surface: #fdfbf7;
    --card: #ffffff;
    --ink: #1d1815;
    --muted: #655b53;
    --accent: #c8522a;
    --accent-dark: #a03e1d;
    --accent-soft: #f7e6de;
    --border: #e3dcd0;
    --border-strong: #cfc5b4;
    --code-bg: #f1ece2;
    --shadow: 0 2px 10px rgba(29, 24, 21, 0.045);
    --radius: 12px;
  }}

  * {{ box-sizing: border-box; }}

  body {{
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
  }}

  a {{ color: var(--accent); text-decoration: none; }}
  a:hover {{ color: var(--accent-dark); text-decoration: underline; }}

  code {{
    font-family: "JetBrains Mono", "SFMono-Regular", Menlo, Consolas, monospace;
    font-size: 0.86em;
    background: var(--code-bg);
    padding: 0.12rem 0.36rem;
    border-radius: 5px;
    color: var(--ink);
  }}

  .masthead {{
    border-bottom: 1px solid var(--border);
    background: var(--surface);
  }}

  .masthead-inner {{
    max-width: 1120px;
    margin: 0 auto;
    padding: 0.85rem 1.25rem;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
  }}

  .brand {{
    display: flex;
    align-items: center;
    gap: 0.6rem;
    font-weight: 700;
    letter-spacing: -0.01em;
    color: var(--ink);
  }}

  .brand-dot {{
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: var(--accent);
    display: inline-block;
  }}

  .nav-links {{
    display: flex;
    flex-wrap: wrap;
    gap: 1rem;
    font-size: 0.9rem;
    font-weight: 500;
  }}

  .nav-links a {{ color: var(--muted); }}
  .nav-links a:hover {{ color: var(--accent); }}

  .container {{
    max-width: 1120px;
    margin: 0 auto;
    padding: 2rem 1.25rem 4rem;
  }}

  .hero {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2.25rem 2.25rem 2rem;
    box-shadow: var(--shadow);
    margin-bottom: 1.75rem;
  }}

  .hero-kicker {{
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 0.5rem;
  }}

  .hero h1 {{
    font-family: Georgia, "Iowan Old Style", "Times New Roman", serif;
    font-size: clamp(1.85rem, 3.2vw, 2.65rem);
    line-height: 1.15;
    margin: 0 0 0.85rem;
    letter-spacing: -0.02em;
    color: var(--ink);
  }}

  .hero-sub {{
    font-size: 1.04rem;
    color: var(--muted);
    max-width: 78ch;
    margin: 0 0 1.4rem;
  }}

  .hero-actions {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.7rem;
    margin-bottom: 1.65rem;
  }}

  .btn {{
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.62rem 1.05rem;
    border-radius: 9px;
    font-size: 0.9rem;
    font-weight: 600;
    border: 1px solid var(--border-strong);
    background: var(--surface);
    color: var(--ink);
    transition: background 0.15s ease, border-color 0.15s ease;
  }}

  .btn:hover {{
    background: var(--accent-soft);
    border-color: var(--accent);
    color: var(--accent-dark);
    text-decoration: none;
  }}

  .btn-primary {{
    background: var(--accent);
    border-color: var(--accent);
    color: #fff;
  }}

  .btn-primary:hover {{
    background: var(--accent-dark);
    border-color: var(--accent-dark);
    color: #fff;
  }}

  .stats-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 0.8rem;
    border-top: 1px solid var(--border);
    padding-top: 1.25rem;
  }}

  .stat {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 0.75rem 0.95rem;
  }}

  .stat-val {{
    font-family: Georgia, serif;
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--ink);
    line-height: 1.2;
  }}

  .stat-label {{
    font-size: 0.78rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-top: 0.15rem;
  }}

  .controls {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1rem 1.15rem;
    margin-bottom: 1.5rem;
    display: flex;
    flex-direction: column;
    gap: 0.85rem;
  }}

  .controls-top {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
  }}

  .controls-title {{
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
  }}

  .search-input {{
    padding: 0.48rem 0.8rem;
    border: 1px solid var(--border-strong);
    border-radius: 8px;
    background: #fff;
    color: var(--ink);
    font-size: 0.9rem;
    min-width: 240px;
    flex: 0 1 320px;
  }}

  .search-input:focus {{
    outline: 2px solid var(--accent-soft);
    border-color: var(--accent);
  }}

  .filter-bar {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
  }}

  .filter-chip {{
    cursor: pointer;
    border: 1px solid var(--border-strong);
    background: #fff;
    color: var(--ink);
    border-radius: 999px;
    padding: 0.36rem 0.8rem;
    font-size: 0.84rem;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    transition: all 0.15s ease;
  }}

  .filter-chip:hover {{
    border-color: var(--accent);
    color: var(--accent);
  }}

  .filter-chip.active {{
    background: var(--ink);
    border-color: var(--ink);
    color: #fff;
  }}

  .filter-chip.empty-chip {{
    opacity: 0.62;
  }}

  .chip-count {{
    background: rgba(29, 24, 21, 0.09);
    border-radius: 999px;
    padding: 0.05rem 0.42rem;
    font-size: 0.76rem;
  }}

  .filter-chip.active .chip-count {{
    background: rgba(255, 255, 255, 0.22);
    color: #fff;
  }}

  .themes-list {{
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
  }}

  .theme-card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.65rem 1.75rem 1.35rem;
    box-shadow: var(--shadow);
  }}

  .theme-card.hidden {{ display: none; }}

  .card-top {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.65rem;
  }}

  .card-badges {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem;
  }}

  .pillar-num {{
    font-size: 0.76rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--accent);
  }}

  .limit-badge {{
    font-size: 0.76rem;
    font-weight: 700;
    background: var(--accent-soft);
    color: var(--accent-dark);
    padding: 0.18rem 0.6rem;
    border-radius: 999px;
  }}

  .status-badge {{
    font-size: 0.74rem;
    font-weight: 600;
    padding: 0.18rem 0.55rem;
    border-radius: 999px;
    border: 1px solid var(--border);
  }}

  .status-draft {{ background: #f8f4ea; color: #7a5a18; border-color: #e4d4a8; }}
  .status-verified {{ background: #e8f5ec; color: #1d6336; border-color: #b7dfc4; }}

  .slug-label {{ font-size: 0.8rem; color: var(--muted); }}

  .card-title {{
    font-family: Georgia, "Iowan Old Style", serif;
    font-size: 1.4rem;
    line-height: 1.28;
    margin: 0 0 0.35rem;
    color: var(--ink);
  }}

  .card-question {{
    margin: 0 0 1rem;
    color: var(--muted);
    font-size: 0.95rem;
  }}

  .layer1-box {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent);
    border-radius: 10px;
    padding: 1rem 1.15rem;
    margin-bottom: 1.1rem;
  }}

  .layer1-head {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.55rem;
  }}

  .eyebrow {{
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--accent);
  }}

  .word-chips {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }}

  .word-chip {{
    font-size: 0.76rem;
    font-weight: 600;
    background: #fff;
    border: 1px solid var(--border-strong);
    color: var(--ink);
    padding: 0.1rem 0.5rem;
    border-radius: 6px;
  }}

  .layer1-text {{
    margin: 0 0 0.65rem;
    font-size: 1rem;
    color: var(--ink);
  }}

  .cond-line {{
    font-size: 0.88rem;
    color: var(--muted);
    border-top: 1px dashed var(--border-strong);
    padding-top: 0.5rem;
  }}

  .tabs {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 1rem;
  }}

  .tab-btn {{
    cursor: pointer;
    background: transparent;
    border: none;
    border-bottom: 2px solid transparent;
    padding: 0.5rem 0.85rem;
    font-size: 0.86rem;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: -1px;
  }}

  .tab-btn:hover {{ color: var(--ink); }}

  .tab-btn.active {{
    color: var(--accent);
    border-bottom-color: var(--accent);
  }}

  .tab-panel {{ display: none; }}
  .tab-panel.active {{ display: block; }}

  .why-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 0.85rem;
    margin: 0;
  }}

  .why-item {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 0.8rem 0.95rem;
  }}

  .why-wide {{ grid-column: 1 / -1; }}

  .why-item dt {{
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--accent);
    margin-bottom: 0.3rem;
  }}

  .why-item dd {{
    margin: 0;
    font-size: 0.91rem;
    color: var(--ink);
  }}

  .lens-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 0.85rem;
  }}

  .lens-block {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 0.85rem 1rem;
  }}

  .lens-label {{
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--accent);
    margin-bottom: 0.3rem;
  }}

  .lens-block p {{ margin: 0; font-size: 0.9rem; }}

  .lab-header {{ font-size: 0.92rem; margin-bottom: 0.45rem; }}

  .lab-takeaway {{
    background: var(--accent-soft);
    border-radius: 8px;
    padding: 0.65rem 0.9rem;
    font-size: 0.9rem;
    color: var(--ink);
    margin-bottom: 0.85rem;
  }}

  .metrics-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 0.88rem;
  }}

  .metrics-table th,
  .metrics-table td {{
    text-align: left;
    padding: 0.5rem 0.65rem;
    border-bottom: 1px solid var(--border);
  }}

  .metrics-table th {{
    font-size: 0.76rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--muted);
    background: var(--surface);
  }}

  .metrics-table .num {{ text-align: right; white-space: nowrap; }}

  .analogy-box {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 0.85rem 1rem;
    margin-bottom: 0.85rem;
    font-size: 0.9rem;
  }}

  .analogy-box p {{ margin: 0.35rem 0; }}

  .provenance-line {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 0.5rem;
    margin-top: 0.75rem;
    font-size: 0.82rem;
    color: var(--muted);
  }}

  .card-footer {{
    margin-top: 1.15rem;
    padding-top: 0.9rem;
    border-top: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem 1rem;
    align-items: center;
    font-size: 0.86rem;
    font-weight: 600;
  }}

  .primary-link {{
    background: var(--accent-soft);
    color: var(--accent-dark);
    padding: 0.3rem 0.7rem;
    border-radius: 7px;
  }}

  .empty-state {{
    display: none;
    text-align: center;
    padding: 2.5rem 1.5rem;
    background: var(--card);
    border: 1px dashed var(--border-strong);
    border-radius: 12px;
    color: var(--muted);
  }}

  .corpus-section {{
    margin-top: 2.75rem;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.65rem 1.75rem;
    box-shadow: var(--shadow);
  }}

  .corpus-section h2 {{
    font-family: Georgia, serif;
    font-size: 1.35rem;
    margin: 0 0 0.35rem;
  }}

  .corpus-sub {{
    color: var(--muted);
    font-size: 0.92rem;
    margin: 0 0 1.25rem;
  }}

  .corpus-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 1.5rem;
  }}

  .corpus-grid h3 {{
    font-size: 0.84rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--accent);
    margin: 0 0 0.6rem;
  }}

  footer {{
    margin-top: 2.5rem;
    text-align: center;
    font-size: 0.84rem;
    color: var(--muted);
  }}

  @media (max-width: 680px) {{
    .hero, .theme-card, .corpus-section {{ padding: 1.25rem; }}
    .search-input {{ min-width: 100%; }}
  }}
</style>
</head>
<body>

<header class="masthead">
  <div class="masthead-inner">
    <div class="brand">
      <span class="brand-dot" aria-hidden="true"></span>
      <span>Signal-Desk OS · NVIDIA RL for Real (2026)</span>
    </div>
    <nav class="nav-links" aria-label="Primary links">
      <a href="learn.html">Active Learning Workbench</a>
      <a href="{DRIVE_NOTEBOOKLM_URL}" target="_blank" rel="noopener">NotebookLM Drive</a>
      <a href="{GITHUB_BASE}/analysis/survey/themes-and-3-lens-survey.md" target="_blank" rel="noopener">3-Lens Survey</a>
      <a href="{GITHUB_REPO}" target="_blank" rel="noopener">GitHub Repo</a>
    </nav>
  </div>
</header>

<main class="container">
  <section class="hero">
    <div class="hero-kicker">First-Principles Course Synthesis · Evidence-Pinned Edition</div>
    <h1>NVIDIA “RL for Real” (2026) — Editorial Signal-Desk Reader</h1>
    <p class="hero-sub">
      An evidence-pinned synthesis of NVIDIA Research’s 14-lecture real-world reinforcement learning curriculum paired with
      2024–2026 frontier triangulation across Academia, Industrial Labs, and Industry Production Reality. Every pillar pairs
      everyday-words-first mental models (MML), a 5-Rung Why-Ladder anchored to one of 6 fundamental limits, and deterministic Zero-GPU Python labs.
    </p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="learn.html">Open Active Learning Workbench &rarr;</a>
      <a class="btn" href="{DRIVE_NOTEBOOKLM_URL}" target="_blank" rel="noopener">Google Drive NotebookLM Folder</a>
      <a class="btn" href="{GITHUB_BASE}/analysis/survey/themes-and-3-lens-survey.md" target="_blank" rel="noopener">Read 3-Lens Survey</a>
      <a class="btn" href="{GITHUB_REPO}" target="_blank" rel="noopener">Browse GitHub Repository</a>
    </div>
    <div class="stats-grid">
      <div class="stat"><div class="stat-val">{len(packets)}</div><div class="stat-label">Validated Pillars</div></div>
      <div class="stat"><div class="stat-val">{len(ingested)} Decks</div><div class="stat-label">{total_pages} Pinned Slide Pages</div></div>
      <div class="stat"><div class="stat-val">{len(frontier)}</div><div class="stat-label">Frontier Primary Briefs</div></div>
      <div class="stat"><div class="stat-val">{len(labs)} Labs</div><div class="stat-label">Zero-GPU Verified</div></div>
      <div class="stat"><div class="stat-val">SHA-256</div><div class="stat-label">100% Source Pinned</div></div>
    </div>
  </section>

  <section class="controls" aria-label="Filter themes by fundamental limit">
    <div class="controls-top">
      <div class="controls-title">Filter by 6 Fundamental Limits (<span id="visible-count">{len(packets)}</span> shown)</div>
      <input type="search" id="search-box" class="search-input" placeholder="Search themes, terms, labs, or papers…" aria-label="Search themes">
    </div>
    <div class="filter-bar" id="filter-bar">
      {"".join(filter_chips)}
    </div>
  </section>

  <section class="themes-list" id="themes-list">
    {cards_html}
  </section>

  <div class="empty-state" id="empty-state">
    No themes match the active fundamental limit and search filter. Click <strong>All Themes</strong> to reset.
  </div>

  <section class="corpus-section" id="provenance">
    <h2>SHA-256 Pinned Source Corpus</h2>
    <p class="corpus-sub">
      Every survey, MML packet, and Zero-GPU lab in this repository traces directly back to these locally verified files.
    </p>
    <div class="corpus-grid">
      <div>
        <h3>Primary Course Slide Decks ({len(ingested)} files · {total_pages} pages)</h3>
        <table class="metrics-table">
          <thead><tr><th>Key</th><th>Local File</th><th class="num">Pages</th><th>SHA-256</th></tr></thead>
          <tbody>{ingested_rows}</tbody>
        </table>
      </div>
      <div>
        <h3>External State-of-the-Field Frontier Briefs ({len(frontier)} files)</h3>
        <table class="metrics-table">
          <thead><tr><th>Frontier Brief</th><th>Lenses</th><th>SHA-256</th></tr></thead>
          <tbody>{frontier_rows}</tbody>
        </table>
      </div>
    </div>
  </section>

  <footer>
    Built by <code>scripts/build_reader.py</code> on {built_date} ·
    <a href="learn.html">Active Learning Workbench</a> ·
    <a href="{DRIVE_NOTEBOOKLM_URL}" target="_blank" rel="noopener">Synced NotebookLM Docs</a> ·
    <a href="{GITHUB_REPO}" target="_blank" rel="noopener">mehtama1234/nvidia-rl-for-real-concepts-research</a>
  </footer>
</main>

<script>
(function() {{
  const cards = Array.from(document.querySelectorAll('.theme-card'));
  const chips = Array.from(document.querySelectorAll('.filter-chip'));
  const searchBox = document.getElementById('search-box');
  const visibleCount = document.getElementById('visible-count');
  const emptyState = document.getElementById('empty-state');
  let activeLimit = 'all';

  function applyFilters() {{
    const q = (searchBox.value || '').trim().toLowerCase();
    let shown = 0;
    cards.forEach(card => {{
      const matchLimit = activeLimit === 'all' || card.dataset.limit === activeLimit;
      const matchSearch = !q || (card.dataset.search || '').includes(q);
      const show = matchLimit && matchSearch;
      card.classList.toggle('hidden', !show);
      if (show) shown += 1;
    }});
    visibleCount.textContent = String(shown);
    emptyState.style.display = shown === 0 ? 'block' : 'none';
  }}

  chips.forEach(chip => {{
    chip.addEventListener('click', () => {{
      chips.forEach(c => c.classList.remove('active'));
      chip.classList.add('active');
      activeLimit = chip.dataset.filter || 'all';
      applyFilters();
    }});
  }});

  searchBox.addEventListener('input', applyFilters);

  document.querySelectorAll('.theme-card').forEach(card => {{
    const btns = Array.from(card.querySelectorAll('.tab-btn'));
    const panels = Array.from(card.querySelectorAll('.tab-panel'));
    btns.forEach(btn => {{
      btn.addEventListener('click', () => {{
        const targetId = btn.dataset.tab;
        btns.forEach(b => {{
          b.classList.toggle('active', b === btn);
          b.setAttribute('aria-selected', b === btn ? 'true' : 'false');
        }});
        panels.forEach(p => {{
          p.classList.toggle('active', p.id === targetId);
        }});
      }});
    }});
  }});
}})();
</script>
</body>
</html>
"""


def main() -> None:
    out_path = REPO_ROOT / "site" / "index.html"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rendered = build_html()
    out_path.write_text(rendered, encoding="utf-8")
    print(f"Generated {out_path} ({len(rendered.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
