#!/usr/bin/env python3
"""Signal Desk Studio — Interactive Course Reader Compiler.

Reads ONLY verified local JSON/Markdown artifacts in the repository:
  - mml/*.json (8 validated 5-Rung Why-Ladder + 3-Layer MML packets)
  - papers/findings-ledger.json (16-entry evidence ledger)
  - data/exports/lab-verification-results.json (8 deterministic Zero-GPU labs)
  - data/exports/notebooklm/* (24 NotebookLM podcast kit files)
  - signal-desk.json (repository metadata)

Compiles two self-contained, zero-build-dependency HTML/CSS/JS pages:
  - site/index.html (Flagship Signal Desk Studio editorial reader)
  - site/learn.html (Active Learning Practice Deck + Live Toy workbench)
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parent.parent

FUNDAMENTAL_LIMITS: List[Dict[str, str]] = [
    {
        "id": "information",
        "label": "Information",
        "short": "What is hidden or noisy",
        "desc": "Partial observability, unknown dynamics, or irreducible stochasticity that limits what any learner can know.",
    },
    {
        "id": "waiting_or_movement",
        "label": "Waiting / Movement",
        "short": "Latency & search budgets",
        "desc": "Inference-time ceilings, microsecond hardware budgets, and combinatorial search horizons.",
    },
    {
        "id": "feedback_or_delay",
        "label": "Feedback / Delay",
        "short": "Credit across time",
        "desc": "Delayed outcomes, RTT telemetry lag, and long denoising or reasoning horizons that blur credit assignment.",
    },
    {
        "id": "sample_support",
        "label": "Sample Support",
        "short": "Coverage of rare states",
        "desc": "Finite trajectories, off-policy distribution mismatch, and sparse exploration in large state spaces.",
    },
    {
        "id": "boundary_constraint",
        "label": "Boundary Constraint",
        "short": "Physics & safety walls",
        "desc": "Actuator limits, realism manifolds, trust-region step bounds, and real-world physical contact shifts.",
    },
    {
        "id": "incentive_or_proxy_gap",
        "label": "Incentive / Proxy Gap",
        "short": "Metric vs. true goal",
        "desc": "Misalignment between a numerical proxy score and the true objective, inviting reward hacking or shortcuts.",
    },
]


def safe_json_for_script(obj: Any) -> str:
    """Serialize JSON safely for embedding inside an HTML <script> tag."""
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("</", "<\\/")
        .replace("<!--", "<\\!--")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def slug_to_label(slug: str) -> str:
    parts = slug.split("-")
    num = parts[0] if parts and parts[0].isdigit() else ""
    words = parts[1:] if num else parts
    acronyms = {"rl", "ppo", "vrp", "llms", "rlhf", "rlvr", "sim2real", "pd", "dr"}
    formatted = [w.upper() if w.lower() in acronyms else w.capitalize() for w in words]
    return f"{num} · {' '.join(formatted)}" if num else " ".join(formatted)


def load_repo_data(root: Path) -> Dict[str, Any]:
    """Load all verified artifacts from the repository without inventing data."""
    sd_path = root / "signal-desk.json"
    sd_cfg = json.loads(sd_path.read_text(encoding="utf-8")) if sd_path.exists() else {}

    # 1. Load 8 MML packets
    mml_dir = root / "mml"
    mml_files = sorted(mml_dir.glob("*.json"))
    if not mml_files:
        raise FileNotFoundError(f"No MML JSON files found in {mml_dir}")

    # 2. Load lab verification results
    lab_path = root / "data" / "exports" / "lab-verification-results.json"
    lab_data = json.loads(lab_path.read_text(encoding="utf-8")) if lab_path.exists() else {"labs": []}
    labs_list: List[Dict[str, Any]] = lab_data.get("labs", [])
    labs_by_prefix: Dict[str, Dict[str, Any]] = {}
    for lab in labs_list:
        lid = lab.get("lab_id", "")
        if lid.startswith("lab") and len(lid) >= 5 and lid[3:5].isdigit():
            labs_by_prefix[lid[3:5]] = lab

    # 3. Load NotebookLM files
    nlm_dir = root / "data" / "exports" / "notebooklm"
    nlm_files: List[Dict[str, Any]] = []
    if nlm_dir.exists():
        for p in sorted(nlm_dir.iterdir()):
            if not p.is_file() or p.name == "INDEX.md":
                continue
            name = p.name
            kind = "other"
            theme_slug = ""
            if name.endswith("-clean-writeup.md"):
                kind = "clean_writeup"
                theme_slug = name[: -len("-clean-writeup.md")]
            elif name.endswith("-notebooklm-source.md"):
                kind = "notebooklm_source"
                theme_slug = name[: -len("-notebooklm-source.md")]
            elif name.endswith("-podcast-prompt.txt"):
                kind = "podcast_prompt"
                theme_slug = name[: -len("-podcast-prompt.txt")]
            nlm_files.append(
                {
                    "filename": name,
                    "rel_path": str(p.relative_to(root)),
                    "theme_slug": theme_slug,
                    "kind": kind,
                    "bytes": p.stat().st_size,
                }
            )

    themes: List[Dict[str, Any]] = []
    for idx, p in enumerate(mml_files, start=1):
        pkt = json.loads(p.read_text(encoding="utf-8"))
        slug = p.stem
        num = slug[:2] if len(slug) >= 2 and slug[:2].isdigit() else f"{idx:02d}"
        paired_lab = labs_by_prefix.get(num)
        paired_nlm = [f for f in nlm_files if f["theme_slug"] == slug]
        acc = pkt.get("answer_changing_condition") or pkt.get("boundary") or ""
        themes.append(
            {
                "index": idx,
                "num": num,
                "slug": slug,
                "short_label": slug_to_label(slug),
                "id": pkt.get("id", ""),
                "title": pkt.get("title", ""),
                "question_and_purpose": pkt.get("question_and_purpose", ""),
                "everyday_words": pkt.get("everyday_words", []),
                "layer_1_plain_answer": pkt.get("layer_1_plain_answer", ""),
                "answer_changing_condition": acc,
                "boundary": pkt.get("boundary", ""),
                "why_ladder": pkt.get("why_ladder", {}),
                "familiar_situation": pkt.get("familiar_situation", {}),
                "concepts": pkt.get("concepts", []),
                "relationships": pkt.get("relationships", []),
                "mechanism": pkt.get("mechanism", []),
                "precise_terms": pkt.get("precise_terms", []),
                "evidence": pkt.get("evidence", {}),
                "challenge": pkt.get("challenge", ""),
                "transfer": pkt.get("transfer", {}),
                "rubric": pkt.get("rubric", {}),
                "revision_data": pkt.get("revision_data", {}),
                "mml_rel_path": str(p.relative_to(root)),
                "lab": paired_lab,
                "notebooklm": paired_nlm,
            }
        )

    # 4. Load 16-entry findings ledger
    ledger_path = root / "papers" / "findings-ledger.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.exists() else {}

    all_claims_false = all(
        (t.get("revision_data", {}).get("claims_allowed") is False) for t in themes
    ) and (ledger.get("claims_allowed") is False)

    return {
        "repo": sd_cfg.get("domain_id", root.name),
        "course_url": (sd_cfg.get("watch_urls") or ["https://nvlabs.github.io/rl-for-real/"])[0],
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "governance": {
            "review_status": ledger.get("review_status", "draft_awaiting_meaning_review"),
            "claims_allowed": False if all_claims_false else bool(ledger.get("claims_allowed", False)),
            "seal_text": "DRAFT_ONLY · claims_allowed: false",
        },
        "limits": FUNDAMENTAL_LIMITS,
        "themes": themes,
        "ledger": ledger.get("papers", []),
        "labs": labs_list,
        "labs_generated_at": lab_data.get("generated_at", ""),
        "notebooklm_files": nlm_files,
    }


SHARED_CSS = r"""
:root {
  --ink: #1d1815;
  --paper: #f7f4ee;
  --surface: #fbf7f0;
  --sand: #ece4d5;
  --rust: #c8522a;
  --rust-dark: #933818;
  --rust-soft: #f7e6de;
  --green: #456657;
  --green-soft: #e6efea;
  --rule: #c9c0b1;
  --rule-strong: #8f7d69;
  --muted: #635c53;
  --espresso: #2b231d;
  --on-espresso: #f7f4ee;
  --peach: #e3b98f;
  --peach-soft: #f5e6d3;

  --font-serif: 'Source Serif 4', Georgia, 'Times New Roman', serif;
  --font-sans: 'Source Sans 3', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --font-cond: 'Barlow Condensed', 'Arial Narrow', system-ui, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, 'SFMono-Regular', Menlo, monospace;

  --radius: 6px;
  --radius-sm: 4px;
  --shadow-float: 0 12px 32px -8px rgba(29, 24, 21, 0.24);
  --wrap: 1320px;
}

*, *::before, *::after { box-sizing: border-box; }

html {
  background: var(--paper);
  color: var(--ink);
  font-family: var(--font-sans);
  font-size: 16px;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
  scroll-behavior: smooth;
}

body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  overflow-x: clip;
  min-height: 100vh;
}

a { color: var(--rust-dark); text-underline-offset: 3px; }
a:hover { color: var(--rust); }

button, input, textarea, select {
  font: inherit;
  color: inherit;
}

button { cursor: pointer; }

:focus-visible {
  outline: 3px solid var(--ink);
  outline-offset: 2px;
}

.wrap {
  width: 100%;
  max-width: var(--wrap);
  margin: 0 auto;
  padding: 0 24px;
}

/* ─── Masthead ─── */
.masthead {
  background: var(--surface);
  border-bottom: 2px solid var(--ink);
  position: sticky;
  top: 0;
  z-index: 30;
}

.masthead-top {
  background: var(--espresso);
  color: var(--on-espresso);
  font-family: var(--font-cond);
  font-size: 13px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  padding: 6px 0;
}

.masthead-top-inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px 16px;
}

.gov-seal {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 2px 10px;
  border: 1px solid var(--peach);
  border-radius: 999px;
  background: rgba(200, 82, 42, 0.22);
  color: #fde9d8;
  font-weight: 600;
  letter-spacing: 0.06em;
}

.gov-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--rust);
  display: inline-block;
  box-shadow: 0 0 0 2px rgba(200, 82, 42, 0.4);
}

.masthead-main {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  padding: 14px 0;
}

.brand {
  display: flex;
  flex-direction: column;
  gap: 2px;
  text-decoration: none;
  color: var(--ink);
}

.brand-kicker {
  font-family: var(--font-cond);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--rust);
}

.brand-title {
  font-family: var(--font-serif);
  font-size: clamp(20px, 2.2vw, 26px);
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.015em;
}

