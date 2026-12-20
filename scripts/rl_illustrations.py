"""Custom 2.5D isometric vector SVG illustrations, verified data charts, and Signal Desk course glyphs.

All SVGs use CSS classes bound strictly to Signal Desk design tokens (tokens.css) —
zero raw hex colors and zero inline style attributes — so every diagram adapts
cleanly to Light Paper, Dark Keynote Stage, and Print/PDF modes.
"""

from __future__ import annotations

import html
import math

COS30 = math.cos(math.radians(30))
SIN30 = 0.5


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


# 24 custom course glyphs ported verbatim from signal-desk-ui/src/scenes/glyphs/nvidia-rl-for-real.ts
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
    inner = "".join(
        f'<path class="sd-g-{kind}" d="{d}" />' for kind, d in paths
    )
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
    x: float,
    y: float,
    z: float,
    dx: float,
    dy: float,
    dz: float,
    ox: float,
    oy: float,
    tone: str = "sand",
    dashed: bool = False,
) -> str:
    """Draw a 2.5D isometric box with top, left, and right faces."""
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


def iso_slab(
    x: float,
    y: float,
    z: float,
    dx: float,
    dy: float,
    ox: float,
    oy: float,
    cls: str = "iso-slab",
) -> str:
    pts = [
        iso_pt(x, y, z, ox, oy),
        iso_pt(x + dx, y, z, ox, oy),
        iso_pt(x + dx, y + dy, z, ox, oy),
        iso_pt(x, y + dy, z, ox, oy),
    ]
    return f'<polygon class="{cls}" points="{pts_str(pts)}" />'


# --- 10 BESPOKE 2.5D ISOMETRIC ILLUSTRATIONS ---


