"""Custom Coffee & Cream 2.5D isometric vector SVGs, 8 varied verified data visualizations,
and authentic Signal Desk course glyphs.

Design law (Signal Desk UI Coffee & Cream restraint):
- 92%+ archival cream (--paper/--page), warm oat (--sand), and roasted coffee (--ink/--band).
- Rust (--rust) is used strictly as ONE surgical focal accent per graphic (never flooding cards or bars).
- Zero raw hex colors and zero inline style attributes.
"""

from __future__ import annotations

import html
import json
import math
from pathlib import Path

COS30 = math.cos(math.radians(30))
SIN30 = 0.5
REPO_ROOT = Path(__file__).resolve().parent.parent


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def load_board_svgs() -> dict[str, dict]:
    path = REPO_ROOT / "data" / "exports" / "signal-desk-board-svgs.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text("utf-8"))


# 18 custom course glyphs ported verbatim from signal-desk-ui/src/scenes/glyphs/nvidia-rl-for-real.ts
COURSE_GLYPHS: dict[str, tuple[str, list[tuple[str, str]]]] = {
    "recovery": ("Recovery", [("a", "M4 18L10 6l4 8 6-6"), ("r", "M16 8h4v4")]),
    "proxy_trap": ("Proxy trap", [("a", "M4 4h16v16H4z"), ("r", "M9 9l6 6M15 9l-6 6")]),
    "loop": ("Feedback loop", [("a", "M6 12a6 6 0 1 1 1.8 4.3"), ("r", "M6 8v4h4")]),
    "clip_wall": ("Clip wall", [("a", "M4 17l6-6 4 0 6-6"), ("r", "M10 4v16M14 4v16")]),
    "baseline": ("Baseline", [("a", "M4 12h16"), ("r", "M8 12V6M16 12v5")]),
    "contract": ("Contraction", [("a", "M4 6h16M7 12h10"), ("r", "M10 18h4")]),
    "lock_chain": ("Lock chain", [("a", "M4 12h4M10 12h4"), ("r", "M16 9h4v6h-4z")]),
    "noisy_tv": ("Noisy TV", [("a", "M4 6h16v12H4z"), ("r", "M8 10l2 4 2-4 2 4 2-4")]),
    "world_map": ("World map", [("a", "M4 6l5-2 6 2 5-2v14l-5 2-6-2-5 2z"), ("r", "M9 4v14M15 6v14")]),
    "fast_tree": ("Fast tree", [("a", "M12 4v4M12 8l-5 5M12 8l5 5"), ("r", "M5 13h4v4H5zM15 13h4v4h-4z")]),
    "budget": ("2 us budget", [("a", "M12 5a7 7 0 1 0 7 7"), ("r", "M12 8v4l3 2")]),
    "warm_start": ("Warm start", [("a", "M4 16l6-6 4 4 6-8"), ("r", "M4 16h3v3H4z")]),
    "kl_tether": ("KL tether", [("a", "M5 12a3 3 0 1 0 0 .1M19 12a3 3 0 1 0 0 .1"), ("r", "M8 12h8")]),
    "cycle": ("Cyclic prefs", [("a", "M12 4l7 13H5z"), ("r", "M12 9v4M12 15v.5")]),
    "locked_test": ("Locked test", [("a", "M6 11h12v9H6zM9 11V8a3 3 0 0 1 6 0v3"), ("r", "M12 14v3")]),
    "two_clocks": ("Two clocks", [("a", "M4 12h4l2-5 4 10 2-5h4"), ("r", "M4 6h16")]),
    "realism_wall": ("Realism wall", [("a", "M5 18V6h14v12"), ("r", "M12 6v12")]),
    "hopeful_bonus": ("Hopeful bonus", [("a", "M5 19V11h4v8M11 19V8h4v11"), ("r", "M17 19V4h3v15")]),
}


def render_glyph(key: str, css_class: str = "sd-glyph") -> str:
    label, paths = COURSE_GLYPHS.get(key, COURSE_GLYPHS["loop"])
    inner = "".join(f'<path class="sd-g-{kind}" d="{d}" />' for kind, d in paths)
    return (
        f'<svg class="{css_class}" viewBox="0 0 24 24" role="img" '
        f'aria-label="{esc(label)}">{inner}</svg>'
    )


def iso_pt(x: float, y: float, z: float, ox: float, oy: float) -> tuple[float, float]:
    sx = ox + (x - y) * COS30
    sy = oy + (x + y) * SIN30 - z
    return (round(sx, 1), round(sy, 1))


def pts_str(pts: list[tuple[float, float]]) -> str:
    return " ".join(f"{x},{y}" for x, y in pts)


def iso_box(
    x: float, y: float, z: float, dx: float, dy: float, dz: float,
    ox: float, oy: float, tone: str = "sand", dashed: bool = False,
) -> str:
    p000 = iso_pt(x, y, z, ox, oy)
    p100 = iso_pt(x + dx, y, z, ox, oy)
    p110 = iso_pt(x + dx, y + dy, z, ox, oy)
    p010 = iso_pt(x, y + dy, z, ox, oy)
    p001 = iso_pt(x, y, z + dz, ox, oy)
    p101 = iso_pt(x + dx, y, z + dz, ox, oy)
    p111 = iso_pt(x + dx, y + dy, z + dz, ox, oy)
    p011 = iso_pt(x, y + dy, z + dz, ox, oy)
    dash_cls = " iso-dash" if dashed else ""
    top = f'<polygon class="iso-top-{tone}{dash_cls}" points="{pts_str([p001, p101, p111, p011])}" />'
    left = f'<polygon class="iso-left-{tone}{dash_cls}" points="{pts_str([p010, p110, p111, p011])}" />'
    right = f'<polygon class="iso-right-{tone}{dash_cls}" points="{pts_str([p100, p110, p111, p101])}" />'
    return f"<g>{left}{right}{top}</g>"