.nav-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 8px 13px;
  min-height: 38px;
  border: 1.5px solid var(--rule-strong);
  border-radius: var(--radius-sm);
  background: var(--surface);
  color: var(--ink);
  font-family: var(--font-cond);
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  text-decoration: none;
  transition: background 120ms ease, border-color 120ms ease, color 120ms ease;
}

.btn:hover {
  background: var(--sand);
  border-color: var(--ink);
  color: var(--ink);
}

.btn-primary {
  background: var(--espresso);
  border-color: var(--espresso);
  color: var(--on-espresso);
}

.btn-primary:hover {
  background: var(--ink);
  border-color: var(--ink);
  color: var(--on-espresso);
}

.btn-rust {
  background: var(--rust);
  border-color: var(--rust);
  color: #fff;
}

.btn-rust:hover {
  background: var(--rust-dark);
  border-color: var(--rust-dark);
  color: #fff;
}

.btn-green {
  background: var(--green);
  border-color: var(--green);
  color: #fff;
}

.kbd {
  font-family: var(--font-mono);
  font-size: 11px;
  padding: 1px 6px;
  border-radius: 3px;
  background: var(--sand);
  border: 1px solid var(--rule-strong);
  color: var(--ink);
}

/* ─── Hero Banner ─── */
.hero {
  padding: 28px 0 22px;
  border-bottom: 1px solid var(--rule);
  background: linear-gradient(180deg, var(--surface) 0%, var(--paper) 100%);
}

.hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr);
  gap: 24px;
  align-items: end;
}

.eyebrow {
  font-family: var(--font-cond);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--rust);
  margin: 0 0 6px;
}

.hero h1 {
  font-family: var(--font-serif);
  font-size: clamp(28px, 3.6vw, 44px);
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  margin: 0 0 10px;
}

.hero-deck {
  font-family: var(--font-serif);
  font-size: 17px;
  line-height: 1.55;
  color: var(--muted);
  margin: 0;
  max-width: 64ch;
}

.stat-strip {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
}

.stat-box {
  background: var(--surface);
  border: 1px solid var(--rule);
  border-top: 3px solid var(--espresso);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
}

.stat-num {
  font-family: var(--font-cond);
  font-size: 28px;
  font-weight: 700;
  line-height: 1;
  color: var(--ink);
}

.stat-label {
  font-family: var(--font-cond);
  font-size: 12px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--muted);
  margin-top: 4px;
}

/* ─── Fundamental Limits Bar ─── */
.limits-section {
  padding: 18px 0;
  border-bottom: 1px solid var(--rule);
  background: var(--sand);
}

.limits-header {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px;
  margin-bottom: 12px;
}

.limits-title {
  font-family: var(--font-cond);
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  margin: 0;
}

.limits-sub {
  font-size: 13px;
  color: var(--muted);
  margin: 0;
}

.limits-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.limit-pill {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 7px 12px;
  border-radius: 999px;
  border: 1.5px solid var(--rule-strong);
  background: var(--surface);
  color: var(--ink);
  font-family: var(--font-cond);
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  transition: all 120ms ease;
}

.limit-pill:hover {
  border-color: var(--ink);
  background: var(--peach-soft);
}

.limit-pill.active {
  background: var(--espresso);
  border-color: var(--espresso);
  color: var(--on-espresso);
}

.limit-pill .cnt {
  font-family: var(--font-mono);
  font-size: 11px;
  padding: 1px 6px;
  border-radius: 999px;
  background: rgba(29, 24, 21, 0.1);
}

.limit-pill.active .cnt {
  background: rgba(247, 244, 238, 0.2);
}

/* ─── Badges & Tags ─── */
.badge {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 2px 9px;
  border-radius: 999px;
  font-family: var(--font-cond);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  border: 1px solid var(--rule-strong);
  background: var(--sand);
  color: var(--ink);
}

.badge-rust {
  background: var(--rust-soft);
  border-color: var(--rust);
  color: var(--rust-dark);
}

.badge-green {
  background: var(--green-soft);
  border-color: var(--green);
  color: var(--green);
}

.badge-mono {
  font-family: var(--font-mono);
  font-size: 11px;
  text-transform: none;
  letter-spacing: 0;
  background: var(--paper);
  border: 1px solid var(--rule);
  color: var(--muted);
}

/* ─── Main Studio Explorer ─── */
.section {
  padding: 28px 0;
  border-bottom: 1px solid var(--rule);
}

.section-head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 18px;
}

.section-head h2 {
  font-family: var(--font-serif);
  font-size: clamp(22px, 2.4vw, 28px);
  font-weight: 700;
  margin: 0;
  line-height: 1.15;
}

.explorer-grid {
  display: grid;
  grid-template-columns: 320px minmax(0, 1fr);
  gap: 22px;
  align-items: start;
}

.theme-rail {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.theme-card-btn {
  width: 100%;
  text-align: left;
  background: var(--surface);
  border: 1.5px solid var(--rule);
  border-left: 4px solid var(--rule-strong);
  border-radius: var(--radius);
  padding: 12px 14px;
  transition: all 120ms ease;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.theme-card-btn:hover {
  border-color: var(--rule-strong);
  background: #fffdf9;
}

.theme-card-btn.active {
  border-color: var(--espresso);
  border-left-color: var(--rust);
  background: var(--peach-soft);
}

.theme-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.theme-num {
  font-family: var(--font-cond);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--rust-dark);
}

.theme-card-title {
  font-family: var(--font-serif);
  font-size: 15px;
  font-weight: 600;
  line-height: 1.3;
  color: var(--ink);
}

.pin-btn {
  border: 1px solid var(--rule-strong);
  background: var(--paper);
  color: var(--muted);
  border-radius: 4px;
  padding: 2px 7px;
  font-family: var(--font-cond);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
}

.pin-btn.pinned {
  background: var(--rust);
  border-color: var(--rust);
  color: #fff;
}

/* ─── Detail Sheet ─── */
.detail-sheet {
  background: var(--surface);
  border: 1.5px solid var(--rule-strong);
  border-top: 4px solid var(--espresso);
  border-radius: var(--radius);
  padding: 24px;
  min-width: 0;
}

.detail-meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
}

.detail-title {
  font-family: var(--font-serif);
  font-size: clamp(22px, 2.5vw, 30px);
  font-weight: 700;
  line-height: 1.2;
  margin: 0 0 8px;
}

.detail-purpose {
  font-family: var(--font-serif);
  font-size: 16px;
  color: var(--muted);
  margin: 0 0 18px;
}

.tabs-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  border-bottom: 2px solid var(--rule);
  padding-bottom: 10px;
  margin-bottom: 20px;
}

.tab-btn {
  padding: 8px 14px;
  border: 1.5px solid var(--rule);
  border-radius: var(--radius-sm);
  background: var(--paper);
  color: var(--ink);
  font-family: var(--font-cond);
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  transition: all 120ms ease;
}

.tab-btn:hover {
  border-color: var(--ink);
  background: var(--sand);
}

.tab-btn[aria-selected="true"] {
  background: var(--espresso);
  border-color: var(--espresso);
  color: var(--on-espresso);
}

.tab-panel { min-width: 0; }

.word-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}

.word-pill {
  background: var(--peach-soft);
  border: 1px solid var(--rust);
  color: var(--rust-dark);
  font-family: var(--font-cond);
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  padding: 4px 11px;
  border-radius: 999px;
}

.prose-lead {
  font-family: var(--font-serif);
  font-size: 18px;
  line-height: 1.65;
  color: var(--ink);
  margin: 0 0 18px;
}

.callout {
  border-radius: var(--radius-sm);
  padding: 14px 16px;
  margin: 14px 0;
  border: 1px solid var(--rule);
  border-left: 4px solid var(--espresso);
  background: var(--paper);
}

.callout-rust {
  background: var(--rust-soft);
  border-color: #e4b6a4;
  border-left-color: var(--rust);
}

.callout-green {
  background: var(--green-soft);
  border-color: #b7cfc3;
  border-left-color: var(--green);
}

.callout-label {
  font-family: var(--font-cond);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  margin: 0 0 5px;
  color: var(--espresso);
}

.callout-rust .callout-label { color: var(--rust-dark); }
.callout-green .callout-label { color: var(--green); }

.concept-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 10px;
  margin-top: 14px;
}

.concept-item {
  background: var(--paper);
  border: 1px solid var(--rule);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
}

.concept-item strong {
  display: block;
  font-family: var(--font-cond);
  font-size: 14px;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--rust-dark);
  margin-bottom: 3px;
}

/* ─── 5-Rung Why-Ladder ─── */
.ladder {
  display: flex;
  flex-direction: column;
  gap: 0;
  position: relative;
}

.rung {
  display: grid;
  grid-template-columns: 44px minmax(0, 1fr);
  gap: 14px;
  padding: 14px 0;
  position: relative;
}

.rung:not(:last-child)::before {
  content: "";
  position: absolute;
  left: 21px;
  top: 44px;
  bottom: -14px;
  width: 2px;
  background: var(--rule-strong);
}

.rung-num {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: var(--espresso);
  color: var(--on-espresso);
  font-family: var(--font-cond);
  font-size: 18px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  z-index: 1;
}

.rung-5 .rung-num { background: var(--rust); }

.rung-body {
  background: var(--paper);
  border: 1px solid var(--rule);
  border-radius: var(--radius-sm);
  padding: 12px 16px;
}

.rung-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  margin-bottom: 6px;
}

.rung-label {
  font-family: var(--font-cond);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--rust-dark);
}

.rung-text {
  font-family: var(--font-serif);
  font-size: 16px;
  line-height: 1.55;
  margin: 0;
}

/* ─── Formal Terms & Lab Card ─── */
.term-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 10px;
  margin-bottom: 16px;
}

.term-card {
  background: var(--paper);
  border: 1px solid var(--rule);
  border-radius: var(--radius-sm);
  padding: 12px;
}

.term-name {
  font-family: var(--font-serif);
  font-weight: 700;
  font-size: 16px;
  margin-bottom: 4px;
}

.term-anchor {
  font-size: 14px;
  color: var(--muted);
}

.lab-panel {
  background: var(--paper);
  border: 1.5px solid var(--green);
  border-radius: var(--radius);
  padding: 16px;
  margin-top: 16px;
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 8px;
  margin: 12px 0;
}

.metric-chip {
  background: var(--surface);
  border: 1px solid var(--rule);
  border-radius: var(--radius-sm);
  padding: 8px 10px;
}

.metric-val {
  font-family: var(--font-mono);
  font-size: 16px;
  font-weight: 600;
  color: var(--ink);
}

.metric-key {
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--muted);
  word-break: break-word;
}

/* ─── Sim-to-Real Live Toy ─── */
.toy-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.25fr);
  gap: 22px;
  align-items: start;
}

.toy-panel {
  background: var(--surface);
  border: 1.5px solid var(--rule-strong);
  border-radius: var(--radius);
  padding: 20px;
}

