"""Seven bespoke, topic-specific Coffee & Cream 2.5D illustrations, architecture
diagrams, and analytical visuals for the NVIDIA RL for Real Whitepaper and
18-Slide Conference Keynote Deck.

Design standard:
  - 92%+ archival cream (--paper/--page), warm oat (--sand), roasted espresso (--ink)
  - Strictly ONE surgical rust (--rust) focal element per visual
  - 100% plain everyday English labels (zero acronyms, zero jargon)
  - Zero raw hex colors, zero inline styles, zero geometric text overlaps
"""

from __future__ import annotations

from rl_illustrations import iso_box


def svg_six_limits_map() -> str:
    """Slide 03 & Whitepaper Big Picture: Six Concrete Walls Surrounding a Live Decision Loop."""
    nodes = [
        (114, 72, "1. WRONG SCORE", "Easy score splits from real goal", True),
        (340, 72, "2. LATE FEEDBACK", "Results arrive many steps late", False),
        (566, 72, "3. REALITY WALL", "Outside valid moves or physics", False),
        (114, 212, "4. UNSEEN PATHS", "No data where learner never went", False),
        (340, 212, "5. CLOCK TIME", "Microseconds or 1-min deadlines", False),
        (566, 212, "6. HIDDEN STATE", "Sensors hide part of the world", False),
    ]
    cards = []
    for cx, cy, title, sub, is_rust in nodes:
        x = cx - 96
        y = cy - 30
        bcls = "ch-callout-box"
        tcls = "svg-kicker-rust" if is_rust else "svg-kicker"
        accent = f'<rect class="chart-bar-rust" x="{x}" y="{y}" width="192" height="4" rx="2" />' if is_rust else f'<rect class="chart-bar-ink" x="{x}" y="{y}" width="192" height="3" rx="1.5" />'
        cards.append(
            f'<rect class="{bcls}" x="{x}" y="{y}" width="192" height="58" rx="5" />'
            f'{accent}'
            f'<text class="{tcls}" x="{cx}" y="{y + 24}" text-anchor="middle">{title}</text>'
            f'<text class="svg-foot" x="{cx}" y="{y + 44}" text-anchor="middle">{sub}</text>'
        )
    return (
        '<svg class="sd-art" viewBox="0 0 680 278" role="img" '
        'aria-label="Architectural diagram of a live decision loop bounded by six concrete limits: wrong score, late feedback, reality wall, unseen paths, clock time, and hidden state">'
        '<text class="svg-kicker" x="18" y="22">SIX CONCRETE LIMITS AROUND EVERY LIVE DECISION LOOP</text>'
        # Spokes to center live loop
        '<line class="ch-dash-ink" x1="114" y1="100" x2="270" y2="140" />'
        '<line class="ch-dash-ink" x1="340" y1="100" x2="340" y2="122" />'
        '<line class="ch-dash-ink" x1="566" y1="100" x2="410" y2="140" />'
        '<line class="ch-dash-ink" x1="114" y1="182" x2="270" y2="144" />'
        '<line class="ch-dash-ink" x1="340" y1="182" x2="340" y2="162" />'
        '<line class="ch-dash-ink" x1="566" y1="182" x2="410" y2="144" />'
        # Center live loop pill
        '<rect class="ch-safe-band" x="236" y="122" width="208" height="40" rx="20" />'
        '<rect class="ch-callout-box" x="236" y="122" width="208" height="40" rx="20" />'
        '<text class="svg-lbl" x="340" y="146" text-anchor="middle">ACT → MEASURE → UPDATE LOOP</text>'
        + "".join(cards)
        + '<text class="svg-foot" x="340" y="264" text-anchor="middle">Every real breakdown in all 14 lectures lands on one of these six concrete walls.</text>'
        '</svg>'
    )