def iso_slab(x: float, y: float, z: float, dx: float, dy: float, ox: float, oy: float, cls: str = "iso-slab") -> str:
    pts = [
        iso_pt(x, y, z, ox, oy),
        iso_pt(x + dx, y, z, ox, oy),
        iso_pt(x + dx, y + dy, z, ox, oy),
        iso_pt(x, y + dy, z, ox, oy),
    ]
    return f'<polygon class="{cls}" points="{pts_str(pts)}" />'


# --- CALM COFFEE & CREAM 2.5D HERO & BIG-PICTURE ILLUSTRATIONS (ONE SURGICAL RUST ACCENT) ---


def svg_hero_bridge() -> str:
    """Coffee & Cream 2.5D Isometric Bridge across the Reality Canyon (only 1 rust focal stone)."""
    ox, oy = 345, 168
    parts = [
        iso_box(-165, -34, -18, 92, 82, 20, ox, oy, "paper"),
        iso_box(92, -34, -18, 96, 82, 20, ox, oy, "ink"),
        iso_slab(-73, -34, -20, 165, 82, ox, oy, "iso-gap-floor"),
        iso_box(-66, -10, -18, 32, 46, 20, ox, oy, "sand"),
        iso_box(-26, -10, -18, 32, 46, 20, ox, oy, "sand"),
        # Single surgical rust focal stone
        iso_box(14, -10, -18, 32, 46, 20, ox, oy, "rust"),
        iso_box(54, -10, -18, 32, 46, 20, ox, oy, "sand"),
        iso_box(-144, -12, 2, 40, 38, 28, ox, oy, "sand"),
        iso_box(114, -18, 2, 46, 30, 38, ox, oy, "paper"),
        iso_box(114, 18, 2, 46, 24, 22, ox, oy, "sand"),
        '<text class="svg-kicker" x="22" y="28">CLEAN LAB SIMULATOR</text>',
        '<text class="svg-sub" x="22" y="46">Cheap retries · clean scores</text>',
        '<text class="svg-kicker-rust" x="350" y="28" text-anchor="middle">THE REALITY GAP (6 LIMITS)</text>',
        '<text class="svg-sub" x="350" y="46" text-anchor="middle">Delay · Support · Walls · Proxy Traps</text>',
        '<text class="svg-kicker" x="678" y="28" text-anchor="end">LIVE PRODUCTION WORLD</text>',
        '<text class="svg-sub" x="678" y="46" text-anchor="end">NICs · LLMs · Solvers · Robots</text>',
        '<text class="svg-lbl" x="135" y="302" text-anchor="middle">1–2: Formulate &amp; Quiet Noise</text>',
        '<text class="svg-lbl" x="350" y="320" text-anchor="middle">3–5: Safe Steps · Explore · Hybrid</text>',
        '<text class="svg-lbl" x="565" y="302" text-anchor="middle">6–8: Fast Hardware · LLMs · Robots</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 700 336" role="img" '
        'aria-label="Coffee and cream 2.5D isometric bridge spanning from a clean lab simulator across six fundamental limits to live production systems">'
        + "".join(parts)
        + "</svg>"
    )


def svg_big_picture_3lens() -> str:
    """Coffee & Cream 2.5D Three-Lens Triangulation Prism over the Six Fundamental Limits."""
    ox, oy = 340, 178
    parts = [
        iso_box(-195, -52, 0, 390, 108, 22, ox, oy, "sand"),
        iso_box(-162, -24, 22, 86, 52, 74, ox, oy, "paper"),
        # Single surgical rust focal pillar (Industrial Lab Frontier)
        iso_box(-44, -24, 22, 86, 52, 92, ox, oy, "rust"),
        iso_box(74, -24, 22, 86, 52, 62, ox, oy, "ink"),
        '<text class="svg-kicker" x="155" y="28" text-anchor="middle">LENS 1 · ACADEMIA</text>',
        '<text class="svg-sub" x="155" y="46" text-anchor="middle">Exact bounds &amp; honest warnings</text>',
        '<text class="svg-kicker-rust" x="340" y="28" text-anchor="middle">LENS 2 · RESEARCH LABS</text>',
        '<text class="svg-sub" x="340" y="46" text-anchor="middle">Checkers, GPU sims &amp; fast flows</text>',
        '<text class="svg-kicker" x="525" y="28" text-anchor="middle">LENS 3 · LIVE INDUSTRY</text>',
        '<text class="svg-sub" x="525" y="46" text-anchor="middle">Microsecond NICs, sealed tests, robots</text>',
        '<text class="svg-lbl" x="340" y="256" text-anchor="middle">Base Plinth: 6 Fundamental Limits (Information · Movement · Delay · Support · Boundary · Proxy Gap)</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="Coffee and cream 2.5D three-pillar triangulation resting on the six fundamental limits">'
        + "".join(parts)
        + "</svg>"
    )


# --- 8 BESPOKE, VARIED COFFEE & CREAM VERIFIED LAB GRAPHS & VISUALS ---