.slider-group {
  margin-bottom: 16px;
}

.slider-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 5px;
}

.slider-label {
  font-family: var(--font-cond);
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
}

.slider-val {
  font-family: var(--font-mono);
  font-size: 14px;
  font-weight: 600;
  color: var(--rust-dark);
}

input[type="range"] {
  width: 100%;
  accent-color: var(--rust);
  height: 6px;
  cursor: pointer;
}

.gauge-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.trip-banner {
  width: 100%;
  padding: 10px 14px;
  border-radius: var(--radius-sm);
  font-family: var(--font-cond);
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  text-align: center;
}

.trip-safe {
  background: var(--green-soft);
  border: 1.5px solid var(--green);
  color: var(--green);
}

.trip-warn {
  background: var(--peach-soft);
  border: 1.5px solid var(--rust);
  color: var(--rust-dark);
}

.trip-fail {
  background: var(--rust);
  border: 1.5px solid var(--rust-dark);
  color: #fff;
}

/* ─── Evidence Ledger Table ─── */
.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
  align-items: center;
}

.input-field {
  padding: 8px 12px;
  border: 1.5px solid var(--rule-strong);
  border-radius: var(--radius-sm);
  background: var(--surface);
  min-height: 38px;
}

.table-wrap {
  width: 100%;
  overflow-x: auto;
  border: 1.5px solid var(--rule-strong);
  border-radius: var(--radius);
  background: var(--surface);
}

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 760px;
  font-size: 14px;
}

th {
  background: var(--sand);
  text-align: left;
  padding: 10px 12px;
  font-family: var(--font-cond);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.07em;
  text-transform: uppercase;
  border-bottom: 2px solid var(--rule-strong);
}

td {
  padding: 11px 12px;
  border-bottom: 1px solid var(--rule);
  vertical-align: top;
}

tr:last-child td { border-bottom: none; }
tr:hover td { background: rgba(236, 228, 213, 0.45); }

.sha-chip {
  font-family: var(--font-mono);
  font-size: 11px;
  padding: 2px 6px;
  border-radius: 3px;
  background: var(--paper);
  border: 1px solid var(--rule);
  color: var(--muted);
  display: inline-block;
  margin-top: 4px;
}

/* ─── NotebookLM Grid & Reading Queue ─── */
.nlm-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 14px;
}

.nlm-card {
  background: var(--surface);
  border: 1px solid var(--rule);
  border-radius: var(--radius);
  padding: 14px;
}

.nlm-card h4 {
  font-family: var(--font-serif);
  font-size: 15px;
  margin: 0 0 8px;
}

.nlm-file-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.nlm-file-list li {
  display: flex;
  justify-content: space-between;
  gap: 8px;
  font-size: 13px;
  padding: 5px 8px;
  background: var(--paper);
  border: 1px solid var(--rule);
  border-radius: 4px;
}

.queue-drawer {
  background: var(--surface);
  border: 1.5px solid var(--rust);
  border-radius: var(--radius);
  padding: 16px;
  margin-bottom: 18px;
}

/* ─── Command-K Modal ─── */
.modal-scrim {
  position: fixed;
  inset: 0;
  background: rgba(29, 24, 21, 0.62);
  display: none;
  align-items: flex-start;
  justify-content: center;
  padding: 8vh 16px 16px;
  z-index: 60;
}

.modal-scrim.open { display: flex; }

.modal-box {
  width: 100%;
  max-width: 680px;
  background: var(--surface);
  border: 2px solid var(--ink);
  border-radius: var(--radius);
  box-shadow: var(--shadow-float);
  overflow: hidden;
}

.modal-head {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  border-bottom: 1.5px solid var(--rule);
  background: var(--paper);
}

.modal-head input {
  flex: 1;
  border: none;
  background: transparent;
  font-size: 17px;
  outline: none;
}

.modal-results {
  max-height: 56vh;
  overflow-y: auto;
  padding: 8px;
}

.search-hit {
  width: 100%;
  text-align: left;
  border: 1px solid transparent;
  background: transparent;
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.search-hit:hover, .search-hit.selected {
  background: var(--peach-soft);
  border-color: var(--rust);
}

.search-hit-meta {
  font-family: var(--font-cond);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--rust-dark);
}

.search-hit-title {
  font-family: var(--font-serif);
  font-weight: 600;
  font-size: 15px;
}

.search-hit-snip {
  font-size: 13px;
  color: var(--muted);
}

/* ─── Footer ─── */
.footer {
  background: var(--espresso);
  color: var(--on-espresso);
  padding: 28px 0;
  margin-top: 24px;
  font-size: 14px;
}

.footer a { color: var(--peach); }

/* ─── Practice Deck (learn.html) ─── */
.deck-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.5fr) 320px;
  gap: 24px;
  align-items: start;
}

.deck-card {
  background: var(--surface);
  border: 1.5px solid var(--rule-strong);
  border-top: 4px solid var(--rust);
  border-radius: var(--radius);
  padding: 24px;
}

.deck-textarea {
  width: 100%;
  min-height: 110px;
  padding: 12px;
  border: 1.5px solid var(--rule-strong);
  border-radius: var(--radius-sm);
  background: var(--paper);
  font-family: var(--font-serif);
  font-size: 16px;
  line-height: 1.5;
  resize: vertical;
}

.grade-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 14px;
}

.grade-btn {
  flex: 1 1 130px;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  border: 1.5px solid var(--rule-strong);
  background: var(--paper);
  font-family: var(--font-cond);
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}