def svg_p2_bellman_flow() -> str:
    """Whitepaper Pillar 2 Unique Diagram: How One-Step Checks & Baseline Subtraction Cancel Noise."""
    return (
        '<svg class="sd-art" viewBox="0 0 680 248" role="img" '
        'aria-label="Diagram showing how dropping past points, subtracting the usual spot average, and checking one step ahead turns noisy 50-step scores into clean credit">'
        '<text class="svg-kicker" x="18" y="24">HOW DELAYED CREDIT BECOMES CLEAN (THREE EXACT STEPS)</text>'
        '<text class="svg-sub" x="18" y="42">Same learning direction on average, with 235.89× less random swing</text>'
        # Step 1: Drop past steps
        '<rect class="chart-bar-sand" x="20" y="68" width="138" height="62" rx="5" />'
        '<text class="svg-lbl" x="89" y="93" text-anchor="middle">Past Steps (1..9)</text>'
        '<text class="svg-foot" x="89" y="114" text-anchor="middle">Drop completely</text>'
        '<line class="ch-dash-ink" x1="158" y1="99" x2="184" y2="99" />'
        # Step 2: Current move focal card (single surgical rust top accent)
        '<rect class="ch-callout-box" x="184" y="66" width="154" height="66" rx="5" />'
        '<rect class="chart-bar-rust" x="184" y="66" width="154" height="5" rx="2" />'
        '<text class="svg-kicker-rust" x="261" y="92" text-anchor="middle">MOVE AT STEP 10</text>'
        '<text class="svg-foot" x="261" y="114" text-anchor="middle">Subtract usual average</text>'
        '<line class="ch-line-ink" x1="338" y1="99" x2="366" y2="99" />'
        # Step 3: Next step check
        '<rect class="ch-callout-box" x="366" y="68" width="138" height="62" rx="5" />'
        '<rect class="chart-bar-ink" x="366" y="68" width="138" height="3" rx="1.5" />'
        '<text class="svg-lbl" x="435" y="93" text-anchor="middle">Step 11 Check</text>'
        '<text class="svg-foot" x="435" y="114" text-anchor="middle">Points + estimate</text>'
        '<line class="ch-line-ink" x1="504" y1="99" x2="530" y2="99" />'
        # Step 4: Clean signal result card
        '<rect class="ch-callout-box" x="530" y="68" width="130" height="62" rx="5" />'
        '<rect class="chart-bar-ink" x="530" y="68" width="130" height="4" rx="2" />'
        '<text class="svg-kicker" x="595" y="93" text-anchor="middle">CLEAN SIGNAL</text>'
        '<text class="svg-foot" x="595" y="114" text-anchor="middle">Noise: 73.4 → 0.31</text>'
        # Bottom equation strip in pure plain English
        '<rect class="ch-callout-box" x="20" y="156" width="640" height="50" rx="5" />'
        '<text class="svg-lbl" x="340" y="177" text-anchor="middle">Move Credit  =  (Future points after Step 10)  −  (What Step 10 usually earns)</text>'
        '<text class="svg-foot" x="340" y="196" text-anchor="middle">Better than usual → raise odds · Worse → lower odds · Average direction stays exact</text>'
        '<text class="svg-foot" x="18" y="232">Source: Lectures 02 &amp; 03, labs/lab02 (verified) · Unique architectural diagram for Pillar 2.</text>'
        '</svg>'
    )


def svg_p5_hybrid_relay() -> str:
    """Whitepaper Pillar 5 Unique 2.5D Diagram: Learned Global Drafter -> Exact Local Swap Solver."""
    ox, oy = 340, 188
    parts = [
        # Base platform (y max = 278)
        iso_box(-150, -30, 0, 300, 60, 14, ox, oy, "sand"),
        # Stage 1: Learned Global Drafter (cream, y min = 59)
        iso_box(-132, -18, 14, 70, 36, 40, ox, oy, "paper"),
        # Stage 2: Handoff Seed (single surgical rust accent, y min = 121)
        iso_box(-34, -15, 14, 56, 30, 28, ox, oy, "rust"),
        # Stage 3: Exact Local Swap Solver (dark espresso, y min = 138)
        iso_box(50, -18, 14, 82, 36, 52, ox, oy, "ink"),
        '<text class="svg-kicker" x="118" y="22" text-anchor="middle">1. LEARNED ROUTE DRAFTER</text>',
        '<text class="svg-sub" x="118" y="40" text-anchor="middle">Sketches global stop clusters in ms</text>',
        '<text class="svg-kicker-rust" x="340" y="22" text-anchor="middle">2. ROUND-ZERO DRAFT</text>',
        '<text class="svg-sub" x="340" y="40" text-anchor="middle">Skips 163 slow blind rounds</text>',
        '<text class="svg-kicker" x="562" y="22" text-anchor="middle">3. EXACT LOCAL SOLVER</text>',
        '<text class="svg-sub" x="562" y="40" text-anchor="middle">Tests 1,000s of tight swaps/sec</text>',
        '<text class="svg-lbl" x="340" y="302" text-anchor="middle">Lab 05: 15.51× fewer search rounds (11.2 vs. 174.5) and shorter final distance (390.8 vs. 415.05)</text>',
        '<text class="svg-foot" x="340" y="320" text-anchor="middle">Source: Lecture 09 &amp; labs/lab05 (verified) · Unique hybrid-solver diagram for Pillar 5.</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 332" role="img" '
        'aria-label="2.5D three-stage diagram showing a learned global route drafter handing a round-zero draft to an exact local swap solver for a 15.51 times speedup">'
        + "".join(parts)
        + "</svg>"
    )