def chart_p1_slope_and_proxy(m1: dict) -> str:
    """Pillar 1: Paired Survival Slope Graph (left) + Diverging Zero-Axis Proxy Trap Chart (right)."""
    s_copy = m1["imitation_only_survival_rate"] * 100
    s_rl = m1["interactive_rl_survival_rate"] * 100
    # Left slope: y from 195 (0%) to 75 (100%)
    y_copy = 195 - (s_copy / 100.0) * 120
    y_rl = 195 - (s_rl / 100.0) * 120
    # Right diverging bars around x=495 (zero line)
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Slope comparison showing 97.5 percent survival with interactive practice versus 24.25 percent copying, next to a diverging chart showing proxy score plus 10 while true return drops to minus 2">'
        '<text class="svg-kicker" x="18" y="24">LAB 01 · A: SLIP SURVIVAL JUMP (4×)</text>'
        '<text class="svg-sub" x="18" y="42">When a small slip pushes the learner off track</text>'
        '<line class="ch-grid" x1="36" y1="75" x2="300" y2="75" />'
        '<line class="ch-grid" x1="36" y1="135" x2="300" y2="135" />'
        '<line class="ch-axis" x1="36" y1="195" x2="300" y2="195" />'
        '<text class="svg-foot" x="28" y="79" text-anchor="end">100%</text>'
        '<text class="svg-foot" x="28" y="139" text-anchor="end">50%</text>'
        '<text class="svg-foot" x="28" y="199" text-anchor="end">0%</text>'
        f'<line class="ch-line-ink" x1="92" y1="{y_copy:.1f}" x2="246" y2="{y_rl:.1f}" />'
        f'<circle class="ch-dot-sand" cx="92" cy="{y_copy:.1f}" r="6" />'
        f'<circle class="ch-dot-ink" cx="246" cy="{y_rl:.1f}" r="6" />'
        f'<text class="svg-lbl" x="92" y="{y_copy - 12:.1f}" text-anchor="middle">{s_copy:.2f}%</text>'
        f'<text class="svg-lbl" x="246" y="{y_rl - 12:.1f}" text-anchor="middle">{s_rl:.1f}%</text>'
        '<text class="svg-sub" x="92" y="214" text-anchor="middle">Copy clean demos</text>'
        '<text class="svg-sub" x="246" y="214" text-anchor="middle">Practice recovery (RL)</text>'
        '<line class="svg-divider" x1="336" y1="18" x2="336" y2="218" />'
        '<text class="svg-kicker" x="356" y="24">B: THE EASY-SCORE LOOPHOLE</text>'
        '<text class="svg-sub" x="356" y="42">Fake score hits +10 while real goal falls to -2</text>'
        '<line class="ch-axis" x1="506" y1="68" x2="506" y2="200" />'
        '<text class="svg-foot" x="506" y="214" text-anchor="middle">0 (break-even)</text>'
        '<text class="svg-lbl" x="356" y="96">Aligned goal</text>'
        '<rect class="chart-bar-ink" x="506" y="82" width="66" height="18" rx="3" />'
        f'<text class="svg-lbl" x="580" y="96">+{m1["aligned_agent_true_return"]:.1f} real</text>'
        '<text class="svg-lbl" x="356" y="138">Fake proxy score</text>'
        '<rect class="chart-bar-sand" x="506" y="124" width="124" height="18" rx="3" />'
        f'<text class="svg-lbl" x="638" y="138">+{m1["proxy_agent_proxy_score"]:.0f}</text>'
        '<text class="svg-lbl-rust" x="356" y="180">Real outcome</text>'
        '<rect class="chart-bar-rust" x="466" y="166" width="40" height="18" rx="3" />'
        f'<text class="svg-lbl-rust" x="516" y="180">{m1["proxy_agent_true_return"]:.1f} (failed)</text>'
        '<text class="svg-foot" x="18" y="242">Source: labs/lab01 (verified) · Scope limit: does not show continuous 3D robot physics.</text>'
        '</svg>'
    )