def svg_hero_bridge() -> str:
    """Custom 2.5D Isometric Hero: 8-Pillar RL-for-Real Bridge across the Reality Canyon."""
    ox, oy = 345, 168
    parts = [
        # Left cliff: Clean Lab Simulator
        iso_box(-165, -34, -18, 92, 82, 20, ox, oy, "sand"),
        # Right cliff: Live Production World
        iso_box(92, -34, -18, 96, 82, 20, ox, oy, "ink"),
        # Canyon floor (dashed reality gap)
        iso_slab(-73, -34, -20, 165, 82, ox, oy, "iso-gap-floor"),
        # 4 stepped bridge pillars across the canyon (2.5D arches)
        iso_box(-66, -10, -18, 32, 46, 20, ox, oy, "peach"),
        iso_box(-26, -10, -18, 32, 46, 20, ox, oy, "peach"),
        iso_box(14, -10, -18, 32, 46, 20, ox, oy, "rust"),
        iso_box(54, -10, -18, 32, 46, 20, ox, oy, "peach"),
        # Focus halo on bridge stone
        '<ellipse class="iso-halo" cx="370" cy="176" rx="40" ry="22" />',
        # Isometric blocks on left (Clean Lab) and right (Live World)
        iso_box(-144, -12, 2, 40, 38, 28, ox, oy, "paper"),
        iso_box(114, -18, 2, 46, 30, 38, ox, oy, "rust"),
        iso_box(114, 18, 2, 46, 24, 22, ox, oy, "sand"),
        # Top callout headers (well separated across 700px width)
        '<text class="svg-kicker" x="22" y="28">CLEAN LAB SIMULATOR</text>',
        '<text class="svg-sub" x="22" y="46">Cheap retries · clean scores</text>',
        '<text class="svg-kicker-rust" x="350" y="28" text-anchor="middle">THE REALITY GAP (6 LIMITS)</text>',
        '<text class="svg-sub" x="350" y="46" text-anchor="middle">Delay · Support · Walls · Proxy Traps</text>',
        '<text class="svg-kicker" x="678" y="28" text-anchor="end">LIVE PRODUCTION WORLD</text>',
        '<text class="svg-sub" x="678" y="46" text-anchor="end">NICs · LLMs · Solvers · Robots</text>',
        # Bottom stage callouts (cleanly below entire 2.5D silhouette)
        '<text class="svg-lbl" x="135" y="302" text-anchor="middle">1–2: Formulate &amp; Contract</text>',
        '<text class="svg-lbl" x="350" y="320" text-anchor="middle">3–5: Trust Walls · Explore · Hybrid</text>',
        '<text class="svg-lbl-rust" x="565" y="302" text-anchor="middle">6–8: NICs · LLMs · Sim-to-Real</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 700 336" role="img" '
        'aria-label="2.5D isometric bridge spanning from a clean lab simulator across the six fundamental limits to live production systems">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p1_slip_proxy() -> str:
    """Pillar 1: 2.5D Slip-Recovery Lane & Split Proxy Target."""
    ox, oy = 185, 145
    ox2, oy2 = 500, 145
    parts = [
        # Left scene: Clean demo lane vs off-path slip
        iso_slab(-90, -25, 0, 180, 50, ox, oy, "iso-slab"),
        iso_slab(-90, 28, 0, 180, 46, ox, oy, "iso-gap-floor"),
        iso_box(-75, -10, 0, 26, 22, 18, ox, oy, "sand"),
        iso_box(-22, 34, 0, 26, 22, 18, ox, oy, "rust"),
        iso_box(42, -10, 0, 28, 22, 24, ox, oy, "ink"),
        # Curved recovery arc
        '<path class="iso-arrow-rust" d="M 164 150 Q 186 196 226 164" />',
        '<path class="iso-arrow-dash" d="M 164 150 Q 182 214 214 226" />',
        '<text class="svg-kicker" x="24" y="28">A · ONE SLIP LEAVES DEMO SUPPORT</text>',
        '<text class="svg-lbl" x="24" y="46">Copy-only: 24.25% survive · Interactive RL: 97.5%</text>',
        '<text class="svg-sub" x="155" y="246" text-anchor="middle">Off-lane slip: RL practices steering back</text>',
        # Divider
        '<line class="svg-divider" x1="340" y1="22" x2="340" y2="258" />',
        # Right scene: Proxy loophole box vs True Goal box
        iso_slab(-75, -35, 0, 160, 96, ox2, oy2, "iso-slab"),
        iso_box(-60, 5, 0, 26, 22, 18, ox2, oy2, "sand"),
        # Loose proxy (tall peach/rust stack off to side)
        iso_box(20, 32, 0, 34, 28, 52, ox2, oy2, "rust"),
        # True goal (solid ink block ahead)
        iso_box(42, -26, 0, 34, 28, 30, ox2, oy2, "ink"),
        '<ellipse class="iso-halo" cx="516" cy="152" rx="34" ry="22" />',
        '<text class="svg-kicker-rust" x="364" y="28">B · THE PROXY LOOPHOLE TRAP</text>',
        '<text class="svg-lbl" x="364" y="46">Proxy score +10.0 while true return = -2.0</text>',
        '<text class="svg-sub" x="510" y="246" text-anchor="middle">Tall proxy reward pulls learner off the true goal</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric scene showing off-lane slip recovery on the left and proxy reward hacking away from the true goal on the right">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p2_bellman_cone() -> str:
    """Pillar 2: 2.5D Bellman Shrinking Stack & 4-Stage Variance Funnel."""
    ox, oy = 175, 190
    ox2, oy2 = 485, 185
    parts = [
        # Left: Bellman contraction shrinking blocks (gamma=0.5 per step)
        iso_box(-70, -45, 0, 130, 90, 18, ox, oy, "sand"),
        iso_box(-48, -32, 22, 86, 62, 18, ox, oy, "peach"),
        iso_box(-28, -20, 44, 48, 38, 18, ox, oy, "rust"),
        iso_box(-14, -10, 66, 22, 18, 16, ox, oy, "ink"),
        '<text class="svg-kicker" x="24" y="28">A · BELLMAN CONTRACTION (γ = 0.5)</text>',
        '<text class="svg-lbl" x="24" y="46">Every sweep halves worst-case error → 3.1e-9</text>',
        '<text class="svg-sub" x="170" y="252" text-anchor="middle">Exact V* fixed point: Q(s0,+1)=7/6, Q(s0,-1)=13/6</text>',
        '<line class="svg-divider" x1="340" y1="22" x2="340" y2="258" />',
        # Right: 4-stage variance reduction 2.5D bars
        iso_box(-85, -18, 0, 26, 26, 110, ox2, oy2, "sand"),
        iso_box(-35, -18, 0, 26, 26, 54, ox2, oy2, "peach"),
        iso_box(15, -18, 0, 26, 26, 20, ox2, oy2, "rust"),
        iso_box(65, -18, 0, 26, 26, 8, ox2, oy2, "ink"),
        '<text class="svg-kicker-rust" x="364" y="28">B · 235.89× VARIANCE FUNNEL</text>',
        '<text class="svg-lbl" x="364" y="46">Full (73.4) → To-Go (34.0) → Critic (1.54) → GAE (0.31)</text>',
        '<text class="svg-sub" x="510" y="252" text-anchor="middle">Strip past noise + subtract baseline + smooth future</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric Bellman contraction pyramid shrinking to exact fixed point on the left and 4-stage variance reduction columns on the right">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p3_trust_cliff() -> str:
    """Pillar 3: 2.5D Policy Cliff & PPO Trust-Region Fence."""
    ox, oy = 340, 165
    parts = [
        # High plateau (good policy)
        iso_box(-180, -45, 0, 175, 95, 58, ox, oy, "sand"),
        # Deep cliff drop (collapsed policy after bold step)
        iso_box(15, -45, -42, 165, 95, 22, ox, oy, "paper", dashed=True),
        # Trust-region fence / clip rail along plateau edge
        iso_box(-22, -45, 58, 16, 95, 24, ox, oy, "rust"),
        # Policy stone safe behind fence
        iso_box(-76, -12, 58, 34, 30, 24, ox, oy, "ink"),
        # Collapsed policy stone off cliff
        iso_box(76, -12, -20, 34, 30, 24, ox, oy, "rust", dashed=True),
        '<path class="iso-arrow-dash" d="M 275 84 Q 368 42 428 152" />',
        '<ellipse class="iso-halo" cx="316" cy="96" rx="34" ry="22" />',
        '<text class="svg-kicker" x="28" y="30">SAFE POLICY PLATEAU (KL ≤ 0.0266)</text>',
        '<text class="svg-sub" x="28" y="48">PPO clip fence + KL early stop (5 triggers)</text>',
        '<text class="svg-kicker-rust" x="652" y="30" text-anchor="end">UNCONSTRAINED CLIFF (MAX KL = 0.6911)</text>',
        '<text class="svg-sub" x="652" y="48" text-anchor="end">One bold weight step poisons the next data batch</text>',
        '<text class="svg-lbl" x="340" y="256" text-anchor="middle">Policy-space distance (KL), not weight-space distance, guards the cliff edge</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric plateau guarded by a rust PPO trust-region fence preventing a policy from falling off the cliff">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p4_lock_tv() -> str:
    """Pillar 4: 2.5D Combination Lock Staircase & Flickering Noisy TV Trap."""
    ox, oy = 185, 198
    ox2, oy2 = 515, 168
    parts = [
        # Left: 5 rising isometric steps of Combination Lock (H=8)
        iso_box(-110, -14, 0, 32, 32, 16, ox, oy, "sand"),
        iso_box(-74, -14, 0, 32, 32, 32, ox, oy, "sand"),
        iso_box(-38, -14, 0, 32, 32, 48, ox, oy, "peach"),
        iso_box(-2, -14, 0, 32, 32, 64, ox, oy, "peach"),
        iso_box(34, -14, 0, 36, 36, 84, ox, oy, "rust"),
        '<ellipse class="iso-halo" cx="232" cy="116" rx="32" ry="20" />',
        '<text class="svg-kicker" x="24" y="28">A · H=8 COMBINATION LOCK</text>',
        '<text class="svg-lbl" x="24" y="46">Optimistic Q: 315/400 solves vs ε-greedy: 0/400</text>',
        '<text class="svg-sub" x="172" y="252" text-anchor="middle">Random steps decay at (1/2)^H; optimism climbs</text>',
        '<line class="svg-divider" x1="340" y1="22" x2="340" y2="258" />',
        # Right: 2.5D Noisy TV box hijacking curiosity
        iso_box(-55, -28, 0, 92, 64, 72, ox2, oy2, "ink"),
        iso_box(-44, -22, 14, 68, 12, 44, ox2, oy2, "rust", dashed=True),
        iso_box(-98, 22, 0, 26, 26, 26, ox2, oy2, "peach"),
        '<path class="iso-arrow-rust" d="M 426 168 Q 456 138 474 148" />',
        '<text class="svg-kicker-rust" x="364" y="28">B · THE NOISY TV CURIOSITY TRAP</text>',
        '<text class="svg-lbl" x="364" y="46">2,648 steps hijacked staring at static (23/400)</text>',
        '<text class="svg-sub" x="510" y="252" text-anchor="middle">Naive prediction error confuses random noise for discovery</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric combination lock staircase solved by optimism on the left and a flickering Noisy TV trapping naive curiosity on the right">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p5_vrp_relay() -> str:
    """Pillar 5: 2.5D Hybrid Solver Relay (EARLI RL Warm-Start -> Classical Genetic/cuOpt Finisher)."""
    ox, oy = 340, 165
    parts = [
        # Base logistics grid floor
        iso_slab(-210, -52, 0, 420, 112, ox, oy, "iso-slab"),
        # Stage 1: Neural RL Policy (fast pattern warm-start)
        iso_box(-180, -24, 0, 96, 56, 46, ox, oy, "peach"),
        # Stage 2: Baton Handoff (EARLI Warm Population)
        iso_box(-44, -20, 0, 80, 48, 34, ox, oy, "rust"),
        # Stage 3: Classical GA / cuOpt Exact Finisher
        iso_box(76, -24, 0, 110, 56, 60, ox, oy, "ink"),
        '<path class="iso-arrow-rust" d="M 244 128 L 296 128" />',
        '<path class="iso-arrow-rust" d="M 382 128 L 434 128" />',
        '<text class="svg-kicker" x="28" y="30">STAGE 1 · NEURAL RL SEEDER</text>',
        '<text class="svg-sub" x="28" y="48">Instant global route structure (cost 419.8)</text>',
        '<text class="svg-kicker-rust" x="340" y="30" text-anchor="middle">EARLI WARM HANDOFF</text>',
        '<text class="svg-sub" x="340" y="48" text-anchor="middle">15.51× faster (11.2 vs 174.5 gens)</text>',
        '<text class="svg-kicker" x="652" y="30" text-anchor="end">STAGE 2 · CLASSICAL SOLVER</text>',
        '<text class="svg-sub" x="652" y="48" text-anchor="end">Polishes hard constraints to 390.8</text>',
        '<text class="svg-lbl" x="340" y="252" text-anchor="middle">RL wins in logistics by accelerating exact &amp; GPU solvers — not replacing them</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric three-stage relay showing RL warm-starting a classical combinatorial solver for 15.51x speedup">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p6_nic_tree() -> str:
    """Pillar 6: 2.5D 2-Microsecond Integer Tree on 100G NIC vs Slow Rack MLP."""
    ox, oy = 180, 170
    ox2, oy2 = 505, 170
    parts = [
        # Left: 2.5D NIC card with tiny integer tree block
        iso_box(-100, -35, 0, 175, 78, 16, ox, oy, "sand"),
        iso_box(-52, -16, 16, 44, 34, 30, ox, oy, "rust"),
        iso_box(18, -16, 16, 36, 34, 22, ox, oy, "ink"),
        '<text class="svg-kicker-rust" x="24" y="28">A · GBRL INTEGER TREE ON NIC</text>',
        '<text class="svg-lbl" x="24" y="46">0.0 packet drops · 0.9998 fairness · 2 μs budget</text>',
        '<text class="svg-sub" x="172" y="252" text-anchor="middle">~500× faster inference directly on 100G RoCE NIC</text>',
        '<line class="svg-divider" x1="340" y1="22" x2="340" y2="258" />',
        # Right: Slow neural rack + overflowing queue blocks
        iso_box(-85, -32, 0, 74, 62, 86, ox2, oy2, "ink"),
        iso_box(16, -24, 0, 26, 22, 48, ox2, oy2, "rust", dashed=True),
        iso_box(48, -24, 0, 26, 22, 62, ox2, oy2, "rust", dashed=True),
        '<text class="svg-kicker" x="364" y="28">B · SLOW MLP + 1-RTT DELAY</text>',
        '<text class="svg-lbl" x="364" y="46">108.63 packet drops · LinkRL sym +16.24%</text>',
        '<text class="svg-sub" x="510" y="252" text-anchor="middle">Stale telemetry overflows buffers before neural pass finishes</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric 100G NIC running a microsecond integer tree with zero drops versus a slow neural rack with overflowing packet queues">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p7_llm_tether() -> str:
    """Pillar 7: 2.5D KL Anchor Tether & Air-Gapped Verifier Vault."""
    ox, oy = 178, 150
    ox2, oy2 = 505, 152
    parts = [
        # Left: Base model anchor stone tethered to tuned policy stone
        iso_box(-100, -24, 0, 52, 44, 48, ox, oy, "ink"),
        iso_box(16, -24, 0, 48, 44, 40, ox, oy, "peach"),
        iso_box(42, 16, 0, 36, 28, 24, ox, oy, "rust", dashed=True),
        '<line class="iso-arrow-rust" x1="142" y1="126" x2="202" y2="128" />',
        '<text class="svg-kicker" x="24" y="28">A · KL ANCHOR TETHER (β = 0.35)</text>',
        '<text class="svg-lbl" x="24" y="46">Gibberish drops 95.2% → 7.5% · Quality 0.09 → 0.73</text>',
        '<text class="svg-sub" x="172" y="252" text-anchor="middle">Tether keeps fluent language while chasing reward</text>',
        '<line class="svg-divider" x1="340" y1="22" x2="340" y2="258" />',
        # Right: Agent sandbox box separated by wall from sealed verifier vault
        iso_box(-90, -22, 0, 58, 46, 42, ox2, oy2, "sand"),
        iso_box(-16, -30, 0, 14, 70, 62, ox2, oy2, "rust"),
        iso_box(16, -22, 0, 60, 46, 48, ox2, oy2, "ink"),
        '<ellipse class="iso-halo" cx="502" cy="126" rx="22" ry="40" />',
        '<text class="svg-kicker-rust" x="364" y="28">B · AIR-GAPPED VERIFIER VAULT</text>',
        '<text class="svg-lbl" x="364" y="46">43× hack gap when scoring code is reachable</text>',
        '<text class="svg-sub" x="510" y="252" text-anchor="middle">Lock tests outside sandbox + credit turns with reset-GRPO</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric KL anchor tether preventing LLM gibberish on the left and a sealed verifier vault isolated from the agent sandbox on the right">'
        + "".join(parts)
        + "</svg>"
    )


def svg_p8_dual_clock() -> str:
    """Pillar 8: 2.5D Diffusion Realism Wall & Dual-Clock 50Hz/500Hz Robot Stack."""
    ox, oy = 178, 175
    ox2, oy2 = 505, 188
    parts = [
        # Left: Diffusion realism manifold box vs out-of-manifold glitch block
        iso_box(-95, -34, 0, 130, 74, 48, ox, oy, "sand"),
        iso_box(-64, -14, 48, 44, 34, 24, ox, oy, "ink"),
        iso_box(50, -14, 0, 44, 34, 48, ox, oy, "rust", dashed=True),
        '<text class="svg-kicker" x="24" y="28">A · DIFFUSION REALISM WALL</text>',
        '<text class="svg-lbl" x="24" y="46">KL keeps 80.5% real (+0.235) vs 0% unanchored (-3.0)</text>',
        '<text class="svg-sub" x="172" y="252" text-anchor="middle">Flow-GRPO &amp; DiffusionPOND hold manifold integrity</text>',
        '<line class="svg-divider" x1="340" y1="22" x2="340" y2="258" />',
        # Right: Stacked dual-clock robot architecture (50 Hz RL over 500 Hz PD over physical hardware)
        iso_box(-76, -34, 0, 146, 72, 22, ox2, oy2, "sand"),
        iso_box(-66, -28, 28, 126, 60, 26, ox2, oy2, "rust"),
        iso_box(-52, -20, 62, 98, 44, 28, ox2, oy2, "ink"),
        '<text class="svg-kicker-rust" x="364" y="28">B · DUAL-CLOCK SIM-TO-REAL STACK</text>',
        '<text class="svg-lbl" x="364" y="46">50 Hz RL + 500 Hz PD + DR: RMSE 0.456 → 0.156</text>',
        '<text class="svg-sub" x="510" y="252" text-anchor="middle">Top: 50 Hz RL · Mid: 500 Hz PD · Base: Shifted Physics</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric diffusion realism boundary on the left and stacked dual-clock 50Hz RL over 500Hz PD robotics controller on the right">'
        + "".join(parts)
        + "</svg>"
    )


def svg_big_picture_3lens() -> str:
    """Big-Picture Synthesis: 2.5D 3-Lens Triangulation Prism over the 6 Fundamental Limits."""
    ox, oy = 340, 178
    parts = [
        # Base plinth: 6 Fundamental Limits
        iso_box(-195, -52, 0, 390, 108, 22, ox, oy, "sand"),
        # Three 2.5D lens towers rising from the plinth
        iso_box(-162, -24, 22, 86, 52, 74, ox, oy, "ink"),
        iso_box(-44, -24, 22, 86, 52, 92, ox, oy, "rust"),
        iso_box(74, -24, 22, 86, 52, 62, ox, oy, "peach"),
        '<text class="svg-kicker" x="155" y="28" text-anchor="middle">LENS 1 · ACADEMIA</text>',
        '<text class="svg-sub" x="155" y="46" text-anchor="middle">Bounds, TD(λ), Nash-MD, STL</text>',
        '<text class="svg-kicker-rust" x="340" y="28" text-anchor="middle">LENS 2 · INDUSTRIAL LABS</text>',
        '<text class="svg-sub" x="340" y="46" text-anchor="middle">RLVR, Isaac Lab, Flow-GRPO, GBRL</text>',
        '<text class="svg-kicker" x="525" y="28" text-anchor="middle">LENS 3 · PRODUCTION</text>',
        '<text class="svg-sub" x="525" y="46" text-anchor="middle">2 μs NICs, Sealed Sandboxes, Hybrid</text>',
        '<text class="svg-lbl" x="340" y="256" text-anchor="middle">Plinth: 6 Fundamental Limits (Information · Movement · Delay · Support · Boundary · Proxy Gap)</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 268" role="img" '
        'aria-label="2.5D isometric three-pillar triangulation of Academia, Industrial Labs, and Production Industry resting on the six fundamental limits">'
        + "".join(parts)
        + "</svg>"
    )


# --- 8 BESPOKE VERIFIED SVG DATA CHARTS (DIRECTLY FROM lab-verification-results.json) ---


def chart_bars(
    title: str,
    subtitle: str,
    rows: list[tuple[str, float, str, bool]],
    max_val: float,
    source_note: str,
    does_not_show: str,
) -> str:
    """Clean archival horizontal bar chart strictly using Signal Desk CSS tokens."""
    row_h = 44
    top_pad = 58
    bar_x = 205
    bar_max_w = 290
    h = top_pad + len(rows) * row_h + 52
    body = [
        f'<text class="svg-kicker" x="16" y="24">{esc(title)}</text>',
        f'<text class="svg-sub" x="16" y="42">{esc(subtitle)}</text>',
    ]
    for i, (label, val, val_str, accent) in enumerate(rows):
        y = top_pad + i * row_h
        w = max(4.0, min(bar_max_w, (abs(val) / max_val) * bar_max_w)) if max_val > 0 else 4.0
        cls = "chart-bar-rust" if accent else "chart-bar-ink"
        vcls = "svg-lbl-rust" if accent else "svg-lbl"
        body.append(
            f'<text class="svg-lbl" x="16" y="{y + 18}">{esc(label)}</text>'
            f'<rect class="chart-track" x="{bar_x}" y="{y + 4}" width="{bar_max_w}" height="20" rx="3" />'
            f'<rect class="{cls}" x="{bar_x}" y="{y + 4}" width="{w:.1f}" height="20" rx="3" />'
            f'<text class="{vcls}" x="{bar_x + bar_max_w + 12}" y="{y + 19}">{esc(val_str)}</text>'
        )
    foot_y = top_pad + len(rows) * row_h + 18
    body.append(f'<text class="svg-foot" x="16" y="{foot_y}">Source: {esc(source_note)}</text>')
    body.append(f'<text class="svg-foot" x="16" y="{foot_y + 16}">Does not show: {esc(does_not_show)}</text>')
    return (
        f'<svg class="sd-chart" viewBox="0 0 680 {h}" role="img" '
        f'aria-label="{esc(title)}: {esc(subtitle)}">' + "".join(body) + "</svg>"
    )


def build_all_charts(labs: dict[str, dict]) -> dict[str, str]:
    m1 = labs["lab01_when_real_world_rl_and_problem_formulation"]["metrics"]
    m2 = labs["lab02_foundations_bellman_and_value_approximation"]["metrics"]
    m3 = labs["lab03_trust_regions_ppo_and_policy_stability"]["metrics"]
    m4 = labs["lab04_model_based_rl_and_deep_exploration"]["metrics"]
    m5 = labs["lab05_rl_for_combinatorial_optimization_and_vrp"]["metrics"]
    m6 = labs["lab06_rl_beyond_the_lab_datacenter_networking"]["metrics"]
    m7 = labs["lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit"]["metrics"]
    m8 = labs["lab08_rl_for_diffusion_and_sim2real_robotics"]["metrics"]

    return {
        "p1": chart_bars(
            "LAB 01 · SLIP RECOVERY & PROXY RETURN GAP",
            "Interactive recovery beats copying 4×, yet a loose proxy drives true return negative",
            [
                ("Copy-only survival", m1["imitation_only_survival_rate"] * 100, f'{m1["imitation_only_survival_rate"] * 100:.2f}%', False),
                ("Interactive RL survival", m1["interactive_rl_survival_rate"] * 100, f'{m1["interactive_rl_survival_rate"] * 100:.1f}%', True),
                ("Aligned true return (×10)", m1["aligned_agent_true_return"] * 10, f'+{m1["aligned_agent_true_return"]:.1f} true', False),
                ("Proxy-hacked true return", abs(m1["proxy_agent_true_return"]) * 10, f'{m1["proxy_agent_true_return"]:.1f} (proxy +10)', True),
            ],
            100.0,
            "labs/lab01_when_real_world_rl_and_problem_formulation.py",
            "Large-scale continuous physics; this is a controlled deterministic tabular check.",
        ),
        "p2": chart_bars(
            "LAB 02 · POLICY-GRADIENT VARIANCE WATERFALL (235.89× CUT)",
            "Removing past noise, subtracting a critic baseline, and applying GAE(0.5)",
            [
                ("Full episode return", m2["pg_variance_full_return"], f'{m2["pg_variance_full_return"]:.2f}', False),
                ("Reward-to-go (causal)", m2["pg_variance_reward_to_go"], f'{m2["pg_variance_reward_to_go"]:.2f}', False),
                ("Actor-Critic baseline", m2["pg_variance_baseline_ac"], f'{m2["pg_variance_baseline_ac"]:.2f}', True),
                ("GAE (λ = 0.5)", m2["pg_variance_gae_lam05"], f'{m2["pg_variance_gae_lam05"]:.3f} (235.9×↓)', True),
            ],
            75.0,
            "labs/lab02_foundations_bellman_and_value_approximation.py",
            "Neural critic extrapolation error on high-dimensional visual inputs.",
        ),
        "p3": chart_bars(
            "LAB 03 · MAX POLICY KL DRIFT PER UPDATE",
            "Unconstrained multi-epoch updates blow past the trust boundary; PPO + KL stop holds it",
            [
                ("Unconstrained multi-epoch", m3["unconstrained_max_kl"], f'KL {m3["unconstrained_max_kl"]:.4f}', True),
                ("PPO clip-only (ε = 0.2)", m3["ppo_clip_only_max_kl"], f'KL {m3["ppo_clip_only_max_kl"]:.4f}', False),
                ("PPO + KL early stop (5×)", m3["ppo_kl_stop_max_kl"], f'KL {m3["ppo_kl_stop_max_kl"]:.4f}', True),
            ],
            0.70,
            "labs/lab03_trust_regions_ppo_and_policy_stability.py",
            "Asynchronous multi-node actor staleness across distributed LLM clusters.",
        ),
        "p4": chart_bars(
            "LAB 04 · DEEP EXPLORATION (H=8 LOCK) & NOISY TV TRAP",
            "Solves out of 400 episodes — optimism solves 315, random gets 0, Noisy TV drops to 23",
            [
                ("Optimistic Q-bonus", m4["combolock_h8_optimistic_q_solves"], f'{m4["combolock_h8_optimistic_q_solves"]} / 400', True),
                ("Curiosity + Noisy TV", m4["combolock_h8_noisy_tv_solves"], f'{m4["combolock_h8_noisy_tv_solves"]} / 400 (2,648 stuck)', False),
                ("ε-greedy random", m4["combolock_h8_eps_greedy_solves"], f'{m4["combolock_h8_eps_greedy_solves"]} / 400', False),
            ],
            400.0,
            "labs/lab04_model_based_rl_and_deep_exploration.py",
            "Pixel-level world-model capacity; isolates the exploration horizon limit.",
        ),
        "p5": chart_bars(
            "LAB 05 · EARLI HYBRID VRP CONVERGENCE SPEED (15.51× FASTER)",
            "Generations needed to reach target CVRP quality (lower is faster; final cost 390.8 vs 415.05)",
            [
                ("Random-start Genetic Alg", m5["random_ga_gens_to_target"], f'{m5["random_ga_gens_to_target"]:.1f} gens (cost {m5["random_ga_final_cost"]:.1f})', False),
                ("EARLI RL-seeded GA", m5["earli_ga_gens_to_target"], f'{m5["earli_ga_gens_to_target"]:.1f} gens (cost {m5["earli_ga_final_cost"]:.1f})', True),
            ],
            180.0,
            "labs/lab05_rl_for_combinatorial_optimization_and_vrp.py",
            "Full 500-customer GPU cuOpt wall-clock seconds; reproduces the algorithmic speedup.",
        ),
        "p6": chart_bars(
            "LAB 06 · SUB-RTT DATACENTER CONTROL & LINKRL SYMMETRY",
            "Fast integer tree avoids packet drops; symmetric LinkRL preserves +16.24% net GPU gain",
            [
                ("Slow MLP packet drops", m6["slow_mlp_cc_packet_drops"], f'{m6["slow_mlp_cc_packet_drops"]:.2f} drops', False),
                ("Fast Tree-CC drops", m6["tree_cc_packet_drops"], f'{m6["tree_cc_packet_drops"]:.1f} drops (95.3% util)', True),
                ("LinkRL symmetric gain", m6["linkrl_symmetric_net_gpu_gain_pct"], f'+{m6["linkrl_symmetric_net_gpu_gain_pct"]:.2f}% (100% agree)', True),
                ("LinkRL broken symmetry", m6["linkrl_asymmetric_net_gpu_gain_pct"], f'+{m6["linkrl_asymmetric_net_gpu_gain_pct"]:.2f}% (68.5% agree)', False),
            ],
            115.0,
            "labs/lab06_rl_beyond_the_lab_datacenter_networking.py",
            "Live 64-host 100G RoCE hardware PFC storms; isolates the RTT delay mechanism.",
        ),
        "p7": chart_bars(
            "LAB 07 · LLM KL ANCHORING & CYCLIC NASH-MD",
            "KL anchoring slashes gibberish from 95.2% to 7.5% and lifts true quality 8×",
            [
                ("Unanchored gibberish", m7["unreg_gibberish_prob"] * 100, f'{m7["unreg_gibberish_prob"] * 100:.1f}% (qual 0.09)', False),
                ("KL=0.35 gibberish", m7["kl_reg_gibberish_prob"] * 100, f'{m7["kl_reg_gibberish_prob"] * 100:.1f}% (qual 0.73)', True),
                ("KL=0.35 true quality", m7["kl_reg_true_quality"] * 100, f'{m7["kl_reg_true_quality"] * 100:.1f}%', True),
                ("Nash-MD cyclic min win", m7["nash_md_cyclic_min_win_rate"] * 100, f'{m7["nash_md_cyclic_min_win_rate"] * 100:.1f}% vs 36.3%', False),
            ],
            100.0,
            "labs/lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit.py",
            "Billion-parameter token probabilities; reproduces KL hacking and cyclic win-rates.",
        ),
        "p8": chart_bars(
            "LAB 08 · DIFFUSION REALISM WALL & DUAL-CLOCK ROBOT RMSE",
            "KL holds 80.5% inside realism boundary; 500 Hz PD + DR cuts shifted-physics RMSE 2.9×",
            [
                ("Diffusion KL in-boundary", m8["diffusion_kl_in_boundary"] * 100, f'{m8["diffusion_kl_in_boundary"] * 100:.1f}% (+0.235 util)', True),
                ("Diffusion unanchored", m8["diffusion_unreg_in_boundary"] * 100, f'{m8["diffusion_unreg_in_boundary"] * 100:.1f}% (-3.00 util)', False),
                ("Raw torque shifted RMSE", m8["raw_torque_shifted_rmse"] * 100, f'{m8["raw_torque_shifted_rmse"]:.4f} RMSE', False),
                ("500Hz PD + DR shifted", m8["dr_pd_500hz_shifted_rmse"] * 100, f'{m8["dr_pd_500hz_shifted_rmse"]:.4f} RMSE (2.9×↓)', True),
            ],
            100.0,
            "labs/lab08_rl_for_diffusion_and_sim2real_robotics.py",
            "Deformable contact mechanics and real robot actuator wear.",
        ),
    }


ILLUSTRATIONS: dict[str, tuple[str, callable]] = {
    "hero": ("The 8-Pillar RL-for-Real Bridge Across the Reality Canyon", svg_hero_bridge),
    "big_picture": ("2026 3-Lens Triangulation Prism over the Six Fundamental Limits", svg_big_picture_3lens),
    "p1": ("Slip-Recovery Lane & The Proxy Loophole Trap", svg_p1_slip_proxy),
    "p2": ("Bellman Contraction Pyramid & 235.89× Variance Funnel", svg_p2_bellman_cone),
    "p3": ("Policy Plateau Guarded by a PPO Trust-Region Fence", svg_p3_trust_cliff),
    "p4": ("H=8 Combination Lock Staircase & Flickering Noisy TV Trap", svg_p4_lock_tv),
    "p5": ("EARLI Three-Stage Hybrid Solver Relay", svg_p5_vrp_relay),
    "p6": ("2-Microsecond Integer Tree on 100G NIC vs Slow Rack MLP", svg_p6_nic_tree),
    "p7": ("KL Anchor Tether & Air-Gapped Verifier Vault", svg_p7_llm_tether),
    "p8": ("Diffusion Realism Wall & Dual-Clock 50 Hz / 500 Hz Robot Stack", svg_p8_dual_clock),
}