def svg_summary_sparkbars() -> str:
    """Slide 15 Bespoke Executive Visual: All 8 Verified Lab Wins on One Calm Coffee & Cream Strip."""
    items = [
        ("P1", "4.0×", "survival", False),
        ("P2", "236×", "less noise", True),
        ("P3", "25×", "max jump", False),
        ("P4", "315", "vs 0 runs", False),
        ("P5", "15.5×", "speedup", False),
        ("P6", "0.0", "0 drops", False),
        ("P7", "8.0×", "fluency", False),
        ("P8", "2.9×", "floor err", False),
    ]
    cells = []
    for i, (code, big, sub, is_rust) in enumerate(items):
        x = 14 + i * 100
        top_cls = "chart-bar-rust" if is_rust else "chart-bar-ink"
        val_cls = "svg-lbl-rust" if is_rust else "svg-lbl"
        cells.append(
            f'<rect class="ch-callout-box" x="{x}" y="10" width="92" height="68" rx="5" />'
            f'<rect class="{top_cls}" x="{x}" y="10" width="92" height="4" rx="2" />'
            f'<text class="svg-foot" x="{x + 46}" y="29" text-anchor="middle">{code}</text>'
            f'<text class="{val_cls}" x="{x + 46}" y="49" text-anchor="middle">{big}</text>'
            f'<text class="svg-foot" x="{x + 46}" y="68" text-anchor="middle">{sub}</text>'
        )
    return (
        '<svg class="sd-chart" viewBox="0 0 820 88" role="img" '
        'aria-label="Summary strip of all 8 verified CPU lab measurements from Pillar 1 through Pillar 8">'
        + "".join(cells)
        + "</svg>"
    )


def svg_preflight_pipeline() -> str:
    """Slide 16 & Whitepaper Checklist: Bespoke 6-Gate Sequential Engineering Flow."""
    steps = [
        ("1", "Need score?", "Skip if rules win", False),
        ("2", "Lock tests", "Outside folder", True),
        ("3", "Cap shift", "Early stop on", False),
        ("4", "Fit clock", "Match hardware", False),
        ("5", "Pair solver", "Draft + polish", False),
        ("6", "Split sim", "Real vs. sim", False),
    ]
    nodes = []
    for i, (num, title, sub, is_rust) in enumerate(steps):
        x = 16 + i * 134
        dot_cls = "ch-dot-rust" if is_rust else "ch-dot-ink"
        t_cls = "svg-lbl-rust" if is_rust else "svg-lbl"
        if i < len(steps) - 1:
            nodes.append(f'<line class="ch-line-ink" x1="{x + 118}" y1="70" x2="{x + 134}" y2="70" />')
        nodes.append(
            f'<rect class="ch-callout-box" x="{x}" y="38" width="118" height="66" rx="5" />'
            f'<circle class="{dot_cls}" cx="{x + 59}" cy="38" r="8" />'
            f'<text class="{t_cls}" x="{x + 59}" y="66" text-anchor="middle">{num}. {title}</text>'
            f'<text class="svg-foot" x="{x + 59}" y="88" text-anchor="middle">{sub}</text>'
        )
    return (
        '<svg class="sd-chart" viewBox="0 0 820 116" role="img" '
        'aria-label="Six sequential pre-flight engineering checks from confirming need through separating simulator and real hardware measurements">'
        '<text class="svg-kicker" x="16" y="18">SIX SEQUENTIAL PRE-FLIGHT GATES BEFORE LAUNCHING TRAINING</text>'
        + "".join(nodes)
        + "</svg>"
    )