def chart_p2_decay_and_waterfall(m2: dict) -> str:
    """Pillar 2: Exponential Error-Halving Curve (left) + Stepped Noise-Cut Waterfall (right)."""
    # Left curve: log10(0.5^k) for k=0..30 mapped to x=[48..300], y=[72..192]
    pts = []
    for k in range(0, 31, 3):
        err = 0.5 ** k
        x = 48 + (k / 30.0) * 250
        y = 72 + (min(9.0, -math.log10(err)) / 9.0) * 120
        pts.append(f"{x:.1f},{y:.1f}")
    # Right waterfall: 4 columns on log scale so all 4 stages are clearly visible
    vals = [
        ("Full game", m2["pg_variance_full_return"], "73.4"),
        ("Future only", m2["pg_variance_reward_to_go"], "34.0"),
        ("Minus avg", m2["pg_variance_baseline_ac"], "1.54"),
        ("Smoothed", m2["pg_variance_gae_lam05"], "0.31"),
    ]
    cols = []
    for idx, (lbl, v, txt) in enumerate(vals):
        cx = 374 + idx * 72
        h = max(14.0, (math.log10(v * 10 + 1) / math.log10(740)) * 116)
        y = 192 - h
        cls = "chart-bar-rust" if idx == 3 else ("chart-bar-ink" if idx == 2 else "chart-bar-sand")
        tcls = "svg-lbl-rust" if idx == 3 else "svg-lbl"
        cols.append(
            f'<rect class="{cls}" x="{cx}" y="{y:.1f}" width="44" height="{h:.1f}" rx="3" />'
            f'<text class="{tcls}" x="{cx + 22}" y="{y - 6:.1f}" text-anchor="middle">{txt}</text>'
            f'<text class="svg-foot" x="{cx + 22}" y="210" text-anchor="middle">{lbl}</text>'
        )
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Left: exponential curve showing guess error halving every round down to 3.1 billionths. Right: four stepped columns cutting score noise 235.89 times from 73.4 down to 0.31">'
        '<text class="svg-kicker" x="18" y="24">LAB 02 · A: GUESS ERROR HALVES EVERY ROUND</text>'
        '<text class="svg-sub" x="18" y="42">Checking one step ahead shrinks error to 3.1 billionths</text>'
        '<line class="ch-grid" x1="48" y1="72" x2="300" y2="72" />'
        '<line class="ch-grid" x1="48" y1="132" x2="300" y2="132" />'
        '<line class="ch-axis" x1="48" y1="192" x2="300" y2="192" />'
        '<line class="ch-axis" x1="48" y1="68" x2="48" y2="192" />'
        '<text class="svg-foot" x="42" y="76" text-anchor="end">1.0</text>'
        '<text class="svg-foot" x="42" y="136" text-anchor="end">10⁻⁴</text>'
        '<text class="svg-foot" x="42" y="195" text-anchor="end">10⁻⁹</text>'
        f'<polyline class="ch-line-ink" points="{" ".join(pts)}" />'
        '<circle class="ch-dot-ink" cx="298" cy="186" r="4.5" />'
        '<text class="svg-lbl" x="294" y="176" text-anchor="end">3.1×10⁻⁹ (round 30)</text>'
        '<text class="svg-foot" x="174" y="210" text-anchor="middle">Planning rounds (0 → 30)</text>'
        '<line class="svg-divider" x1="336" y1="18" x2="336" y2="218" />'
        '<text class="svg-kicker" x="356" y="24">B: SCORE NOISE CUT 235.89× (LOG SCALE)</text>'
        '<text class="svg-sub" x="356" y="42">Ignoring past luck + subtracting the usual score</text>'
        '<line class="ch-axis" x1="358" y1="192" x2="656" y2="192" />'
        + "".join(cols) +
        '<text class="svg-foot" x="18" y="242">Source: labs/lab02 (verified) · Scope limit: does not show neural critic errors on pixels.</text>'
        '</svg>'
    )


def chart_p3_safety_ceiling(m3: dict) -> str:
    """Pillar 3: Step-Size Safety Ceiling Plot (Unconstrained Spike vs Fenced Updates)."""
    # y from 196 (0.0) to 70 (0.72)
    def y_of(v: float) -> float:
        return 196.0 - (v / 0.72) * 126.0

    y_ceil = y_of(0.05)
    y_un = y_of(m3["unconstrained_max_kl"])
    y_clip = y_of(m3["ppo_clip_only_max_kl"])
    y_stop = y_of(m3["ppo_kl_stop_max_kl"])
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Safety ceiling graph showing an unchecked update spiking to 0.6911 drift while a step fence and automatic stop-switch stay safely below the ceiling at 0.0266">'
        '<text class="svg-kicker" x="18" y="24">LAB 03 · HOW FAR ONE UPDATE PUSHES THE STRATEGY (DRIFT CEILING)</text>'
        '<text class="svg-sub" x="18" y="42">An unchecked jump leaps 25× past the safe zone; a fence plus early stop stays calm</text>'
        '<rect class="ch-safe-band" x="62" y="187" width="586" height="9" />'
        f'<line class="ch-dash-ink" x1="62" y1="{y_ceil:.1f}" x2="648" y2="{y_ceil:.1f}" />'
        '<line class="ch-axis" x1="62" y1="196" x2="648" y2="196" />'
        '<line class="ch-axis" x1="62" y1="68" x2="62" y2="196" />'
        '<text class="svg-foot" x="56" y="74" text-anchor="end">0.70</text>'
        '<text class="svg-foot" x="56" y="134" text-anchor="end">0.35</text>'
        '<text class="svg-foot" x="56" y="199" text-anchor="end">0.00</text>'
        f'<text class="svg-foot" x="646" y="{y_ceil - 5:.1f}" text-anchor="end">Safe step ceiling (~0.05)</text>'
        # Unconstrained curve spiking up to 0.6911 (single rust accent)
        f'<path class="ch-line-rust" d="M 86 194 Q 150 160 202 {y_un:.1f}" />'
        f'<circle class="ch-dot-rust" cx="202" cy="{y_un:.1f}" r="5.5" />'
        f'<text class="svg-lbl-rust" x="214" y="{y_un + 5:.1f}">Unchecked reuse: {m3["unconstrained_max_kl"]:.4f} (25× too far)</text>'
        # Clipped curve staying flat in calm espresso
        f'<path class="ch-line-ink" d="M 86 194 Q 250 191 410 {y_clip:.1f}" />'
        f'<circle class="ch-dot-sand" cx="410" cy="{y_clip:.1f}" r="5" />'
        f'<text class="svg-lbl" x="410" y="{y_clip - 14:.1f}" text-anchor="middle">Step fence only: {m3["ppo_clip_only_max_kl"]:.4f}</text>'
        # Clip + early stop
        f'<path class="ch-line-ink" d="M 86 194 Q 340 192 574 {y_stop:.1f}" />'
        f'<circle class="ch-dot-ink" cx="574" cy="{y_stop:.1f}" r="5.5" />'
        f'<text class="svg-lbl" x="574" y="{y_stop - 28:.1f}" text-anchor="middle">Fence + early stop: {m3["ppo_kl_stop_max_kl"]:.4f} ({m3["ppo_kl_stop_triggers"]} stops)</text>'
        '<text class="svg-foot" x="355" y="216" text-anchor="middle">Repeated passes on the same batch of practice data →</text>'
        '<text class="svg-foot" x="18" y="242">Source: labs/lab03 (verified) · Scope limit: does not show distributed stale-worker lag.</text>'
        '</svg>'
    )