.grade-btn.strong.active { background: var(--green); border-color: var(--green); color: #fff; }
.grade-btn.partial.active { background: #a86b2d; border-color: #a86b2d; color: #fff; }
.grade-btn.review.active { background: var(--rust); border-color: var(--rust); color: #fff; }

.step-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 16px;
}

.step-dot {
  padding: 6px 11px;
  border-radius: var(--radius-sm);
  border: 1.5px solid var(--rule-strong);
  background: var(--surface);
  font-family: var(--font-cond);
  font-size: 13px;
  font-weight: 700;
}

.step-dot.current { border-color: var(--ink); background: var(--espresso); color: #fff; }
.step-dot.g-strong { border-color: var(--green); background: var(--green-soft); color: var(--green); }
.step-dot.g-partial { border-color: #a86b2d; background: var(--peach-soft); color: #7a4b19; }
.step-dot.g-review { border-color: var(--rust); background: var(--rust-soft); color: var(--rust-dark); }
.step-dot.current.g-strong,
.step-dot.current.g-partial,
.step-dot.current.g-review { box-shadow: 0 0 0 2px var(--ink); }

/* ─── Responsive ─── */
@media (max-width: 980px) {
  .hero-grid, .explorer-grid, .toy-grid, .deck-grid {
    grid-template-columns: minmax(0, 1fr);
  }
  .stat-strip {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 560px) {
  .wrap { padding: 0 14px; }
  .detail-sheet, .toy-panel, .deck-card { padding: 16px; }
  .masthead-main { padding: 10px 0; }
}

/* ─── Print Study Sheet ─── */
@media print {
  body { background: #fff; color: #000; font-size: 11pt; }
  .masthead-top, .nav-actions, .limits-section, .theme-rail, .tabs-bar,
  .modal-scrim, .toy-section, .filter-bar, .pin-btn, .footer, .no-print {
    display: none !important;
  }
  .masthead { position: static; border-bottom: 2px solid #000; background: #fff; }
  .explorer-grid { display: block; }
  .detail-sheet { border: 1px solid #000; padding: 14pt; background: #fff; }
  .callout { break-inside: avoid; }
  .table-wrap { overflow: visible; border: 1px solid #000; }
  table { min-width: 0; font-size: 9pt; }
}
"""


SIM2REAL_JS = r"""
/* ─── Deterministic Lab-08 Sim-to-Real 50 Hz / 500 Hz Joint Physics Toy ─── */
function runJointSim(mode, friction, mass, delayMs, kp, kd) {
  const dtPhys = 0.002; // 500 Hz physics
  const substeps = 10;  // 50 Hz policy (20 ms per tick)
  const nPolicySteps = 120;
  const delaySubsteps = Math.round(delayMs / 2);
  let q = 0.0, qd = 0.0, sqErr = 0.0, fell = false;
  const cmdBuf = new Array(delaySubsteps + 1).fill(0.0);
  const traceRef = [], traceQ = [];

  for (let step = 0; step < nPolicySteps; step++) {
    const tPol = step * 0.02;
    const qRef = 0.6 * Math.sin(2.5 * tPol);
    const qdRef = 0.6 * 2.5 * Math.cos(2.5 * tPol);
    const cmd = mode === 'pd'
      ? (qRef + 0.08 * qdRef)
      : (18.0 * (qRef - q) - 1.5 * qd);

    for (let s = 0; s < substeps; s++) {
      cmdBuf.push(cmd);
      const activeCmd = cmdBuf.shift();
      let tau = mode === 'pd' ? (kp * (activeCmd - q) - kd * qd) : activeCmd;
      tau = Math.max(-25.0, Math.min(25.0, tau));
      const qdd = (tau - friction * qd - 2.0 * Math.sin(q)) / mass;
      qd += qdd * dtPhys;
      q += qd * dtPhys;
      if (Math.abs(q) > 2.2) fell = true;
    }
    sqErr += (q - qRef) * (q - qRef);
    if (step % 2 === 0) {
      traceRef.push(qRef);
      traceQ.push(Math.max(-2.2, Math.min(2.2, q)));
    }
  }
  const rmse = fell ? 1.5 : Math.sqrt(sqErr / nPolicySteps);
  return { rmse: Number(rmse.toFixed(4)), fell, traceRef, traceQ };
}

function initSim2RealToy(rootEl) {
  if (!rootEl) return;
  const sFric = rootEl.querySelector('[data-slider="friction"]');
  const sDelay = rootEl.querySelector('[data-slider="delay"]');
  const sEnvs = rootEl.querySelector('[data-slider="envs"]');
  const vFric = rootEl.querySelector('[data-val="friction"]');
  const vDelay = rootEl.querySelector('[data-val="delay"]');
  const vEnvs = rootEl.querySelector('[data-val="envs"]');
  const needle = rootEl.querySelector('[data-gauge-needle]');
  const gaugeScore = rootEl.querySelector('[data-gauge-score]');
  const tripBox = rootEl.querySelector('[data-trip-banner]');
  const metricsOut = rootEl.querySelector('[data-toy-metrics]');
  const traceSvg = rootEl.querySelector('[data-trace-svg]');

  function update() {
    const friction = parseFloat(sFric.value);
    const delayMs = parseInt(sDelay.value, 10);
    const envsPow = parseInt(sEnvs.value, 10); // 4..12 => 16..4096
    const parallelEnvs = Math.pow(2, envsPow);

    vFric.textContent = friction.toFixed(2) + ' (nominal 0.60)';
    vDelay.textContent = delayMs + ' ms';
    vEnvs.textContent = parallelEnvs.toLocaleString() + ' envs';

    // Domain randomization gain calibration improves smoothly with log2(parallelEnvs)
    const drFrac = (envsPow - 4) / 8; // 0..1
    const kp = 30.0 + 14.0 * drFrac;
    const kd = 4.6 + 1.8 * drFrac;
    const mass = 1.0 + Math.abs(0.6 - friction) * 1.25;

    const rawRes = runJointSim('raw', friction, mass, delayMs, kp, kd);
    const pdRes = runJointSim('pd', friction, mass, delayMs, kp, kd);

    // Risk index 0..100 based on PD+DR RMSE vs disproof threshold (0.30 rad)
    const risk = Math.min(100, Math.round((pdRes.rmse / 0.45) * 100));
    const angle = -90 + (risk / 100) * 180;
    needle.setAttribute('transform', `rotate(${angle.toFixed(1)} 110 105)`);
    gaugeScore.textContent = `Risk ${risk}% · RMSE ${pdRes.rmse.toFixed(3)}`;

    if (pdRes.fell || pdRes.rmse >= 0.30) {
      tripBox.className = 'trip-banner trip-fail';
      tripBox.textContent = 'DISPROOF THRESHOLD TRIPPED — Sim-to-Real PD Boundary Breached (RMSE ≥ 0.30)';
    } else if (pdRes.rmse >= 0.20) {
      tripBox.className = 'trip-banner trip-warn';
      tripBox.textContent = 'CAUTION ZONE — Latency / Friction Shift Approaching Disproof Wall';
    } else {
      tripBox.className = 'trip-banner trip-safe';
      tripBox.textContent = 'WITHIN BOUNDARY — 500 Hz PD + DR Absorbs Shift (RMSE < 0.20)';
    }

    metricsOut.innerHTML = `
      <div class="metric-chip">
        <div class="metric-val">${pdRes.fell ? 'FELL' : pdRes.rmse.toFixed(4)}</div>
        <div class="metric-key">500 Hz PD + DR RMSE (rad)</div>
      </div>
      <div class="metric-chip">
        <div class="metric-val">${rawRes.fell ? 'FELL' : rawRes.rmse.toFixed(4)}</div>
        <div class="metric-key">50 Hz Raw Torque RMSE (rad)</div>
      </div>
      <div class="metric-chip">
        <div class="metric-val">Kp=${kp.toFixed(1)} / Kd=${kd.toFixed(1)}</div>
        <div class="metric-key">DR Calibrated Gains</div>
      </div>
      <div class="metric-chip">
        <div class="metric-val">${mass.toFixed(2)} kg</div>
        <div class="metric-key">Coupled Mass Shift</div>
      </div>
    `;

    // Render SVG trajectory sparkline
    const W = 420, H = 130, pad = 14;
    const n = pdRes.traceRef.length;
    const toPath = (arr) => arr.map((v, i) => {
      const x = pad + (i / (n - 1)) * (W - 2 * pad);
      const y = H / 2 - (v / 1.4) * (H / 2 - pad);
      return `${i === 0 ? 'M' : 'L'}${x.toFixed(1)},${Math.max(6, Math.min(H - 6, y)).toFixed(1)}`;
    }).join(' ');

    traceSvg.innerHTML = `
      <line x1="${pad}" y1="${H/2}" x2="${W-pad}" y2="${H/2}" stroke="#c9c0b1" stroke-dasharray="4 4" />
      <path d="${toPath(rawRes.traceQ)}" fill="none" stroke="#c8522a" stroke-width="1.8" stroke-opacity="0.7" />
      <path d="${toPath(pdRes.traceRef)}" fill="none" stroke="#8f7d69" stroke-width="1.5" stroke-dasharray="3 3" />
      <path d="${toPath(pdRes.traceQ)}" fill="none" stroke="#456657" stroke-width="2.4" />
    `;
  }

  [sFric, sDelay, sEnvs].forEach(el => el.addEventListener('input', update));
  update();
}
"""


def build_index_html(data: Dict[str, Any]) -> str:
    payload_json = safe_json_for_script(data)
    gov = data["governance"]
    n_themes = len(data["themes"])
    n_ledger = len(data["ledger"])
    n_labs = len(data["labs"])
    n_nlm = len(data["notebooklm_files"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Signal Desk Studio — NVIDIA RL for Real</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Mono:wght@400;600&family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&display=swap" rel="stylesheet" />
  <style>{SHARED_CSS}</style>
</head>
<body>
  <header class="masthead">
    <div class="masthead-top">
      <div class="wrap masthead-top-inner">
        <span>Signal Desk Studio · First-Principles Course Edition · {data['repo']}</span>
        <span class="gov-seal" title="Human Meaning Review pending before external claims">
          <span class="gov-dot" aria-hidden="true"></span>
          {gov['seal_text']}
        </span>
      </div>
    </div>
    <div class="wrap masthead-main">
      <a class="brand" href="earlier-index.html">
        <span class="brand-kicker">NVIDIA Research · RL for Real (14 Lectures)</span>
        <span class="brand-title">Signal Desk Studio Reader</span>
      </a>
      <nav class="nav-actions" aria-label="Primary actions">
        <button type="button" class="btn" id="openSearchBtn" aria-label="Open instant search">
          <span>Search</span> <span class="kbd">⌘K</span>
        </button>
        <button type="button" class="btn" id="toggleQueueBtn">
          <span>Reading Queue</span> <span class="kbd" id="queueCount">0</span>
        </button>
        <button type="button" class="btn" id="printBtn">Print Study Sheet</button>
        <a class="btn btn-rust" href="learn.html">Practice Deck →</a>
      </nav>
    </div>
  </header>

  <section class="hero">
    <div class="wrap hero-grid">
      <div>
        <p class="eyebrow">Evidence-Pinned · 5-Rung Why-Ladder · 3-Layer MML</p>
        <h1>Reinforcement Learning for Real-World Systems</h1>
        <p class="hero-deck">
          Every concept starts in plain everyday words, climbs five causal rungs down to one of six
          fundamental limits, names where its analogy breaks, and pins exact SHA-256 lecture sources
          and deterministic Zero-GPU labs.
        </p>
      </div>
      <div class="stat-strip" aria-label="Repository inventory">
        <div class="stat-box">
          <div class="stat-num">{n_themes}</div>
          <div class="stat-label">MML Themes</div>
        </div>
        <div class="stat-box">
          <div class="stat-num">{n_ledger}</div>
          <div class="stat-label">Ledger Findings</div>
        </div>
        <div class="stat-box">
          <div class="stat-num">{n_labs}</div>
          <div class="stat-label">Zero-GPU Labs</div>
        </div>
        <div class="stat-box">
          <div class="stat-num">{n_nlm}</div>
          <div class="stat-label">NotebookLM Files</div>
        </div>
      </div>
    </div>
  </section>

  <section class="limits-section" aria-label="Six Fundamental Limits Filter">
    <div class="wrap">
      <div class="limits-header">
        <h2 class="limits-title">Six Fundamental Limits</h2>
        <p class="limits-sub" id="limitHint">Click any limit to filter the 8 themes and highlight the constraint it hits.</p>
      </div>
      <div class="limits-bar" id="limitsBar"></div>
    </div>
  </section>

  <main>
    <section class="section" id="explorer">
      <div class="wrap">
        <div id="queueDrawer" class="queue-drawer no-print" hidden></div>

        <div class="section-head">
          <div>
            <p class="eyebrow">Interactive 3-Layer MML &amp; 5-Rung Why-Ladder</p>
            <h2>Course Concept Explorer</h2>
          </div>
          <span class="badge badge-mono" id="activeFilterTag">Showing all {n_themes} themes</span>
        </div>

        <div class="explorer-grid">
          <aside class="theme-rail" id="themeRail" aria-label="Course themes"></aside>
          <article class="detail-sheet" id="detailSheet" aria-live="polite"></article>
        </div>
      </div>
    </section>

    <section class="section toy-section" id="live-toy">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow">Lecture 14 &amp; Lab 08 · Deterministic Client-Side Physics</p>
            <h2>Sim-to-Real &amp; Falsifier Live Toy</h2>
          </div>
          <span class="badge badge-rust">Interactive Intuition Simulator · Disproof Threshold = 0.30 rad</span>
        </div>

        <div class="toy-grid" id="sim2realToy">
          <div class="toy-panel">
            <div class="slider-group">
              <div class="slider-row">
                <label class="slider-label" for="sl-friction">Domain Friction Mismatch</label>
                <span class="slider-val" data-val="friction">0.25</span>
              </div>
              <input id="sl-friction" data-slider="friction" type="range" min="0.10" max="0.90" step="0.05" value="0.25" />
            </div>
            <div class="slider-group">
              <div class="slider-row">
                <label class="slider-label" for="sl-delay">Control Delay (ms)</label>
                <span class="slider-val" data-val="delay">20 ms</span>
              </div>
              <input id="sl-delay" data-slider="delay" type="range" min="0" max="60" step="2" value="20" />
            </div>
            <div class="slider-group">
              <div class="slider-row">
                <label class="slider-label" for="sl-envs">Parallel Envs (DR Coverage)</label>
                <span class="slider-val" data-val="envs">1,024 envs</span>
              </div>
              <input id="sl-envs" data-slider="envs" type="range" min="4" max="12" step="1" value="10" />
            </div>
            <p style="font-size:13px;color:var(--muted);margin:0;">
              Mirrors <code>labs/lab08_rl_for_diffusion_and_sim2real_robotics.py</code>: a 50 Hz RL policy
              commanding a 500 Hz PD spring-damper joint loop vs. 50 Hz raw torque under shifted friction,
              coupled mass, and actuator latency.
            </p>
          </div>

          <div class="toy-panel">
            <div class="gauge-wrap">
              <svg viewBox="0 0 220 122" width="240" height="132" role="img" aria-label="Sim-to-Real Falsifier Gauge">
                <path d="M 22 105 A 88 88 0 0 1 82 22" fill="none" stroke="#456657" stroke-width="14" stroke-linecap="round" />
                <path d="M 86 21 A 88 88 0 0 1 138 22" fill="none" stroke="#e3b98f" stroke-width="14" />
                <path d="M 142 23 A 88 88 0 0 1 198 105" fill="none" stroke="#c8522a" stroke-width="14" stroke-linecap="round" />
                <g data-gauge-needle transform="rotate(-30 110 105)">
                  <line x1="110" y1="105" x2="110" y2="28" stroke="#1d1815" stroke-width="3.5" stroke-linecap="round" />
                  <circle cx="110" cy="105" r="7" fill="#1d1815" />
                </g>
                <text x="110" y="120" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#635c53" data-gauge-score></text>
              </svg>
              <div class="trip-banner trip-safe" data-trip-banner></div>
              <div class="metrics-grid" style="width:100%;" data-toy-metrics></div>
              <div style="width:100%;">
                <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--muted);margin-bottom:4px;">
                  <span>Joint Angle Tracking (2.4s rollout)</span>
                  <span><strong style="color:#456657;">— 500 Hz PD+DR</strong> · <strong style="color:#c8522a;">— Raw Torque</strong> · -- Ref</span>
                </div>
                <svg data-trace-svg viewBox="0 0 420 130" width="100%" height="130" style="background:var(--paper);border:1px solid var(--rule);border-radius:4px;"></svg>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="ledger">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow">SHA-256 Pinned · {gov['review_status']} · claims_allowed: false</p>
            <h2>Evidence Findings Ledger ({n_ledger} Entries)</h2>
          </div>
        </div>
        <div class="filter-bar">
          <input type="search" id="ledgerSearch" class="input-field" placeholder="Filter findings, methods, failure modes..." style="flex:1 1 240px;" />
          <select id="ledgerLimitFilter" class="input-field" aria-label="Filter by fundamental limit">
            <option value="all">All Fundamental Limits</option>
          </select>
          <select id="ledgerInstFilter" class="input-field" aria-label="Filter by institution lens">
            <option value="all">All Lenses (Academia + Industrial Lab)</option>
            <option value="academia">Academia</option>
            <option value="industrial_lab">Industrial Lab</option>
          </select>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th style="width:24%;">Finding &amp; Source SHA-256</th>
                <th style="width:14%;">Limit &amp; Lens</th>
                <th style="width:22%;">What Changed</th>
                <th style="width:20%;">Measured Delta</th>
                <th style="width:20%;">Where It Breaks</th>
              </tr>
            </thead>
            <tbody id="ledgerBody"></tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section" id="notebooklm">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow">Audio &amp; Study Companion · {n_nlm} Generated Kit Files</p>
            <h2>NotebookLM Podcast Kit Index</h2>
          </div>
          <span class="badge badge-mono">data/exports/notebooklm/</span>
        </div>
        <div class="nlm-grid" id="nlmGrid"></div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;">
      <div>
        <strong>Signal Desk Studio</strong> · {data['repo']} · Compiled {data['generated_at']}
        <div style="color:#d6cab9;margin-top:4px;">
          Governance: <code>{gov['review_status']}</code> · <code>claims_allowed: false</code> ·
          Source course: <a href="{data['course_url']}" target="_blank" rel="noopener">{data['course_url']}</a>
        </div>
      </div>
      <div>
        <a href="learn.html">Open Active Learning Practice Deck →</a>
      </div>
    </div>
  </footer>

  <!-- ⌘K Instant Search Modal -->
  <div class="modal-scrim" id="searchModal" role="dialog" aria-modal="true" aria-label="Instant search">
    <div class="modal-box">
      <div class="modal-head">
        <span class="kbd">⌘K</span>
        <input type="text" id="searchInput" placeholder="Search 8 themes, 16 ledger findings, and 8 Zero-GPU labs..." autocomplete="off" />
        <button type="button" class="btn" id="closeSearchBtn" style="min-height:30px;padding:4px 10px;">Esc</button>
      </div>
      <div class="modal-results" id="searchResults"></div>
    </div>
  </div>

  <script id="signalDeskData" type="application/json">{payload_json}</script>
  <script>
  const DATA = JSON.parse(document.getElementById('signalDeskData').textContent);
  const LIMIT_MAP = Object.fromEntries(DATA.limits.map(l => [l.id, l]));
  const QUEUE_KEY = 'sd_rl_reading_queue_v1';

  const state = {{
    limitFilter: 'all',
    activeSlug: DATA.themes[0]?.slug || '',
    activeTab: 'layer1',
    queue: JSON.parse(localStorage.getItem(QUEUE_KEY) || '[]'),
    queueOpen: false,
    searchIdx: 0,
  }};

  function esc(str) {{
    return String(str ?? '')
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }}

  function saveQueue() {{
    localStorage.setItem(QUEUE_KEY, JSON.stringify(state.queue));
    document.getElementById('queueCount').textContent = state.queue.length;
    renderQueueDrawer();
  }}

  function togglePin(slug, ev) {{
    if (ev) ev.stopPropagation();
    if (state.queue.includes(slug)) {{
      state.queue = state.queue.filter(s => s !== slug);
    }} else {{
      state.queue.push(slug);
    }}
    saveQueue();
    renderRail();
    renderDetail();
  }}

  function renderQueueDrawer() {{
    const el = document.getElementById('queueDrawer');
    if (!state.queueOpen) {{ el.hidden = true; return; }}
    el.hidden = false;
    if (state.queue.length === 0) {{
      el.innerHTML = `<div style="display:flex;justify-content:space-between;align-items:center;">
        <strong>Personal Reading Queue (0 pinned)</strong>
        <button type="button" class="btn" onclick="state.queueOpen=false;renderQueueDrawer();">Close</button>
      </div>
      <p style="margin:8px 0 0;color:var(--muted);font-size:14px;">Click <strong>Pin</strong> on any theme card to build your review queue (stored locally in your browser).</p>`;
      return;
    }}
    const items = state.queue.map(slug => DATA.themes.find(t => t.slug === slug)).filter(Boolean);
    el.innerHTML = `
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;">
        <strong>Personal Reading Queue (${{items.length}} pinned)</strong>
        <div style="display:flex;gap:8px;">
          <button type="button" class="btn" id="clearQueueBtn">Clear All</button>
          <button type="button" class="btn" onclick="state.queueOpen=false;renderQueueDrawer();">Close</button>
        </div>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:8px;">
        ${{items.map(t => `<button type="button" class="btn" onclick="selectTheme('${{t.slug}}')">${{esc(t.num)}} · ${{esc(t.title.slice(0, 48))}}…</button>`).join('')}}
      </div>`;
    const clr = document.getElementById('clearQueueBtn');
    if (clr) clr.onclick = () => {{ state.queue = []; saveQueue(); renderRail(); renderDetail(); }};
  }}

  function renderLimitsBar() {{
    const bar = document.getElementById('limitsBar');
    const counts = {{}};
    DATA.themes.forEach(t => {{
      const lim = t.why_ladder?.fundamental_limit || '';
      counts[lim] = (counts[lim] || 0) + 1;
    }});
    const pills = [
      `<button type="button" class="limit-pill ${{state.limitFilter === 'all' ? 'active' : ''}}" data-limit="all">All Limits <span class="cnt">${{DATA.themes.length}}</span></button>`
    ];
    DATA.limits.forEach(l => {{
      const c = counts[l.id] || 0;
      pills.push(`<button type="button" class="limit-pill ${{state.limitFilter === l.id ? 'active' : ''}}" data-limit="${{l.id}}" title="${{esc(l.desc)}}">${{esc(l.label)}} <span class="cnt">${{c}}</span></button>`);
    }});
    bar.innerHTML = pills.join('');
    bar.querySelectorAll('.limit-pill').forEach(btn => {{
      btn.onclick = () => {{
        state.limitFilter = btn.dataset.limit;
        const filtered = getFilteredThemes();
        if (filtered.length && !filtered.some(t => t.slug === state.activeSlug)) {{
          state.activeSlug = filtered[0].slug;
        }}
        const hint = document.getElementById('limitHint');
        if (state.limitFilter === 'all') {{
          hint.textContent = 'Click any limit to filter the 8 themes and highlight the constraint it hits.';
        }} else {{
          const obj = LIMIT_MAP[state.limitFilter];
          hint.textContent = `${{obj.label}} (${{obj.id}}): ${{obj.desc}}`;
        }}
        renderLimitsBar();
        renderRail();
        renderDetail();
      }};
    }});
  }}

  function getFilteredThemes() {{
    if (state.limitFilter === 'all') return DATA.themes;
    return DATA.themes.filter(t => t.why_ladder?.fundamental_limit === state.limitFilter);
  }}

  function selectTheme(slug, tab) {{
    state.activeSlug = slug;
    if (tab) state.activeTab = tab;
    if (state.limitFilter !== 'all' && !getFilteredThemes().some(t => t.slug === slug)) {{
      state.limitFilter = 'all';
      renderLimitsBar();
    }}
    renderRail();
    renderDetail();
    document.getElementById('explorer').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
  }}

  function renderRail() {{
    const rail = document.getElementById('themeRail');
    const list = getFilteredThemes();
    document.getElementById('activeFilterTag').textContent =
      state.limitFilter === 'all'
        ? `Showing all ${{list.length}} themes`
        : `Filtered by ${{state.limitFilter}} (${{list.length}} of ${{DATA.themes.length}})`;

    if (!list.length) {{
      rail.innerHTML = `<div class="callout callout-rust">
        <div class="callout-label">No themes directly tagged with this primary limit</div>
        <p style="margin:0;font-size:14px;">Check the <strong>Evidence Ledger</strong> below — <code>${{esc(state.limitFilter)}}</code> appears in individual lecture/frontier findings.</p>
      </div>`;
      return;
    }}

    rail.innerHTML = list.map(t => {{
      const lim = t.why_ladder?.fundamental_limit || '';
      const limObj = LIMIT_MAP[lim] || {{ label: lim }};
      const pinned = state.queue.includes(t.slug);
      return `<div class="theme-card-btn ${{t.slug === state.activeSlug ? 'active' : ''}}" role="button" tabindex="0" data-slug="${{t.slug}}">
        <div class="theme-card-top">
          <span class="theme-num">Theme ${{esc(t.num)}}</span>
          <button type="button" class="pin-btn ${{pinned ? 'pinned' : ''}}" data-pin="${{t.slug}}">${{pinned ? 'Pinned ★' : 'Pin'}}</button>
        </div>
        <div class="theme-card-title">${{esc(t.title)}}</div>
        <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:2px;">
          <span class="badge badge-rust">${{esc(limObj.label)}}</span>
          ${{t.lab ? `<span class="badge badge-green">Lab ${{esc(t.num)}} Verified</span>` : ''}}
        </div>
      </div>`;
    }}).join('');

    rail.querySelectorAll('.theme-card-btn').forEach(card => {{
      const open = () => {{ state.activeSlug = card.dataset.slug; renderRail(); renderDetail(); }};
      card.onclick = open;
      card.onkeydown = (e) => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); open(); }} }};
    }});
    rail.querySelectorAll('[data-pin]').forEach(btn => {{
      btn.onclick = (e) => togglePin(btn.dataset.pin, e);
    }});
  }}

  function renderDetail() {{
    const sheet = document.getElementById('detailSheet');
    const t = DATA.themes.find(x => x.slug === state.activeSlug) || DATA.themes[0];
    if (!t) return;
    const wl = t.why_ladder || {{}};
    const lim = wl.fundamental_limit || '';
    const limObj = LIMIT_MAP[lim] || {{ label: lim }};
    const ev = t.evidence || {{}};
    const pinned = state.queue.includes(t.slug);

    const tabs = [
      ['layer1', 'Layer 1 · Everyday Words'],
      ['layer2', 'Layer 2 · Analogy & Transfer'],
      ['layer3', 'Layer 3 · Formal & Evidence'],
      ['ladder', '5-Rung Why-Ladder'],
    ];

    let panelHtml = '';
    if (state.activeTab === 'layer1') {{
      panelHtml = `
        <div class="word-pills" aria-label="Declared everyday words">
          ${{(t.everyday_words || []).map(w => `<span class="word-pill">${{esc(w)}}</span>`).join('')}}
        </div>
        <p class="prose-lead">${{esc(t.layer_1_plain_answer)}}</p>
        <div class="callout callout-green">
          <div class="callout-label">Answer-Changing Condition / Boundary</div>
          <p style="margin:0;">${{esc(t.answer_changing_condition)}}</p>
        </div>
        <div class="concept-grid">
          ${{(t.concepts || []).map(c => `<div class="concept-item"><strong>${{esc(c.word)}}</strong><span>${{esc(c.meaning)}}</span></div>`).join('')}}
        </div>
      `;
    }} else if (state.activeTab === 'layer2') {{
      const fs = t.familiar_situation || {{}};
      const tr = t.transfer || {{}};
      const rb = t.rubric || {{}};
      panelHtml = `
        <div class="callout">
          <div class="callout-label">Familiar Everyday Situation</div>
          <p style="margin:0;font-family:var(--font-serif);font-size:17px;">${{esc(fs.example)}}</p>
        </div>
        <div class="callout callout-rust">
          <div class="callout-label">What the Analogy Does NOT Preserve</div>
          <p style="margin:0;font-family:var(--font-serif);font-size:16px;">${{esc(fs.what_analogy_does_not_preserve)}}</p>
        </div>
        <div class="callout" style="border-left-color:var(--green);">
          <div class="callout-label">Unfamiliar Transfer Puzzle</div>
          <p style="margin:0 0 8px;font-family:var(--font-serif);font-size:16px;">${{esc(tr.scenario)}}</p>
          <p style="margin:0;font-weight:700;">Question: ${{esc(tr.question)}}</p>
          <details style="margin-top:12px;">
            <summary style="cursor:pointer;font-family:var(--font-cond);font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:var(--rust-dark);">Reveal Rubric Anchors (Strong / Partial / Misconception)</summary>
            <div style="margin-top:10px;display:grid;gap:8px;">
              <div class="callout callout-green" style="margin:0;"><div class="callout-label">Strong</div><p style="margin:0;font-size:14px;">${{esc(rb.strong)}}</p></div>
              <div class="callout" style="margin:0;"><div class="callout-label">Partial</div><p style="margin:0;font-size:14px;">${{esc(rb.partial)}}</p></div>
              <div class="callout callout-rust" style="margin:0;"><div class="callout-label">Misconception</div><p style="margin:0;font-size:14px;">${{esc(rb.misconception)}}</p></div>
            </div>
          </details>
        </div>
      `;
    }} else if (state.activeTab === 'layer3') {{
      const lab = t.lab;
      const metricsHtml = lab ? Object.entries(lab.metrics || {{}}).map(([k, v]) => `
        <div class="metric-chip">
          <div class="metric-val">${{esc(v)}}</div>
          <div class="metric-key">${{esc(k)}}</div>
        </div>`).join('') : '';
      panelHtml = `
        <h3 style="font-family:var(--font-cond);text-transform:uppercase;letter-spacing:0.08em;font-size:14px;margin:0 0 10px;">Anchored Technical Terms</h3>
        <div class="term-list">
          ${{(t.precise_terms || []).map(pt => `<div class="term-card"><div class="term-name">${{esc(pt.term)}}</div><div class="term-anchor">Plain anchor: ${{esc(pt.plain_anchor)}}</div></div>`).join('')}}
        </div>
        <div class="callout">
          <div class="callout-label">Evidence Pin &amp; Provenance</div>
          <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px;">
            <span class="badge badge-mono">source: ${{esc(ev.source)}}</span>
            <span class="badge badge-mono">scope: ${{esc(ev.inspection_scope)}}</span>
            <span class="badge badge-mono">sha256: ${{esc((ev.source_sha256 || '').slice(0, 16))}}…</span>
          </div>
          <ul style="margin:6px 0 10px 18px;padding:0;font-size:14px;">
            ${{(ev.source_spans || []).map(s => `<li>${{esc(s)}}</li>`).join('')}}
          </ul>
          <p style="margin:0 0 6px;font-size:14px;"><strong>Evidence Boundaries:</strong> ${{esc(ev.evidence_boundaries)}}</p>
          <p style="margin:0;font-size:14px;color:var(--muted);"><strong>What Proof Does Not Establish:</strong> ${{esc(ev.what_proof_does_not_establish)}}</p>
        </div>
        ${{lab ? `<div class="lab-panel">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;align-items:center;">
            <span class="badge badge-green">Zero-GPU Verification Lab · ${{esc(lab.lab_id)}}</span>
            <span class="badge badge-rust">${{esc(lab.fundamental_limit)}}</span>
          </div>
          <h4 style="font-family:var(--font-serif);margin:8px 0 6px;">${{esc(lab.topic)}}</h4>
          <p style="margin:0 0 10px;font-size:14px;">${{esc(lab.takeaway)}}</p>
          <div class="metrics-grid">${{metricsHtml}}</div>
        </div>` : ''}}
      `;
    }} else {{
      panelHtml = `
        <div class="ladder">
          <div class="rung">
            <div class="rung-num">1</div>
            <div class="rung-body">
              <div class="rung-head"><span class="rung-label">What Changed</span></div>
              <p class="rung-text">${{esc(wl.what_changed)}}</p>
            </div>
          </div>
          <div class="rung">
            <div class="rung-num">2</div>
            <div class="rung-body">
              <div class="rung-head"><span class="rung-label">Why It Helps (Causal Mechanism)</span></div>
              <p class="rung-text">${{esc(wl.why_it_helps)}}</p>
            </div>
          </div>
          <div class="rung">
            <div class="rung-num">3</div>
            <div class="rung-body">
              <div class="rung-head">
                <span class="rung-label">Why That Matters (Fundamental Limit)</span>
                <span class="badge badge-rust">${{esc(limObj.label)}} · ${{esc(lim)}}</span>
              </div>
              <p class="rung-text">${{esc(wl.why_that_matters)}}</p>
            </div>
          </div>
          <div class="rung">
            <div class="rung-num">4</div>
            <div class="rung-body">
              <div class="rung-head"><span class="rung-label">Simple Everyday Picture</span></div>
              <p class="rung-text">${{esc(wl.simple_picture)}}</p>
            </div>
          </div>
          <div class="rung rung-5">
            <div class="rung-num">5</div>
            <div class="rung-body" style="border-color:var(--rust);background:var(--rust-soft);">
              <div class="rung-head"><span class="rung-label">Disproof Test (Falsifier)</span></div>
              <p class="rung-text">${{esc(wl.disproof_test)}}</p>
            </div>
          </div>
        </div>
      `;
    }}

    sheet.innerHTML = `
      <div class="detail-meta">
        <span class="badge">Theme ${{esc(t.num)}} / ${{DATA.themes.length}}</span>
        <span class="badge badge-rust">${{esc(limObj.label)}}</span>
        <span class="badge badge-mono">${{esc(t.revision_data?.review_status || 'draft_awaiting_meaning_review')}} · claims_allowed: false</span>
        <button type="button" class="pin-btn ${{pinned ? 'pinned' : ''}}" style="margin-left:auto;" onclick="togglePin('${{t.slug}}')">${{pinned ? 'Pinned in Queue ★' : '+ Pin to Queue'}}</button>
      </div>
      <h2 class="detail-title">${{esc(t.title)}}</h2>
      <p class="detail-purpose">${{esc(t.question_and_purpose)}}</p>
      <div class="tabs-bar" role="tablist" aria-label="Theme detail views">
        ${{tabs.map(([id, label]) => `<button type="button" class="tab-btn" role="tab" aria-selected="${{state.activeTab === id}}" data-tab="${{id}}">${{label}}</button>`).join('')}}
      </div>
      <div class="tab-panel" role="tabpanel">${{panelHtml}}</div>
    `;

    const tabBtns = Array.from(sheet.querySelectorAll('[role="tab"]'));
    tabBtns.forEach((btn, i) => {{
      btn.onclick = () => {{ state.activeTab = btn.dataset.tab; renderDetail(); }};
      btn.onkeydown = (e) => {{
        if (e.key === 'ArrowRight') {{ e.preventDefault(); const n = tabBtns[(i + 1) % tabBtns.length]; state.activeTab = n.dataset.tab; renderDetail(); sheet.querySelector(`[data-tab="${{n.dataset.tab}}"]`).focus(); }}
        if (e.key === 'ArrowLeft') {{ e.preventDefault(); const p = tabBtns[(i - 1 + tabBtns.length) % tabBtns.length]; state.activeTab = p.dataset.tab; renderDetail(); sheet.querySelector(`[data-tab="${{p.dataset.tab}}"]`).focus(); }}
      }};
    }});
  }}

  function renderLedger() {{
    const q = (document.getElementById('ledgerSearch').value || '').toLowerCase().trim();
    const lim = document.getElementById('ledgerLimitFilter').value;
    const inst = document.getElementById('ledgerInstFilter').value;
    const rows = DATA.ledger.filter(p => {{
      if (lim !== 'all' && p.fundamental_limit !== lim) return false;
      if (inst !== 'all' && p.institution_type !== inst) return false;
      if (q) {{
        const hay = `${{p.title}} ${{p.theme}} ${{p.subtheme}} ${{p.what_changed}} ${{p.measured_delta}} ${{p.where_it_breaks}}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }}
      return true;
    }});
    document.getElementById('ledgerBody').innerHTML = rows.map(p => {{
      const lObj = LIMIT_MAP[p.fundamental_limit] || {{ label: p.fundamental_limit }};
      return `<tr>
        <td>
          <strong>${{esc(p.title)}}</strong>
          <div style="font-size:12px;color:var(--muted);margin-top:2px;">${{esc(p.theme)}} · ${{esc(p.subtheme)}}</div>
          <span class="sha-chip" title="${{esc(p.source_path)}} · SHA-256: ${{esc(p.source_sha256)}}">sha256:${{esc((p.source_sha256 || '').slice(0, 12))}}</span>
        </td>
        <td>
          <div style="display:flex;flex-direction:column;gap:5px;align-items:flex-start;">
            <span class="badge badge-rust">${{esc(lObj.label)}}</span>
            <span class="badge">${{esc(p.institution_type)}}</span>
          </div>
        </td>
        <td>${{esc(p.what_changed)}}</td>
        <td>${{esc(p.measured_delta)}}</td>
        <td>${{esc(p.where_it_breaks)}}</td>
      </tr>`;
    }}).join('') || `<tr><td colspan="5" style="text-align:center;color:var(--muted);padding:20px;">No ledger entries match this filter.</td></tr>`;
  }}

  function renderNotebookLM() {{
    const grid = document.getElementById('nlmGrid');
    const kindLabels = {{
      clean_writeup: 'Clean Writeup (.md)',
      notebooklm_source: 'NotebookLM Source (.md)',
      podcast_prompt: 'Podcast Prompt (.txt)',
    }};
    grid.innerHTML = DATA.themes.map(t => `
      <div class="nlm-card">
        <div class="theme-num">Theme ${{esc(t.num)}} · ${{(t.notebooklm || []).length}} files</div>
        <h4>${{esc(t.short_label)}}</h4>
        <ul class="nlm-file-list">
          ${{(t.notebooklm || []).map(f => `<li>
            <span title="${{esc(f.rel_path)}}">${{esc(kindLabels[f.kind] || f.filename)}}</span>
            <span class="badge-mono" style="padding:1px 5px;border-radius:3px;">${{(f.bytes / 1024).toFixed(1)}} KB</span>
          </li>`).join('')}}
        </ul>
      </div>
    `).join('');
  }}

  /* ─── ⌘K Search Index ─── */
  const SEARCH_ITEMS = [
    ...DATA.themes.map(t => ({{
      type: 'Theme ' + t.num,
      title: t.title,
      snip: t.layer_1_plain_answer.slice(0, 110) + '…',
      hay: `${{t.title}} ${{t.short_label}} ${{t.layer_1_plain_answer}} ${{(t.everyday_words||[]).join(' ')}} ${{t.why_ladder?.fundamental_limit}}`.toLowerCase(),
      action: () => selectTheme(t.slug, 'layer1'),
    }})),
    ...DATA.ledger.map(p => ({{
      type: 'Ledger · ' + p.institution_type,
      title: p.title,
      snip: p.what_changed.slice(0, 110) + '…',
      hay: `${{p.title}} ${{p.theme}} ${{p.what_changed}} ${{p.measured_delta}} ${{p.where_it_breaks}} ${{p.fundamental_limit}}`.toLowerCase(),
      action: () => {{
        document.getElementById('ledgerSearch').value = p.title.slice(0, 24);
        renderLedger();
        document.getElementById('ledger').scrollIntoView({{ behavior: 'smooth' }});
      }},
    }})),
    ...DATA.labs.map((l, idx) => ({{
      type: 'Zero-GPU Lab',
      title: l.topic,
      snip: l.takeaway.slice(0, 110) + '…',
      hay: `${{l.lab_id}} ${{l.topic}} ${{l.takeaway}} ${{l.fundamental_limit}}`.toLowerCase(),
      action: () => selectTheme(DATA.themes[idx]?.slug || DATA.themes[0].slug, 'layer3'),
    }})),
  ];

  let currentHits = [];
  function openSearch() {{
    document.getElementById('searchModal').classList.add('open');
    const inp = document.getElementById('searchInput');
    inp.value = '';
    renderSearchHits('');
    setTimeout(() => inp.focus(), 10);
  }}
  function closeSearch() {{
    document.getElementById('searchModal').classList.remove('open');
  }}
  function renderSearchHits(q) {{
    const norm = q.toLowerCase().trim();
    currentHits = norm ? SEARCH_ITEMS.filter(it => it.hay.includes(norm)).slice(0, 14) : SEARCH_ITEMS.slice(0, 10);
    state.searchIdx = 0;
    const box = document.getElementById('searchResults');
    if (!currentHits.length) {{
      box.innerHTML = `<div style="padding:18px;text-align:center;color:var(--muted);">No matches for "${{esc(q)}}".</div>`;
      return;
    }}
    box.innerHTML = currentHits.map((h, i) => `
      <button type="button" class="search-hit ${{i === state.searchIdx ? 'selected' : ''}}" data-hit="${{i}}">
        <span class="search-hit-meta">${{esc(h.type)}}</span>
        <span class="search-hit-title">${{esc(h.title)}}</span>
        <span class="search-hit-snip">${{esc(h.snip)}}</span>
      </button>`).join('');
    box.querySelectorAll('.search-hit').forEach(btn => {{
      btn.onclick = () => {{ const hit = currentHits[Number(btn.dataset.hit)]; closeSearch(); hit.action(); }};
    }});
  }}

  {SIM2REAL_JS}

  // Init
  const limSel = document.getElementById('ledgerLimitFilter');
  DATA.limits.forEach(l => {{
    const opt = document.createElement('option');
    opt.value = l.id;
    opt.textContent = l.label + ' (' + l.id + ')';
    limSel.appendChild(opt);
  }});

  document.getElementById('ledgerSearch').addEventListener('input', renderLedger);
  document.getElementById('ledgerLimitFilter').addEventListener('change', renderLedger);
  document.getElementById('ledgerInstFilter').addEventListener('change', renderLedger);
  document.getElementById('openSearchBtn').onclick = openSearch;
  document.getElementById('closeSearchBtn').onclick = closeSearch;
  document.getElementById('printBtn').onclick = () => window.print();
  document.getElementById('toggleQueueBtn').onclick = () => {{ state.queueOpen = !state.queueOpen; renderQueueDrawer(); }};
  document.getElementById('searchModal').onclick = (e) => {{ if (e.target.id === 'searchModal') closeSearch(); }};
  document.getElementById('searchInput').addEventListener('input', (e) => renderSearchHits(e.target.value));

  document.addEventListener('keydown', (e) => {{
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {{
      e.preventDefault();
      openSearch();
    }} else if (e.key === 'Escape') {{
      closeSearch();
    }} else if (document.getElementById('searchModal').classList.contains('open')) {{
      if (e.key === 'ArrowDown' && currentHits.length) {{
        e.preventDefault();
        state.searchIdx = (state.searchIdx + 1) % currentHits.length;
        document.querySelectorAll('.search-hit').forEach((el, i) => el.classList.toggle('selected', i === state.searchIdx));
      }} else if (e.key === 'ArrowUp' && currentHits.length) {{
        e.preventDefault();
        state.searchIdx = (state.searchIdx - 1 + currentHits.length) % currentHits.length;
        document.querySelectorAll('.search-hit').forEach((el, i) => el.classList.toggle('selected', i === state.searchIdx));
      }} else if (e.key === 'Enter' && currentHits[state.searchIdx]) {{
        e.preventDefault();
        const hit = currentHits[state.searchIdx];
        closeSearch();
        hit.action();
      }}
    }}
  }});

  saveQueue();
  renderLimitsBar();
  renderRail();
  renderDetail();
  renderLedger();
  renderNotebookLM();
  initSim2RealToy(document.getElementById('sim2realToy'));
  </script>
</body>
</html>
"""


def build_learn_html(data: Dict[str, Any]) -> str:
    payload_json = safe_json_for_script(data)
    gov = data["governance"]
    n_themes = len(data["themes"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Active Learning Practice Deck — Signal Desk Studio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Mono:wght@400;600&family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&display=swap" rel="stylesheet" />
  <style>{SHARED_CSS}</style>
</head>
<body>
  <header class="masthead">
    <div class="masthead-top">
      <div class="wrap masthead-top-inner">
        <span>Signal Desk Studio · Active Learning Workbench · {data['repo']}</span>
        <span class="gov-seal">
          <span class="gov-dot" aria-hidden="true"></span>
          {gov['seal_text']}
        </span>
      </div>
    </div>
    <div class="wrap masthead-main">
      <a class="brand" href="earlier-index.html">
        <span class="brand-kicker">NVIDIA Research · RL for Real</span>
        <span class="brand-title">Transfer-Puzzle Practice Deck</span>
      </a>
      <nav class="nav-actions" aria-label="Workbench navigation">
        <a class="btn" href="earlier-index.html">← Back to Reader</a>
        <button type="button" class="btn" id="resetProgressBtn">Reset Grades</button>
      </nav>
    </div>
  </header>

  <main>
    <section class="section">
      <div class="wrap">
        <div class="step-strip" id="stepStrip" aria-label="Practice cards"></div>

        <div class="deck-grid">
          <article class="deck-card" id="deckCard" aria-live="polite"></article>

          <aside class="toy-panel" aria-label="Mastery Progress">
            <p class="eyebrow">Local Mastery Tracker</p>
            <h2 style="font-family:var(--font-serif);font-size:22px;margin:0 0 12px;">SVG Mastery Ring</h2>
            <div style="display:flex;flex-direction:column;align-items:center;gap:12px;">
              <svg viewBox="0 0 160 160" width="160" height="160" role="img" aria-label="Mastery percentage ring">
                <circle cx="80" cy="80" r="64" fill="none" stroke="#ece4d5" stroke-width="14" />
                <circle id="masteryArc" cx="80" cy="80" r="64" fill="none" stroke="#456657" stroke-width="14"
                  stroke-linecap="round" stroke-dasharray="402.12" stroke-dashoffset="402.12"
                  transform="rotate(-90 80 80)" style="transition:stroke-dashoffset 280ms ease;" />
                <text id="masteryPct" x="80" y="77" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-size="34" font-weight="700" fill="#1d1815">0%</text>
                <text id="masterySub" x="80" y="99" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#635c53">0 / {n_themes} Strong</text>
              </svg>
              <div class="metrics-grid" style="width:100%;" id="masteryCounts"></div>
              <p style="font-size:13px;color:var(--muted);margin:0;text-align:center;">
                Grades and draft answers persist in <code>localStorage</code>. Score <strong>Strong</strong> on all {n_themes} unfamiliar transfer puzzles to close the ring.
              </p>
            </div>
          </aside>
        </div>
      </div>
    </section>

    <section class="section toy-section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow">Live Workbench Companion · Lecture 14 &amp; Lab 08</p>
            <h2>Sim-to-Real &amp; Falsifier Live Toy</h2>
          </div>
          <span class="badge badge-rust">Interactive Disproof Threshold = 0.30 rad</span>
        </div>

        <div class="toy-grid" id="learnToy">
          <div class="toy-panel">
            <div class="slider-group">
              <div class="slider-row">
                <label class="slider-label" for="l-friction">Domain Friction Mismatch</label>
                <span class="slider-val" data-val="friction">0.25</span>
              </div>
              <input id="l-friction" data-slider="friction" type="range" min="0.10" max="0.90" step="0.05" value="0.25" />
            </div>
            <div class="slider-group">
              <div class="slider-row">
                <label class="slider-label" for="l-delay">Control Delay (ms)</label>
                <span class="slider-val" data-val="delay">20 ms</span>
              </div>
              <input id="l-delay" data-slider="delay" type="range" min="0" max="60" step="2" value="20" />
            </div>
            <div class="slider-group">
              <div class="slider-row">
                <label class="slider-label" for="l-envs">Parallel Envs (DR Coverage)</label>
                <span class="slider-val" data-val="envs">1,024 envs</span>
              </div>
              <input id="l-envs" data-slider="envs" type="range" min="4" max="12" step="1" value="10" />
            </div>
          </div>
          <div class="toy-panel">
            <div class="gauge-wrap">
              <svg viewBox="0 0 220 122" width="220" height="122" role="img" aria-label="Sim-to-Real Falsifier Gauge">
                <path d="M 22 105 A 88 88 0 0 1 82 22" fill="none" stroke="#456657" stroke-width="14" stroke-linecap="round" />
                <path d="M 86 21 A 88 88 0 0 1 138 22" fill="none" stroke="#e3b98f" stroke-width="14" />
                <path d="M 142 23 A 88 88 0 0 1 198 105" fill="none" stroke="#c8522a" stroke-width="14" stroke-linecap="round" />
                <g data-gauge-needle transform="rotate(-30 110 105)">
                  <line x1="110" y1="105" x2="110" y2="28" stroke="#1d1815" stroke-width="3.5" stroke-linecap="round" />
                  <circle cx="110" cy="105" r="7" fill="#1d1815" />
                </g>
                <text x="110" y="120" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#635c53" data-gauge-score></text>
              </svg>
              <div class="trip-banner trip-safe" data-trip-banner></div>
              <div class="metrics-grid" style="width:100%;" data-toy-metrics></div>
              <svg data-trace-svg viewBox="0 0 420 130" width="100%" height="130" style="background:var(--paper);border:1px solid var(--rule);border-radius:4px;"></svg>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;">
      <span><strong>Signal Desk Studio</strong> · Active Learning Workbench · <code>{gov['review_status']}</code> · <code>claims_allowed: false</code></span>
      <a href="earlier-index.html">← Return to Course Reader</a>
    </div>
  </footer>

  <script id="learnData" type="application/json">{payload_json}</script>
  <script>
  const DATA = JSON.parse(document.getElementById('learnData').textContent);
  const LIMIT_MAP = Object.fromEntries(DATA.limits.map(l => [l.id, l]));
  const MASTERY_KEY = 'sd_rl_mastery_v1';
  const NOTES_KEY = 'sd_rl_notes_v1';

  const state = {{
    idx: 0,
    revealed: false,
    grades: JSON.parse(localStorage.getItem(MASTERY_KEY) || '{{}}'),
    notes: JSON.parse(localStorage.getItem(NOTES_KEY) || '{{}}'),
  }};

  function esc(str) {{
    return String(str ?? '')
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }}

  function saveState() {{
    localStorage.setItem(MASTERY_KEY, JSON.stringify(state.grades));
    localStorage.setItem(NOTES_KEY, JSON.stringify(state.notes));
  }}

  function renderMastery() {{
    const total = DATA.themes.length;
    let strong = 0, partial = 0, review = 0;
    DATA.themes.forEach(t => {{
      const g = state.grades[t.slug];
      if (g === 'strong') strong++;
      else if (g === 'partial') partial++;
      else if (g === 'review') review++;
    }});
    const score = Math.round(((strong + 0.5 * partial) / total) * 100);
    const circ = 2 * Math.PI * 64;
    document.getElementById('masteryArc').style.strokeDashoffset = (circ * (1 - score / 100)).toFixed(2);
    document.getElementById('masteryPct').textContent = score + '%';
    document.getElementById('masterySub').textContent = `${{strong}} / ${{total}} Strong`;
    document.getElementById('masteryCounts').innerHTML = `
      <div class="metric-chip"><div class="metric-val" style="color:var(--green);">${{strong}}</div><div class="metric-key">Strong</div></div>
      <div class="metric-chip"><div class="metric-val" style="color:#a86b2d;">${{partial}}</div><div class="metric-key">Partial</div></div>
      <div class="metric-chip"><div class="metric-val" style="color:var(--rust);">${{review}}</div><div class="metric-key">Needs Review</div></div>
      <div class="metric-chip"><div class="metric-val">${{total - strong - partial - review}}</div><div class="metric-key">Unattempted</div></div>
    `;
  }}

  function renderStepStrip() {{
    const strip = document.getElementById('stepStrip');
    strip.innerHTML = DATA.themes.map((t, i) => {{
      const g = state.grades[t.slug];
      const cls = [
        'step-dot',
        i === state.idx ? 'current' : '',
        g ? 'g-' + g : '',
      ].filter(Boolean).join(' ');
      return `<button type="button" class="${{cls}}" data-idx="${{i}}">Card ${{esc(t.num)}}</button>`;
    }}).join('');
    strip.querySelectorAll('.step-dot').forEach(b => {{
      b.onclick = () => {{ state.idx = Number(b.dataset.idx); state.revealed = false; renderAll(); }};
    }});
  }}

  function renderCard() {{
    const t = DATA.themes[state.idx];
    const lim = t.why_ladder?.fundamental_limit || '';
    const limObj = LIMIT_MAP[lim] || {{ label: lim }};
    const grade = state.grades[t.slug] || '';
    const note = state.notes[t.slug] || '';
    const tr = t.transfer || {{}};
    const rb = t.rubric || {{}};

    document.getElementById('deckCard').innerHTML = `
      <div class="detail-meta">
        <span class="badge">Puzzle ${{state.idx + 1}} of ${{DATA.themes.length}}</span>
        <span class="badge badge-rust">${{esc(limObj.label)}}</span>
        <span class="badge badge-mono">${{esc(t.short_label)}}</span>
      </div>
      <h1 style="font-family:var(--font-serif);font-size:clamp(21px,2.4vw,27px);margin:0 0 12px;line-height:1.2;">${{esc(t.title)}}</h1>
      <div class="callout">
        <div class="callout-label">Transfer Scenario</div>
        <p style="margin:0 0 8px;font-family:var(--font-serif);font-size:17px;line-height:1.55;">${{esc(tr.scenario)}}</p>
        <p style="margin:0;font-weight:700;">Prompt: ${{esc(tr.question)}}</p>
      </div>

      <label for="answerBox" class="slider-label" style="display:block;margin:14px 0 6px;">Your Reasoning (saved locally)</label>
      <textarea id="answerBox" class="deck-textarea" placeholder="Write your prediction and identify which fundamental limit drives the outcome...">${{esc(note)}}</textarea>

      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;margin-top:14px;">
        <button type="button" class="btn btn-primary" id="revealBtn">${{state.revealed ? 'Hide Rubric Anchors' : 'Reveal Strong / Partial / Misconception Rubric'}}</button>
        <div style="display:flex;gap:8px;">
          <button type="button" class="btn" id="prevBtn">← Prev</button>
          <button type="button" class="btn" id="nextBtn">Next →</button>
        </div>
      </div>

      ${{state.revealed ? `
        <div style="margin-top:16px;display:grid;gap:10px;">
          <div class="callout callout-green" style="margin:0;">
            <div class="callout-label">Strong Answer Anchor</div>
            <p style="margin:0;">${{esc(rb.strong)}}</p>
          </div>
          <div class="callout" style="margin:0;">
            <div class="callout-label">Partial Answer Anchor</div>
            <p style="margin:0;">${{esc(rb.partial)}}</p>
          </div>
          <div class="callout callout-rust" style="margin:0;">
            <div class="callout-label">Common Misconception</div>
            <p style="margin:0;">${{esc(rb.misconception)}}</p>
          </div>
          <div class="callout" style="margin:0;border-left-color:var(--rule-strong);">
            <div class="callout-label">Disproof Test (Rung 5)</div>
            <p style="margin:0;font-size:14px;">${{esc(t.why_ladder?.disproof_test)}}</p>
          </div>
        </div>
        <div style="margin-top:16px;">
          <div class="slider-label">Self-Grade This Card</div>
          <div class="grade-row">
            <button type="button" class="grade-btn strong ${{grade === 'strong' ? 'active' : ''}}" data-grade="strong">Strong ✓</button>
            <button type="button" class="grade-btn partial ${{grade === 'partial' ? 'active' : ''}}" data-grade="partial">Partial ~</button>
            <button type="button" class="grade-btn review ${{grade === 'review' ? 'active' : ''}}" data-grade="review">Needs Review ↺</button>
          </div>
        </div>
      ` : ''}}
    `;

    document.getElementById('answerBox').addEventListener('input', (e) => {{
      state.notes[t.slug] = e.target.value;
      saveState();
    }});
    document.getElementById('revealBtn').onclick = () => {{ state.revealed = !state.revealed; renderCard(); }};
    document.getElementById('prevBtn').onclick = () => {{ state.idx = (state.idx - 1 + DATA.themes.length) % DATA.themes.length; state.revealed = false; renderAll(); }};
    document.getElementById('nextBtn').onclick = () => {{ state.idx = (state.idx + 1) % DATA.themes.length; state.revealed = false; renderAll(); }};
    document.querySelectorAll('[data-grade]').forEach(btn => {{
      btn.onclick = () => {{
        state.grades[t.slug] = btn.dataset.grade;
        saveState();
        renderAll();
      }};
    }});
  }}

  function renderAll() {{
    renderStepStrip();
    renderCard();
    renderMastery();
  }}

  {SIM2REAL_JS}

  document.getElementById('resetProgressBtn').onclick = () => {{
    state.grades = {{}};
    state.notes = {{}};
    saveState();
    renderAll();
  }};

  renderAll();
  initSim2RealToy(document.getElementById('learnToy'));
  </script>
</body>
</html>
"""


def main() -> int:
    data = load_repo_data(REPO_ROOT)
    site_dir = REPO_ROOT / "site"
    site_dir.mkdir(parents=True, exist_ok=True)

    index_path = site_dir / "index.html"
    learn_path = site_dir / "learn.html"

    index_html = build_index_html(data)
    learn_html = build_learn_html(data)

    index_path.write_text(index_html, encoding="utf-8")
    learn_path.write_text(learn_html, encoding="utf-8")

    print(
        f"[OK] Compiled Signal Desk Studio reader for {data['repo']}:\n"
        f"  - {index_path} ({len(index_html):,} bytes)\n"
        f"  - {learn_path} ({len(learn_html):,} bytes)\n"
        f"  - Themes: {len(data['themes'])}, Ledger: {len(data['ledger'])}, "
        f"Labs: {len(data['labs'])}, NotebookLM: {len(data['notebooklm_files'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