def svg_frontier_horizon() -> str:
    """Slide 17 & Whitepaper Open Problems: Bespoke 2x2 Frontier Map (2026-2028)."""
    return (
        '<svg class="sd-art" viewBox="0 0 680 220" role="img" '
        'aria-label="Two-by-two map of the four unsolved problems for 2026 to 2028 across digital versus physical worlds and short versus long horizons">'
        '<text class="svg-kicker" x="18" y="18">2026–2028 OPEN FRONTIER MAP (WHERE TODAY\'S METHODS STOP)</text>'
        # Axes
        '<line class="ch-axis" x1="340" y1="48" x2="340" y2="192" />'
        '<line class="ch-axis" x1="76" y1="120" x2="604" y2="120" />'
        '<text class="svg-foot" x="340" y="40" text-anchor="middle">LONG HORIZON (100+ STEPS)</text>'
        '<text class="svg-foot" x="340" y="208" text-anchor="middle">FAST REAL-TIME LOOP (MILLISECONDS)</text>'
        '<text class="svg-foot" x="18" y="124">DIGITAL</text>'
        '<text class="svg-foot" x="664" y="124" text-anchor="end">PHYSICAL</text>'
        # 4 plotted frontier nodes (1 surgical rust focal node = Open-Ended Grading)
        '<circle class="ch-dot-rust" cx="195" cy="82" r="7" />'
        '<text class="svg-lbl-rust" x="195" y="66" text-anchor="middle">1. Open-Ended Grading</text>'
        '<text class="svg-foot" x="195" y="104" text-anchor="middle">Checks beyond math &amp; code</text>'
        '<circle class="ch-dot-ink" cx="485" cy="82" r="7" />'
        '<text class="svg-lbl" x="485" y="66" text-anchor="middle">2. 100-Turn Step Credit</text>'
        '<text class="svg-foot" x="485" y="104" text-anchor="middle">Credit early choices cleanly</text>'
        '<circle class="ch-dot-ink" cx="195" cy="158" r="7" />'
        '<text class="svg-lbl" x="195" y="142" text-anchor="middle">4. Zero-Outage Live Learning</text>'
        '<text class="svg-foot" x="195" y="180" text-anchor="middle">Safe updates on live cables</text>'
        '<circle class="ch-dot-sand" cx="485" cy="158" r="7" />'
        '<text class="svg-lbl" x="485" y="142" text-anchor="middle">3. Soft Cloth &amp; Touch</text>'
        '<text class="svg-foot" x="485" y="180" text-anchor="middle">Beyond rigid walking sims</text>'
        '</svg>'
    )


def svg_course_ecosystem() -> str:
    """Slide 18 Unique 2.5D Closing Architecture: Four Reproducible Layers on Pinned Evidence."""
    ox, oy = 340, 198
    parts = [
        # Foundation slab: 488 slides + 6 surveys + 8 CPU labs (y max = 295)
        iso_box(-150, -44, 0, 300, 88, 18, ox, oy, "ink"),
        # Layer 2: 8 Interactive Coffee & Cream Course Boards
        iso_box(-122, -35, 18, 244, 70, 20, ox, oy, "sand"),
        # Layer 3: Plain-English 2026 Whitepaper (cream)
        iso_box(-94, -26, 38, 188, 52, 20, ox, oy, "paper"),
        # Top Capstone: 18-Slide Conference Keynote (single surgical rust accent, y min = 76)
        iso_box(-66, -18, 58, 132, 36, 22, ox, oy, "rust"),
        '<text class="svg-kicker-rust" x="340" y="24" text-anchor="middle">18-SLIDE KEYNOTE DECK (16:9 + PDF)</text>',
        '<text class="svg-sub" x="340" y="42" text-anchor="middle">18 unique bespoke visuals · speaker script</text>',
        '<text class="svg-kicker" x="88" y="102" text-anchor="middle">PLAIN WHITEPAPER</text>',
        '<text class="svg-sub" x="88" y="120" text-anchor="middle">16 concepts · 0 analogies</text>',
        '<text class="svg-kicker" x="592" y="102" text-anchor="middle">8 COURSE BOARDS</text>',
        '<text class="svg-sub" x="592" y="120" text-anchor="middle">Interactive toys · 64 whys</text>',
        '<text class="svg-foot" x="340" y="320" text-anchor="middle">Foundation: 488 Verified Slides · 6 Frontier Surveys · 8 Reproducible CPU Labs (2 sec run)</text>',
    ]
    return (
        '<svg class="sd-art" viewBox="0 0 680 334" role="img" '
        'aria-label="2.5D four-layer stack showing the 18-slide keynote deck, plain-English whitepaper, and 8 interactive course boards built on 488 verified slides and 8 CPU labs">'
        + "".join(parts)
        + "</svg>"
    )