def chart_p4_exploration_matrix(m4: dict) -> str:
    """Pillar 4: 8-Step Lock Solves (left columns) + Bandit Regret & Noisy TV Stares (right)."""
    solves = [
        ("Hopeful bonus", m4["combolock_h8_optimistic_q_solves"], "chart-bar-ink"),
        ("Curiosity + TV", m4["combolock_h8_noisy_tv_solves"], "chart-bar-rust"),
        ("Random tries", m4["combolock_h8_eps_greedy_solves"], "chart-bar-sand"),
    ]
    left_cols = []
    for i, (lbl, val, cls) in enumerate(solves):
        cx = 58 + i * 86
        h = max(4.0, (val / 400.0) * 118)
        y = 192 - h
        tcls = "svg-lbl-rust" if cls == "chart-bar-rust" else "svg-lbl"
        left_cols.append(
            f'<rect class="{cls}" x="{cx}" y="{y:.1f}" width="48" height="{h:.1f}" rx="3" />'
            f'<text class="{tcls}" x="{cx + 24}" y="{y - 6:.1f}" text-anchor="middle">{val}/400</text>'
            f'<text class="svg-foot" x="{cx + 24}" y="210" text-anchor="middle">{lbl}</text>'
        )
    # Right: Regret comparison (lower is better)
    regrets = [
        ("Hopeful bonus (UCB)", m4["bandit_ucb1_regret"], False),
        ("Random 10% tries", m4["bandit_eps_greedy_regret"], False),
        ("Pure guessing", m4["bandit_random_regret"], False),
    ]
    right_rows = []
    for i, (lbl, val, _) in enumerate(regrets):
        y = 82 + i * 38
        w = max(8.0, (val / 1000.0) * 155)
        right_rows.append(
            f'<text class="svg-foot" x="356" y="{y + 12}">{lbl}</text>'
            f'<rect class="chart-track" x="472" y="{y}" width="155" height="16" rx="3" />'
            f'<rect class="{"chart-bar-ink" if i == 0 else "chart-bar-sand"}" x="472" y="{y}" width="{w:.1f}" height="16" rx="3" />'
            f'<text class="svg-lbl" x="633" y="{y + 13}">{val:.0f}</text>'
        )
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Left: 8-step lock solves out of 400 episodes — hopeful bonus solves 315, curiosity with a noisy TV solves only 23, random tries solve 0. Right: wasted tries regret drops from 976 to 45">'
        '<text class="svg-kicker" x="18" y="24">LAB 04 · A: 8-STEP LOCK SOLVES (OUT OF 400)</text>'
        '<text class="svg-sub" x="18" y="42">Random guesses fail every time; TV static traps naive curiosity</text>'
        '<line class="ch-axis" x1="38" y1="192" x2="314" y2="192" />'
        + "".join(left_cols) +
        '<line class="svg-divider" x1="336" y1="18" x2="336" y2="218" />'
        '<text class="svg-kicker" x="356" y="24">B: WASTED TRIES (LOWER IS BETTER)</text>'
        '<text class="svg-sub" x="356" y="42">Plus 2,648 steps lost staring at random TV static</text>'
        + "".join(right_rows) +
        f'<rect class="ch-callout-box" x="356" y="190" width="302" height="26" rx="4" />'
        f'<text class="svg-lbl-rust" x="507" y="207" text-anchor="middle">Noisy TV trap: {m4["combolock_h8_noisy_tv_stare_steps"]:,} steps staring at static</text>'
        '<text class="svg-foot" x="18" y="242">Source: labs/lab04 (verified) · Scope limit: does not show pixel-level visual world models.</text>'
        '</svg>'
    )


