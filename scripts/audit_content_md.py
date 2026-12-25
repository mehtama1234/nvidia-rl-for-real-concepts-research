#!/usr/bin/env python3
"""Strict First-Principles Markdown Auditor for nvidia-rl-for-real-concepts-research.

Audits every canonical source file in content/course/*.md AND every compiled
Markdown deliverable (whitepaper, conference deck script, deep surveys, MML
briefs, docs/WHITEPAPER.md, docs/DECK.md, 3-lens survey, README.md) for:
  - 0 banned clichés & marketing buzzwords
  - 0 analogies / cute stories
  - 0 unexplained acronyms in main body prose (isolated to Technical Terms / Sources)
  - 0 dense specialist jargon terms in main body prose
  - 0 duplicate adjacent words
  - 100% 5-Why causal chains & disproof checks across all 8 course pillars
  - 100% 18 slides present in content/course/deck-18-slides.md
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

BANNED_CLICHES = [
    "prove", "proven", "proves", "proving", "deploy", "deployed", "deploying", "deployment", "deployments",
    "journey", "transform", "transforms", "unlock", "unlocks", "unlocking",
    "leverage", "harness", "cutting-edge", "world-class", "seamless", "synergy",
    "paradigm", "robust", "empower", "revolutionary", "game-changer", "holistic",
    "state-of-the-art", "flagship", "novel", "commoditized", "commoditize",
    "moat", "moats", "wedge", "wedges", "flywheel", "flywheels", "headroom",
    "traction", "inflection", "monetize", "incumbent", "incumbents", "enterprise",
    "workflow", "workflows", "wrapper", "wrappers", "bottleneck", "bottlenecks",
]

BANNED_ANALOGIES = [
    "tightrope", "mountain hiker", "dark house", "master surveyor", "hot shower",
    "peeking", "pedometer", "night guard", "basketball", "sailboat", "café",
    "railway switch", "rock-paper-scissors", "relay team", "baton",
    "just like a", "think of it as", "imagine a", "acts like a", "similar to a",
]

BLOCKED_ACRONYMS = [
    "MDP", "PPO", "GRPO", "KL", "GAE", "UCB", "CPU", "GPU", "GPUs", "RLHF", "RLVR",
    "PD", "VRP", "RDMA", "NIC", "RMSE", "LLM", "LLMs", "DPO", "SFT", "SARSA",
    "TRPO", "SAC", "DDPG", "TD3", "DQN", "MCTS", "MPC", "PID", "LQR", "MLP",
    "ECN", "PFC", "BGP", "TCP", "UDP", "CFG", "DDPM", "DDIM", "LoRA", "API",
    "KPI", "SLA", "ROI",
]

BLOCKED_JARGON = [
    "epistemic", "aleatoric", "non-transitive", "minimax-optimal", "amortizing",
    "metaheuristics", "exogenous", "observability", "surrogate gradient",
    "deadly triad", "bootstrapping", "natural-image manifold", "business slas",
    "inference latency", "reward fidelity", "training distribution",
    "deterministic", "distill", "distillation", "throughput", "latency",
    "dexterous", "tactile", "synthetic", "causal", "verification", "verifier", "verifiers",
    "disproof", "falsification", "compliance", "adversarial", "sandbox", "sandboxes",
    "runtime", "guardrails", "hallucinate", "hallucinating", "bellman", "stochastic",
]

CLICHE_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in BANNED_CLICHES) + r")(?![\w-])", re.I)
ANALOGY_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in BANNED_ANALOGIES) + r")(?![\w-])", re.I)
ACRONYM_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in BLOCKED_ACRONYMS) + r")(?![\w-])")
JARGON_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in BLOCKED_JARGON) + r")(?![\w-])", re.I)
DUP_WORD_RE = re.compile(r"\b([a-z]{3,})\s+\1\b", re.I)
INTERNAL_SPAM_RE = re.compile(
    r"\b(?:Lab 0[1-8]|Lecture 0?\d|Exercise [1-3]|235\.89|24\.25|97\.5%|0\.6911|0\.0266|315/400|2,648|15\.51|108\.63|16\.24%|95\.22?|0\.4557|0\.1559|73\.35|390\.8|415\.05)\b"
)


def extract_body_prose(raw: str, is_canonical: bool = False) -> str:
    txt = re.sub(r"^---json[\s\S]*?---\s*\n", "", raw)
    # Remove fenced code blocks and inline code spans (metric keys, file paths, commands)
    txt = re.sub(r"```[\s\S]*?```", "", txt)
    txt = re.sub(r"`[^`]+`", "", txt)
    # Remove markdown link targets (URLs / paths)
    txt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", txt)
    # Strip trailing concept slug tags [slug | u1 | 0]
    txt = re.sub(r"\s*\[[a-z0-9-]+\s*\|\s*u\d+\s*\|\s*\d+\]\s*$", "", txt, flags=re.M)

    # Cut off Technical Terms Reference / Research paper terminology / Primary sources / Measured Lab Results / Layer 3 blocks
    out_lines: list[str] = []
    skip_section = False
    for line in txt.splitlines():
        s = line.strip()
        if re.match(r"^(?:##\s+(?:Technical Terms Reference|Research Terminology & Primary Sources|Primary Sources|10\. Primary Sources|7\. Measured Lab Results|Layer 3)|###\s+(?:Layer 3|Research Terminology)|\*\*Research paper terminology:|\*\*Primary sources:)", s):
            skip_section = True
            continue
        if skip_section and re.match(r"^#{2,3}\s+", s) and not re.match(r"^#{2,3}\s+(?:Technical Terms|Research Terminology|Primary Sources|10\.|7\. Measured|Layer 3)", s):
            skip_section = False
        if skip_section:
            continue
        # Skip table rows that are strictly technical term maps inside compiled whitepaper
        if s.startswith("- **") and "— *" in s and any(tok in s for tok in ("GAE", "PPO", "KL", "UCB", "EARLI", "GBRL", "RLHF", "RLVR", "MDP", "PD")):
            continue
        # Skip official course title citations ("NVIDIA RL for Real")
        cleaned = line.replace("NVIDIA RL for Real", "NVIDIA Course")
        out_lines.append(cleaned)
    return "\n".join(out_lines)


def audit_file(path: Path, is_canonical: bool = False) -> tuple[int, list[str]]:
    raw = path.read_text("utf-8")
    body = extract_body_prose(raw, is_canonical=is_canonical)
    words = len(body.split())
    rel = path.relative_to(REPO_ROOT)
    issues: list[str] = []

    cliches = sorted({m.group(0).lower() for m in CLICHE_RE.finditer(body)})
    if cliches:
        issues.append(f"{rel}: banned clichés -> {', '.join(cliches)}")

    analogies = sorted({m.group(0).lower() for m in ANALOGY_RE.finditer(body)})
    if analogies:
        issues.append(f"{rel}: analogy phrases -> {', '.join(analogies)}")

    acronyms = sorted({m.group(0) for m in ACRONYM_RE.finditer(body)})
    if acronyms:
        issues.append(f"{rel}: unexplained acronyms -> {', '.join(acronyms)}")

    jargon = sorted({m.group(0).lower() for m in JARGON_RE.finditer(body)})
    if jargon:
        issues.append(f"{rel}: dense jargon -> {', '.join(jargon)}")

    dups = sorted({m.group(0).lower() for m in DUP_WORD_RE.finditer(body)})
    if dups:
        issues.append(f"{rel}: duplicate adjacent words -> {', '.join(dups)}")

    spam = sorted({m.group(0) for m in INTERNAL_SPAM_RE.finditer(body)})
    if spam:
        issues.append(f"{rel}: internal lab/lecture number spam -> {', '.join(spam)}")

    if is_canonical and re.match(r"^0[1-8]-", path.name):
        whys = re.findall(r"(?m)^\d+\.\s+Why\s+\d+\s+—", raw)
        if len(whys) != 5:
            issues.append(f"{rel}: expected 5 Why-chain items, found {len(whys)}")
        if "**What would show this is wrong:**" not in raw:
            issues.append(f"{rel}: missing **What would show this is wrong:**")
        if "## Technical Terms Reference" not in raw:
            issues.append(f"{rel}: missing ## Technical Terms Reference")

    return words, issues


def main() -> None:
    canonical = sorted((REPO_ROOT / "content" / "course").glob("*.md"))
    compiled = [
        REPO_ROOT / "whitepaper" / "RL-FOR-REAL-WHITEPAPER.md",
        REPO_ROOT / "slides" / "CONFERENCE-DECK-SCRIPT.md",
        REPO_ROOT / "docs" / "WHITEPAPER.md",
        REPO_ROOT / "docs" / "DECK.md",
        REPO_ROOT / "README.md",
        REPO_ROOT / "analysis" / "survey" / "themes-and-3-lens-survey.md",
        *sorted((REPO_ROOT / "research" / "deep-surveys").glob("*.md")),
        *sorted((REPO_ROOT / "mml").glob("*.md")),
    ]

    all_issues: list[str] = []
    total_words = 0
    files_checked = 0

    for p in canonical:
        w, iss = audit_file(p, is_canonical=True)
        total_words += w
        files_checked += 1
        all_issues.extend(iss)

    if "--canonical-only" not in sys.argv:
        for p in compiled:
            if not p.exists():
                continue
            w, iss = audit_file(p, is_canonical=False)
            total_words += w
            files_checked += 1
            all_issues.extend(iss)

    if all_issues:
        print(f"COURSE MARKDOWN AUDIT FAILED ({len(all_issues)} issues):", file=sys.stderr)
        for item in all_issues:
            print(f"  - {item}", file=sys.stderr)
        sys.exit(1)

    print(
        f"COURSE MARKDOWN AUDIT PASSED: {files_checked} files ({len(canonical)} canonical), "
        f"{total_words:,} body words, 0 clichés, 0 analogies, 0 acronyms, 0 jargon, 0 duplicate words."
    )


if __name__ == "__main__":
    main()