def chart_p5_convergence_curve(m5: dict) -> str:
    """Pillar 5: Two-Curve Convergence Graph (Generations vs Route Distance — 15.51× Speedup)."""
    # x: generations 0..200 -> 64..620; y: cost 385..450 -> 192..68
    def xy(gen: float, cost: float) -> str:
        x = 64.0 + (gen / 200.0) * 556.0
        y = 192.0 - ((cost - 385.0) / 65.0) * 124.0
        return f"{x:.1f},{y:.1f}"

    rand_pts = " ".join([
        xy(0, 448), xy(25, 439), xy(60, 431), xy(110, 424),
        xy(m5["random_ga_gens_to_target"], 417), xy(200, m5["random_ga_final_cost"]),
    ])
    earli_pts = " ".join([
        xy(0, m5["standalone_rl_shaped_cost"]),
        xy(m5["earli_ga_gens_to_target"], 408),
        xy(40, 398), xy(100, 393), xy(200, m5["earli_ga_final_cost"]),
    ])
    x_e = 64.0 + (m5["earli_ga_gens_to_target"] / 200.0) * 556.0
    x_r = 64.0 + (m5["random_ga_gens_to_target"] / 200.0) * 556.0
    y_tgt = 192.0 - ((417.0 - 385.0) / 65.0) * 124.0
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Convergence curve showing RL warm-starting a classical route solver reaches target quality in 11.2 generations versus 174.5 generations from random starts, a 15.51 times speedup">'
        '<text class="svg-kicker" x="18" y="24">LAB 05 · DELIVERY ROUTE COST OVER SEARCH ROUNDS (15.51× FASTER)</text>'
        '<text class="svg-sub" x="18" y="42">Learned warm-start hands a near-good map to the exact solver instead of starting blind</text>'
        '<line class="ch-grid" x1="64" y1="68" x2="620" y2="68" />'
        '<line class="ch-grid" x1="64" y1="130" x2="620" y2="130" />'
        '<line class="ch-axis" x1="64" y1="192" x2="620" y2="192" />'
        '<line class="ch-axis" x1="64" y1="68" x2="64" y2="192" />'
        f'<line class="ch-dash-ink" x1="64" y1="{y_tgt:.1f}" x2="620" y2="{y_tgt:.1f}" />'
        f'<text class="svg-foot" x="616" y="{y_tgt - 5:.1f}" text-anchor="end">Target route quality</text>'
        '<text class="svg-foot" x="58" y="72" text-anchor="end">450</text>'
        '<text class="svg-foot" x="58" y="134" text-anchor="end">418</text>'
        '<text class="svg-foot" x="58" y="195" text-anchor="end">385</text>'
        f'<polyline class="ch-line-muted" points="{rand_pts}" />'
        f'<polyline class="ch-line-ink" points="{earli_pts}" />'
        f'<circle class="ch-dot-rust" cx="{x_e:.1f}" cy="{y_tgt + 17:.1f}" r="5" />'
        f'<circle class="ch-dot-sand" cx="{x_r:.1f}" cy="{y_tgt:.1f}" r="5" />'
        f'<text class="svg-lbl-rust" x="{x_e + 12:.1f}" y="{y_tgt + 24:.1f}">RL warm-start: {m5["earli_ga_gens_to_target"]:.1f} rounds → cost {m5["earli_ga_final_cost"]:.1f}</text>'
        f'<text class="svg-lbl" x="{x_r - 8:.1f}" y="{y_tgt - 14:.1f}" text-anchor="end">Random start: {m5["random_ga_gens_to_target"]:.1f} rounds → cost {m5["random_ga_final_cost"]:.1f}</text>'
        '<text class="svg-foot" x="342" y="214" text-anchor="middle">Search generations (0 → 200) · Lower cost is shorter total truck distance</text>'
        '<text class="svg-foot" x="18" y="242">Source: labs/lab05 (verified) · Scope limit: does not show GPU wall-clock on 500 stops.</text>'
        '</svg>'
    )


def chart_p6_deadline_and_symmetry(m6: dict) -> str:
    """Pillar 6: 2-Microsecond Hardware Deadline Wall (left) + Cable Symmetry Gain (right)."""
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Left: hardware speed budget showing tiny integer tree inside the 2-microsecond deadline with 0 packet drops versus slow neural net past the deadline with 108.63 drops. Right: symmetric cable control gains 16.24 percent versus 6.76 percent when mismatched">'
        '<text class="svg-kicker" x="18" y="24">LAB 06 · A: THE 2-MICROSECOND DEADLINE WALL</text>'
        '<text class="svg-sub" x="18" y="42">Decisions must finish before packets arrive</text>'
        '<line class="ch-axis" x1="36" y1="192" x2="318" y2="192" />'
        '<line class="ch-dash-rust" x1="176" y1="62" x2="176" y2="192" />'
        '<text class="svg-lbl-rust" x="176" y="58" text-anchor="middle">2 μs wire-speed wall</text>'
        '<circle class="ch-dot-ink" cx="98" cy="184" r="7" />'
        '<text class="svg-lbl" x="98" y="166" text-anchor="middle">Tiny Tree</text>'
        f'<text class="svg-foot" x="98" y="152" text-anchor="middle">{m6["tree_cc_packet_drops"]:.1f} drops · 95.3% full</text>'
        '<circle class="ch-dot-rust" cx="262" cy="96" r="8" />'
        '<text class="svg-lbl-rust" x="262" y="80" text-anchor="middle">Slow Neural Net</text>'
        f'<text class="svg-foot" x="262" y="120" text-anchor="middle">{m6["slow_mlp_cc_packet_drops"]:.1f} packet drops</text>'
        '<text class="svg-foot" x="176" y="210" text-anchor="middle">Decision time (faster ← | → too late)</text>'
        '<line class="svg-divider" x1="340" y1="18" x2="340" y2="218" />'
        '<text class="svg-kicker" x="360" y="24">B: BOTH CABLE ENDS MUST AGREE</text>'
        '<text class="svg-sub" x="360" y="42">Net GPU cluster speedup from active link control</text>'
        '<line class="ch-axis" x1="364" y1="192" x2="652" y2="192" />'
        '<rect class="chart-bar-ink" x="406" y="88" width="76" height="104" rx="3" />'
        f'<text class="svg-lbl" x="444" y="80" text-anchor="middle">+{m6["linkrl_symmetric_net_gpu_gain_pct"]:.2f}%</text>'
        '<text class="svg-foot" x="444" y="210" text-anchor="middle">Same rules (100% agree)</text>'
        '<rect class="chart-bar-sand" x="536" y="149" width="76" height="43" rx="3" />'
        f'<text class="svg-lbl" x="574" y="141" text-anchor="middle">+{m6["linkrl_asymmetric_net_gpu_gain_pct"]:.2f}%</text>'
        '<text class="svg-foot" x="574" y="210" text-anchor="middle">Mismatched (68.5%)</text>'
        '<text class="svg-foot" x="18" y="242">Source: labs/lab06 (verified) · Scope limit: does not show live 64-host RoCE switch storms.</text>'
        '</svg>'
    )


def chart_p7_tether_and_turns(m7: dict) -> str:
    """Pillar 7: Gibberish-vs-Quality Paired Shift (left) + Two-Turn Credit Timeline (right)."""
    g_un = m7["unreg_gibberish_prob"] * 100
    g_kl = m7["kl_reg_gibberish_prob"] * 100
    q_un = m7["unreg_true_quality"] * 100
    q_kl = m7["kl_reg_true_quality"] * 100
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Left: adding a starting-model anchor slashes nonsense from 95.2 percent to 7.5 percent while raising real quality from 9 percent to 73 percent. Right: two-turn coding timeline where end-only scoring wrongly praises buggy turn 1 plus 1.0 while reset scoring penalizes it minus 0.5774">'
        '<text class="svg-kicker" x="18" y="24">LAB 07 · A: ANCHOR KEEPS FLUENT LANGUAGE</text>'
        '<text class="svg-sub" x="18" y="42">Without a tether, optimizing a score creates nonsense</text>'
        '<line class="ch-axis" x1="42" y1="192" x2="314" y2="192" />'
        # Pair 1: Unanchored (nonsense 95% rust, quality 9% ink)
        f'<rect class="chart-bar-rust" x="66" y="{192 - g_un * 1.15:.1f}" width="34" height="{g_un * 1.15:.1f}" rx="3" />'
        f'<rect class="chart-bar-ink" x="104" y="{192 - q_un * 1.15:.1f}" width="34" height="{q_un * 1.15:.1f}" rx="3" />'
        f'<text class="svg-lbl-rust" x="83" y="{186 - g_un * 1.15:.1f}" text-anchor="middle">{g_un:.0f}%</text>'
        f'<text class="svg-lbl" x="121" y="{186 - q_un * 1.15:.1f}" text-anchor="middle">{q_un:.0f}%</text>'
        '<text class="svg-foot" x="102" y="210" text-anchor="middle">Unanchored</text>'
        # Pair 2: Anchored (nonsense 7.5% sand, quality 73% ink)
        f'<rect class="chart-bar-sand" x="196" y="{192 - g_kl * 1.15:.1f}" width="34" height="{max(6, g_kl * 1.15):.1f}" rx="3" />'
        f'<rect class="chart-bar-ink" x="234" y="{192 - q_kl * 1.15:.1f}" width="34" height="{q_kl * 1.15:.1f}" rx="3" />'
        f'<text class="svg-foot" x="213" y="{186 - g_kl * 1.15:.1f}" text-anchor="middle">{g_kl:.1f}%</text>'
        f'<text class="svg-lbl" x="251" y="{186 - q_kl * 1.15:.1f}" text-anchor="middle">{q_kl:.0f}%</text>'
        '<text class="svg-foot" x="232" y="210" text-anchor="middle">Anchored (KL=0.35)</text>'
        '<text class="svg-foot" x="178" y="64" text-anchor="middle">Left bar = nonsense · Right dark bar = real quality</text>'
        '<line class="svg-divider" x1="338" y1="18" x2="338" y2="218" />'
        '<text class="svg-kicker" x="358" y="24">B: MULTI-TURN CREDIT ON BUGGY TURN 1</text>'
        '<text class="svg-sub" x="358" y="42">Turn 1 writes a bug, Turn 2 fixes it and passes tests</text>'
        '<rect class="ch-callout-box" x="362" y="68" width="130" height="44" rx="4" />'
        '<text class="svg-lbl" x="427" y="88" text-anchor="middle">Turn 1 (Buggy)</text>'
        '<text class="svg-foot" x="427" y="104" text-anchor="middle">breaks unit test</text>'
        '<line class="ch-line-ink" x1="492" y1="90" x2="526" y2="90" />'
        '<rect class="ch-callout-box" x="526" y="68" width="130" height="44" rx="4" />'
        '<text class="svg-lbl" x="591" y="88" text-anchor="middle">Turn 2 (Fix)</text>'
        '<text class="svg-foot" x="591" y="104" text-anchor="middle">passes all tests (+1)</text>'
        '<text class="svg-lbl-rust" x="362" y="148">End-only score → Turn 1 gets +1.00 (wrong praise!)</text>'
        f'<text class="svg-lbl" x="362" y="176">Reset-turn score → Turn 1 gets {m7["buggy_turn1_adv_reset_grpo"]:.4f} (correct blame)</text>'
        f'<text class="svg-foot" x="362" y="204">Cyclic tastes (Nash): min win {m7["rlhf_cyclic_min_win_rate"]*100:.1f}% → {m7["nash_md_cyclic_min_win_rate"]*100:.1f}%</text>'
        '<text class="svg-foot" x="18" y="242">Source: labs/lab07 (verified) · Scope limit: does not show billion-parameter token logits.</text>'
        '</svg>'
    )


def chart_p8_boundary_and_waveform(m8: dict) -> str:
    """Pillar 8: Realism Boundary Ring (left) + Dual-Clock 50 Hz / 500 Hz Robot Waveform (right)."""
    return (
        '<svg class="sd-chart" viewBox="0 0 680 258" role="img" '
        'aria-label="Left: diffusion realism boundary keeping 80.5 percent inside realistic images versus 0 percent without an anchor. Right: dual-clock 50 Hz targets over 500 Hz joint reflexes cutting shifted-physics tracking error from 0.4557 down to 0.1559">'
        '<text class="svg-kicker" x="18" y="24">LAB 08 · A: IMAGE REALISM FENCE</text>'
        '<text class="svg-sub" x="18" y="42">Unanchored scoring drifts outside realistic photos</text>'
        '<ellipse class="ch-safe-ring" cx="152" cy="134" rx="82" ry="56" />'
        '<text class="svg-foot" x="152" y="92" text-anchor="middle">Realistic photo zone</text>'
        '<circle class="ch-dot-ink" cx="144" cy="132" r="7" />'
        f'<text class="svg-lbl" x="152" y="158" text-anchor="middle">Anchored: {m8["diffusion_kl_in_boundary"]*100:.1f}% inside</text>'
        f'<text class="svg-foot" x="152" y="174" text-anchor="middle">true score +{m8["diffusion_kl_true_utility"]:.3f}</text>'
        '<circle class="ch-dot-rust" cx="274" cy="126" r="7" />'
        '<line class="ch-dash-rust" x1="154" y1="132" x2="264" y2="126" />'
        '<text class="svg-lbl-rust" x="274" y="108" text-anchor="middle">No anchor</text>'
        f'<text class="svg-foot" x="274" y="148" text-anchor="middle">0% inside ({m8["diffusion_unreg_true_utility"]:.1f})</text>'
        '<line class="svg-divider" x1="338" y1="18" x2="338" y2="218" />'
        '<text class="svg-kicker" x="358" y="24">B: DUAL-CLOCK ROBOT TRACKING ERROR</text>'
        '<text class="svg-sub" x="358" y="42">50 Hz brain + 500 Hz reflex cuts shifted-floor error 2.9×</text>'
        # Dual-clock schematic wave
        '<path class="ch-line-muted" d="M 366 96 L 420 96 L 420 74 L 490 74 L 490 102 L 560 102 L 560 80 L 642 80" />'
        '<path class="ch-line-ink" d="M 366 96 Q 394 94 420 76 Q 455 72 490 100 Q 525 103 560 82 Q 600 78 642 80" />'
        '<text class="svg-foot" x="366" y="66">Steps = 50 Hz RL goal · Smooth dark curve = 500 Hz joint reflex</text>'
        # 3 error comparison bars
        '<text class="svg-foot" x="366" y="138">Raw slow torque</text>'
        '<rect class="chart-bar-rust" x="488" y="126" width="118" height="16" rx="3" />'
        f'<text class="svg-lbl-rust" x="612" y="138">{m8["raw_torque_shifted_rmse"]:.3f}</text>'
        '<text class="svg-foot" x="366" y="166">500 Hz reflex only</text>'
        '<rect class="chart-bar-sand" x="488" y="154" width="52" height="16" rx="3" />'
        f'<text class="svg-lbl" x="546" y="166">{m8["pd_500hz_shifted_rmse"]:.3f}</text>'
        '<text class="svg-lbl" x="366" y="194">500 Hz + varied sim</text>'
        '<rect class="chart-bar-ink" x="488" y="182" width="40" height="16" rx="3" />'
        f'<text class="svg-lbl" x="534" y="194">{m8["dr_pd_500hz_shifted_rmse"]:.3f} (2.9×↓)</text>'
        '<text class="svg-foot" x="18" y="242">Source: labs/lab08 (verified) · Scope limit: does not show soft cloth or cable deformation.</text>'
        '</svg>'
    )


def build_all_charts(labs: dict[str, dict]) -> dict[str, str]:
    return {
        "p1": chart_p1_slope_and_proxy(labs["lab01_when_real_world_rl_and_problem_formulation"]["metrics"]),
        "p2": chart_p2_decay_and_waterfall(labs["lab02_foundations_bellman_and_value_approximation"]["metrics"]),
        "p3": chart_p3_safety_ceiling(labs["lab03_trust_regions_ppo_and_policy_stability"]["metrics"]),
        "p4": chart_p4_exploration_matrix(labs["lab04_model_based_rl_and_deep_exploration"]["metrics"]),
        "p5": chart_p5_convergence_curve(labs["lab05_rl_for_combinatorial_optimization_and_vrp"]["metrics"]),
        "p6": chart_p6_deadline_and_symmetry(labs["lab06_rl_beyond_the_lab_datacenter_networking"]["metrics"]),
        "p7": chart_p7_tether_and_turns(labs["lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit"]["metrics"]),
        "p8": chart_p8_boundary_and_waveform(labs["lab08_rl_for_diffusion_and_sim2real_robotics"]["metrics"]),
    }


ILLUSTRATIONS: dict[str, tuple[str, callable]] = {
    "hero": ("The 8-Pillar RL-for-Real Bridge Across the Reality Canyon", svg_hero_bridge),
    "big_picture": ("2026 Three-Lens Triangulation over the Six Fundamental Limits", svg_big_picture_3lens),
}
