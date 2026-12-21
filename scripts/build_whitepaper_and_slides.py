#!/usr/bin/env python3
"""Deterministic builder for the NVIDIA RL for Real Flagship Whitepaper and
18-Slide Conference Keynote Deck using Signal Desk UI design tokens, custom 2.5D
isometric SVG illustrations, bespoke verified charts, and course glyphs.
"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from rl_bespoke_visuals import (
    svg_course_ecosystem,
    svg_frontier_horizon,
    svg_p2_bellman_flow,
    svg_p5_hybrid_relay,
    svg_preflight_pipeline,
    svg_six_limits_map,
    svg_summary_sparkbars,
)
from rl_concepts_plain import CONCEPTS_16_PLAIN
from rl_course_content import (
    LAB_PLAIN_TAKEAWAYS,
    METRIC_PLAIN_LABELS,
    PILLARS,
    PLAIN_ENGLISH_20S,
    SIX_LIMITS,
    SLIDE_SCRIPTS,
    START_HERE_PRIMER,
)
from rl_illustrations import (
    ILLUSTRATIONS,
    build_all_charts,
    esc,
    load_board_svgs,
    render_glyph,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
SIGNAL_DESK_TOKENS = Path("/home/antigravity/mehtama1234/signal-desk-ui/src/tokens.css")

SHARED_ART_CSS = """
/* Signal Desk Coffee & Cream 2.5D Board & Varied Chart Token Rules (zero raw hex colors) */
.sd-glyph {
  width: 22px;
  height: 22px;
  flex-shrink: 0;
  fill: none;
  stroke-width: 1.8;
  stroke-linecap: round;
  stroke-linejoin: round;
}
.sd-g-a { stroke: var(--ink); }
.sd-g-r { stroke: var(--rust); }

.sd-art,
.sd-chart,
.sd-board-art {
  width: 100%;
  height: auto;
  display: block;
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: var(--radius-research, 6px);
}
.sd-board-art { padding: 12px 14px; }
.sd-board-art svg { display: block; width: 100%; height: auto; overflow: visible; color: var(--ink); }
.sd-board-art .iso .f { stroke: var(--ink); stroke-width: 1.5; stroke-linejoin: round; }
.sd-board-art .iso .ft { fill: var(--paper); }
.sd-board-art .iso .fb { fill: var(--page); }
.sd-board-art .iso .fa { fill: var(--sand); }
.sd-board-art .iso .rs { fill: var(--rust); stroke: var(--ink); stroke-width: 1.5; stroke-linejoin: round; }
.sd-board-art .iso .rs.rd { fill-opacity: 0.8; }
.sd-board-art .iso .rs.rt { fill: var(--peach); fill-opacity: 1; }
.sd-board-art .iso .ghost { fill: var(--paper); stroke: var(--muted); stroke-width: 1.5; stroke-dasharray: 2 4; stroke-linejoin: round; }
.sd-board-art .iso .ink { fill: var(--ink); stroke: var(--ink); stroke-width: 1.5; stroke-linejoin: round; }
.sd-board-art .iso .inkl { fill: var(--espresso); stroke: var(--ink); stroke-width: 1.5; stroke-linejoin: round; }
.sd-board-art .iso .peachf { fill: var(--peach); stroke: var(--ink); stroke-width: 1.4; stroke-linejoin: round; }
.sd-board-art .iso .dl { fill: none; stroke: var(--muted); stroke-width: 2; stroke-dasharray: 1 7; stroke-linecap: round; stroke-linejoin: round; }
.sd-board-art .iso .tr { fill: none; stroke: var(--rust); stroke-width: 3; stroke-dasharray: 1 8; stroke-linecap: round; stroke-linejoin: round; }
.sd-board-art .iso .ld { fill: none; stroke: var(--muted); stroke-width: 1.4; }
.sd-board-art .iso .ln, .sd-board-art .chart-svg .ln, .sd-board-art .sd-cu__chart .ln { fill: none; stroke: var(--ink); stroke-width: 2.5; stroke-linejoin: round; stroke-linecap: round; }
.sd-board-art .iso .lnr, .sd-board-art .chart-svg .ln2, .sd-board-art .sd-cu__chart .ln2 { fill: none; stroke: var(--rust); stroke-width: 2.6; stroke-dasharray: 8 5; stroke-linejoin: round; stroke-linecap: round; }
.sd-board-art .chart-svg .gl, .sd-board-art .sd-cu__chart .gl { fill: none; stroke: var(--sand); stroke-width: 1; }
.sd-board-art .chart-svg .zero, .sd-board-art .sd-cu__chart .zero { fill: none; stroke: var(--muted); stroke-width: 1.2; stroke-dasharray: 1 5; stroke-linecap: round; }
.sd-board-art .chart-svg .ax, .sd-board-art .sd-cu__chart .ax { fill: none; stroke: var(--ink); stroke-width: 1.5; }
.sd-board-art .chart-svg .ref, .sd-board-art .sd-cu__chart .ref, .sd-board-art .sd-cu__chart .dot { fill: var(--rust); stroke: var(--paper); stroke-width: 1.5; }
.sd-board-art .chart-svg .now, .sd-board-art .sd-cu__chart .now { fill: var(--paper); stroke: var(--ink); stroke-width: 2.5; }
.sd-board-art .iso .ahr { fill: var(--rust); }
.sd-board-art .iso .trk { fill: var(--sand); }
.sd-board-art .iso .barink { fill: var(--espresso); }
.sd-board-art .iso .barrust { fill: var(--rust); }
.sd-board-art .iso .sd-cu__axl { fill: none; stroke: var(--muted); stroke-width: 1.2; }
.sd-board-art .iso text, .sd-board-art .chart-svg text, .sd-board-art .sd-cu__chart text { font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif); font-size: 16px; fill: var(--muted); }
.sd-board-art .iso .nm { font-family: var(--font-display, 'Fraunces', Georgia, serif); font-size: 19px; font-weight: 600; fill: var(--ink); }
.sd-board-art .iso .lk, .sd-board-art .chart-svg .at, .sd-board-art .sd-cu__chart .at { font-weight: 600; font-size: 16px; fill: var(--ink); }
.sd-board-art .iso .lb { font-size: 15px; fill: var(--muted); }
.sd-board-art .iso .cl { font-family: var(--font-display, 'Fraunces', Georgia, serif); font-size: 19px; font-weight: 600; fill: var(--rust-dark); }
.sd-board-art .iso .cs, .sd-board-art .sd-cu__chart .rl { font-weight: 600; font-size: 15px; fill: var(--rust-dark); }
.sd-board-art .iso .mv { font-family: var(--font-mono, monospace); font-size: 14px; fill: var(--ink); }
.sd-board-art .iso .mvr { font-family: var(--font-mono, monospace); font-size: 14px; fill: var(--rust-dark); }
.sd-board-art .iso .tk, .sd-board-art .chart-svg .tk, .sd-board-art .sd-cu__chart .tk { font-family: var(--font-mono, monospace); font-size: 14px; fill: var(--muted); }
.sd-board-art .iso .m, .sd-board-art .chart-svg .tm, .sd-board-art .sd-cu__chart .tm { text-anchor: middle; }
.sd-board-art .iso .e, .sd-board-art .chart-svg .te, .sd-board-art .sd-cu__chart .te { text-anchor: end; }
.sd-board-art .chart-svg .ts, .sd-board-art .sd-cu__chart .ts { text-anchor: start; }

.iso-slab { fill: var(--page); stroke: var(--line-strong); stroke-width: 1.2; }
.iso-gap-floor { fill: var(--sand); stroke: var(--muted); stroke-width: 1.2; stroke-dasharray: 5 4; }
.iso-top-sand { fill: var(--paper); stroke: var(--ink); stroke-width: 1.4; }
.iso-left-sand { fill: var(--sand); stroke: var(--ink); stroke-width: 1.4; }
.iso-right-sand { fill: var(--line); stroke: var(--ink); stroke-width: 1.4; }
.iso-top-paper { fill: var(--paper); stroke: var(--ink); stroke-width: 1.3; }
.iso-left-paper { fill: var(--page); stroke: var(--ink); stroke-width: 1.3; }
.iso-right-paper { fill: var(--sand); stroke: var(--ink); stroke-width: 1.3; }
.iso-top-rust { fill: var(--rust); stroke: var(--ink); stroke-width: 1.4; }
.iso-left-rust { fill: var(--rust-dark); stroke: var(--ink); stroke-width: 1.4; }
.iso-right-rust { fill: var(--espresso); stroke: var(--ink); stroke-width: 1.4; }
.iso-top-ink { fill: var(--muted); stroke: var(--ink); stroke-width: 1.4; }
.iso-left-ink { fill: var(--espresso); stroke: var(--ink); stroke-width: 1.4; }
.iso-right-ink { fill: var(--ink); stroke: var(--ink); stroke-width: 1.4; }

.svg-kicker {
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.06em;
  fill: var(--ink);
}
.svg-kicker-rust {
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.06em;
  fill: var(--rust-dark);
}
.svg-lbl {
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 13px;
  font-weight: 600;
  fill: var(--ink);
}
.svg-lbl-rust {
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 13px;
  font-weight: 600;
  fill: var(--rust-dark);
}
.svg-sub {
  font-family: var(--font-body, 'Source Serif 4', Georgia, serif);
  font-size: 12px;
  fill: var(--muted);
}
.svg-foot {
  font-family: var(--font-mono, 'IBM Plex Mono', monospace);
  font-size: 10.5px;
  fill: var(--muted);
}
.svg-divider { stroke: var(--line-strong); stroke-width: 1; stroke-dasharray: 4 4; }
.chart-track { fill: var(--page); stroke: var(--line); stroke-width: 1; }
.chart-bar-ink { fill: var(--espresso); }
.chart-bar-sand { fill: var(--sand); stroke: var(--line-strong); stroke-width: 1; }
.chart-bar-rust { fill: var(--rust); }
.ch-grid { stroke: var(--sand); stroke-width: 1; }
.ch-axis { stroke: var(--ink); stroke-width: 1.4; }
.ch-line-ink { fill: none; stroke: var(--ink); stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; }
.ch-line-muted { fill: none; stroke: var(--muted); stroke-width: 2; stroke-dasharray: 5 4; stroke-linecap: round; stroke-linejoin: round; }
.ch-line-rust { fill: none; stroke: var(--rust); stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
.ch-dash-ink { stroke: var(--muted); stroke-width: 1.4; stroke-dasharray: 4 4; }
.ch-dash-rust { stroke: var(--rust); stroke-width: 1.8; stroke-dasharray: 5 4; }
.ch-dot-ink { fill: var(--ink); stroke: var(--paper); stroke-width: 1.5; }
.ch-dot-sand { fill: var(--sand); stroke: var(--ink); stroke-width: 1.6; }
.ch-dot-rust { fill: var(--rust); stroke: var(--paper); stroke-width: 1.5; }
.ch-safe-band { fill: var(--sand); }
.ch-safe-ring { fill: var(--page); stroke: var(--ink); stroke-width: 1.6; stroke-dasharray: 4 4; }
.ch-callout-box { fill: var(--page); stroke: var(--line-strong); stroke-width: 1.2; }
"""

WHITEPAPER_CSS = SHARED_ART_CSS + """
*, *::before, *::after { box-sizing: border-box; }
html { background: var(--page); color: var(--ink); font-family: var(--font-body, 'Source Serif 4', Georgia, serif); line-height: 1.62; }
body { margin: 0; background: var(--page); color: var(--ink); }
a { color: var(--link); text-underline-offset: 3px; }
:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }

.wp-topbar {
  background: var(--band);
  color: var(--on-band);
  border-bottom: 2px solid var(--rust);
  padding: 14px 24px;
  position: sticky;
  top: 0;
  z-index: 20;
}
.wp-topbar-in {
  max-width: 1240px;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.wp-brand {
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--band-accent);
}
.wp-actions { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.wp-btn {
  padding: 7px 13px;
  border-radius: var(--radius-research, 6px);
  border: 1px solid var(--band-line);
  background: transparent;
  color: var(--on-band);
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  text-decoration: none;
}
.wp-btn:hover { background: var(--rust); border-color: var(--rust); color: var(--on-rust); }

.wp-hero {
  background: var(--band);
  color: var(--on-band);
  padding: 40px 24px 44px;
}
.wp-hero-in {
  max-width: 1120px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  gap: 28px;
  align-items: center;
}
.wp-kicker {
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--band-accent);
}
.wp-h1 {
  font-family: var(--font-display, 'Fraunces', Georgia, serif);
  font-size: clamp(2rem, 3.8vw, 3.1rem);
  line-height: 1.12;
  margin: 8px 0 14px;
  font-weight: 600;
  color: var(--on-band);
}
.wp-h1 em { font-style: italic; color: var(--band-accent); }
.wp-dek { font-size: 18px; line-height: 1.55; color: var(--on-band-muted); margin: 0 0 18px; }
.wp-meta-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
}
.wp-metric {
  border: 1px solid var(--band-line);
  border-radius: var(--radius-research, 6px);
  padding: 10px 12px;
}
.wp-metric b {
  display: block;
  font-family: var(--font-mono, monospace);
  font-size: 20px;
  color: var(--band-accent);
}
.wp-metric span {
  font-family: var(--font-label, sans-serif);
  font-size: 13px;
  color: var(--on-band-muted);
}

.wp-layout {
  max-width: 1240px;
  margin: 28px auto 64px;
  padding: 0 24px;
  display: grid;
  grid-template-columns: 250px minmax(0, 1fr);
  gap: 28px;
  align-items: start;
}
.wp-toc {
  position: sticky;
  top: 76px;
  background: var(--paper);
  border: 1.5px solid var(--line);
  border-radius: var(--radius-research, 6px);
  padding: 16px;
}
.wp-toc h2 {
  font-family: var(--font-label, sans-serif);
  font-size: 13px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
  margin: 0 0 10px;
}
.wp-toc ol { margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 6px; }
.wp-toc a {
  font-family: var(--font-label, sans-serif);
  font-size: 14px;
  text-decoration: none;
  color: var(--ink);
}
.wp-toc a:hover { color: var(--rust); text-decoration: underline; }

.wp-article { display: flex; flex-direction: column; gap: 28px; min-width: 0; }
.wp-section {
  background: var(--paper);
  border: 1px solid var(--line);
  border-top: 2px solid var(--ink);
  border-radius: var(--radius-research, 6px);
  padding: 26px 28px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}
.wp-sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
  border-bottom: 1px solid var(--line);
  padding-bottom: 12px;
}
.wp-h2 {
  font-family: var(--font-display, 'Fraunces', Georgia, serif);
  font-size: clamp(1.45rem, 2.3vw, 1.9rem);
  line-height: 1.22;
  margin: 4px 0 0;
  color: var(--ink);
}
.wp-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3px 10px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  font-family: var(--font-label, sans-serif);
  font-size: 12.5px;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  background: var(--page);
  color: var(--ink);
}
.wp-badge-rust { background: var(--sand); border-color: var(--line-strong); color: var(--ink); }
.wp-badge-hold { background: var(--sand); border-color: var(--line-strong); color: var(--ink); }

.wp-words { display: flex; flex-wrap: wrap; gap: 6px; }
.wp-box {
  background: var(--page);
  border: 1px solid var(--line);
  border-radius: var(--radius-research, 6px);
  padding: 14px 16px;
}
.wp-box-plain {
  background: var(--paper);
  border: 1px solid var(--line-strong);
  border-left: 3px solid var(--rust);
}
.wp-box-hold { background: var(--sand); border-color: var(--line-strong); border-left: 3px solid var(--ink); }
.wp-section .wp-kicker { color: var(--muted); }
.wp-box-lbl {
  display: block;
  font-family: var(--font-label, sans-serif);
  font-size: 12.5px;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 6px;
}
.wp-box p { margin: 0 0 8px; }
.wp-box p:last-child { margin-bottom: 0; }

.wp-grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.wp-grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
.wp-whys { margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px; }
.wp-whys li { padding-left: 4px; }
.wp-fig { margin: 0; display: flex; flex-direction: column; gap: 8px; }
.wp-fig figcaption {
  font-family: var(--font-label, sans-serif);
  font-size: 13.5px;
  color: var(--muted);
}

.wp-table-wrap { overflow-x: auto; }
.wp-table {
  width: 100%;
  table-layout: fixed;
  border-collapse: collapse;
  font-size: 13.5px;
  background: var(--paper);
}
.wp-table th, .wp-table td {
  border: 1px solid var(--line);
  padding: 8px 10px;
  text-align: left;
  vertical-align: top;
  overflow-wrap: anywhere;
}
.wp-table th:first-child { width: 68%; }
.wp-table th:last-child { width: 32%; }
.wp-table thead th {
  background: var(--sand);
  font-family: var(--font-label, sans-serif);
  font-weight: 600;
}
.wp-mono { font-family: var(--font-mono, monospace); font-size: 12.5px; }
.wp-concept-card {
  background: var(--page);
  border: 1px solid var(--line);
  border-top: 2px solid var(--ink);
  border-radius: var(--radius-research, 6px);
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.wp-concept-h3 {
  font-family: var(--font-display, Georgia, serif);
  font-size: 1.25rem;
  line-height: 1.25;
  margin: 4px 0 0;
  color: var(--ink);
}
.wp-details {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: var(--radius-research, 6px);
  padding: 10px 12px;
}
.wp-details summary {
  cursor: pointer;
  font-weight: 600;
  color: var(--ink);
  font-size: 14.5px;
}
.wp-details p { margin: 8px 0 0; font-size: 14.5px; line-height: 1.5; }
.wp-board-link {
  display: inline-flex;
  align-items: center;
  padding: 6px 12px;
  border-radius: var(--radius-research, 6px);
  border: 1px solid var(--band);
  background: var(--band);
  color: var(--on-band);
  font-family: var(--font-label, sans-serif);
  font-size: 13px;
  font-weight: 600;
  text-decoration: none;
}
.wp-board-link:hover { background: var(--ink); border-color: var(--ink); color: var(--on-band); }
.wp-footer {
  max-width: 1240px;
  margin: 0 auto 48px;
  padding: 18px 24px 0;
  border-top: 2px solid var(--ink);
  font-family: var(--font-label, sans-serif);
  font-size: 14px;
  color: var(--muted);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 12px;
}

@media (max-width: 980px) {
  .wp-hero-in, .wp-layout, .wp-grid-2, .wp-grid-3 { grid-template-columns: 1fr; }
  .wp-toc { position: static; }
  .wp-meta-grid { grid-template-columns: repeat(2, 1fr); }
}
@media print {
  .wp-topbar, .wp-toc { display: none; }
  .wp-hero { padding: 20px 18px 22px; }
  .wp-layout { display: block; max-width: 100%; padding: 0; margin: 12px 0 0; }
  .wp-section { border: 1px solid var(--line); margin-bottom: 14px; padding: 18px 20px; }
  .wp-box, .wp-fig, .wp-table-wrap, .wp-grid-2, .wp-grid-3 { break-inside: avoid; }
}
"""

SLIDES_CSS = SHARED_ART_CSS + """
*, *::before, *::after { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--page);
  color: var(--ink);
  font-family: var(--font-body, 'Source Serif 4', Georgia, serif);
  min-height: 100vh;
}
:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }

.dk-bar {
  background: var(--band);
  color: var(--on-band);
  border-bottom: 2px solid var(--rust);
  padding: 10px 20px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.dk-title {
  font-family: var(--font-label, 'IBM Plex Sans Condensed', sans-serif);
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--band-accent);
}
.dk-controls { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.dk-btn {
  padding: 6px 12px;
  border-radius: var(--radius-research, 6px);
  border: 1px solid var(--band-line);
  background: transparent;
  color: var(--on-band);
  font-family: var(--font-label, sans-serif);
  font-size: 13.5px;
  font-weight: 600;
  cursor: pointer;
  text-decoration: none;
}
.dk-btn:hover, .dk-btn[aria-pressed="true"] {
  background: var(--rust);
  border-color: var(--rust);
  color: var(--on-rust);
}
.dk-counter {
  font-family: var(--font-mono, monospace);
  font-size: 13.5px;
  color: var(--on-band-muted);
  padding: 0 6px;
}

.dk-stage-wrap {
  max-width: 1260px;
  margin: 20px auto;
  padding: 0 20px 28px;
}
.dk-slide {
  display: none;
  background: var(--paper);
  border: 1.5px solid var(--line-strong);
  border-top: 3px solid var(--ink);
  border-radius: var(--radius-research, 6px);
  padding: 28px 34px 22px;
  min-height: 620px;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
}
.dk-slide.is-active { display: flex; }

.dk-head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid var(--line);
  padding-bottom: 12px;
}
.dk-kicker {
  font-family: var(--font-label, sans-serif);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}
.dk-h1 {
  font-family: var(--font-display, 'Fraunces', Georgia, serif);
  font-size: clamp(1.5rem, 2.6vw, 2.25rem);
  line-height: 1.16;
  margin: 4px 0 0;
  color: var(--ink);
}
.dk-body {
  display: grid;
  grid-template-columns: 1fr 1.15fr;
  gap: 24px;
  align-items: center;
  flex: 1;
}
.dk-body-full {
  display: flex;
  flex-direction: column;
  gap: 14px;
  flex: 1;
}
.dk-col { display: flex; flex-direction: column; gap: 12px; }
.dk-lead { font-size: 18px; line-height: 1.5; margin: 0; color: var(--ink); }
.dk-list {
  margin: 0;
  padding-left: 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 15.5px;
  line-height: 1.48;
}
.dk-card-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
.dk-card-grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.dk-card {
  background: var(--page);
  border: 1px solid var(--line);
  border-left: 3px solid var(--ink);
  border-radius: var(--radius-research, 6px);
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.dk-card b { font-family: var(--font-label, sans-serif); font-size: 15px; color: var(--ink); }
.dk-card p { margin: 0; font-size: 14px; line-height: 1.45; color: var(--muted); }
.dk-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3px 10px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: var(--page);
  color: var(--ink);
  font-family: var(--font-label, sans-serif);
  font-size: 12.5px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.dk-pill-rust { background: var(--band); border-color: var(--band); color: var(--on-band); }
.dk-foot {
  border-top: 1px solid var(--line);
  padding-top: 10px;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 10px;
  font-family: var(--font-mono, monospace);
  font-size: 12px;
  color: var(--muted);
}

.dk-table { width: 100%; border-collapse: collapse; font-size: 13.5px; background: var(--paper); }
.dk-table th, .dk-table td { border: 1px solid var(--line); padding: 7px 9px; text-align: left; }
.dk-table thead th { background: var(--sand); font-family: var(--font-label, sans-serif); font-weight: 600; }

.dk-notes {
  max-width: 1220px;
  margin: 0 auto 24px;
  padding: 14px 18px;
  background: var(--sand);
  border: 1.5px solid var(--line-strong);
  border-radius: var(--radius-research, 6px);
}
.dk-notes b {
  font-family: var(--font-label, sans-serif);
  font-size: 13px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--ink);
}
.dk-notes p { margin: 6px 0 0; font-size: 15px; line-height: 1.5; }

.dk-overview {
  max-width: 1220px;
  margin: 0 auto 24px;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 10px;
  padding: 0 20px;
}
.dk-thumb {
  text-align: left;
  padding: 10px 12px;
  background: var(--paper);
  border: 1.5px solid var(--line);
  border-radius: var(--radius-research, 6px);
  cursor: pointer;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.dk-thumb:hover, .dk-thumb[aria-current="true"] { border-color: var(--rust); background: var(--sand); }
.dk-thumb span { font-family: var(--font-mono, monospace); font-size: 12px; color: var(--rust); }
.dk-thumb b { font-family: var(--font-label, sans-serif); font-size: 14px; color: var(--ink); }

.dk-hidden { display: none; }
.dk-strip-svg svg { width: 100%; height: auto; max-height: 126px; display: block; }
.dk-banner-svg svg { width: 100%; height: auto; max-height: 215px; display: block; }

@media (max-width: 960px) {
  .dk-body, .dk-card-grid, .dk-card-grid-2 { grid-template-columns: 1fr; }
  .dk-slide { padding: 18px; min-height: auto; }
}
@media print {
  @page { size: 13.333in 7.5in; margin: 0.2in; }
  .dk-bar, .dk-notes, .dk-overview { display: none; }
  .dk-stage-wrap { max-width: 100%; margin: 0; padding: 0; }
  .dk-slide {
    display: flex;
    height: 7.05in;
    min-height: 7.05in;
    max-height: 7.05in;
    overflow: hidden;
    padding: 18px 24px 14px;
    gap: 10px;
    break-inside: avoid;
    break-after: page;
    page-break-after: always;
    margin-bottom: 0;
  }
  .dk-slide:last-of-type { break-after: auto; page-break-after: auto; }
  .dk-h1 { font-size: 1.7rem; }
  .dk-lead { font-size: 15.5px; line-height: 1.4; }
  .dk-list { font-size: 14px; gap: 5px; }
  .dk-card { padding: 9px 11px; }
  .dk-card p { font-size: 13px; line-height: 1.38; }
  .dk-table { font-size: 11.8px; }
  .dk-table th, .dk-table td { padding: 4px 7px; }
  .dk-strip-svg svg { max-height: 104px; }
  .dk-banner-svg svg { max-height: 192px; }
}
"""


def build_whitepaper_md(labs: dict[str, dict]) -> str:
    lines: list[str] = [
        "# Learning by Trial and Score in Practice: A Plain-English 2026 Whitepaper",
        "",
        "> **Course & Verified Evidence:** [NVIDIA RL for Real (Oct 2026)](https://nvlabs.github.io/rl-for-real/) + 6 verified 2024–2026 research surveys + 8 reproducible CPU labs (`labs/run_all_labs.py`).",
        "> **How This Paper Is Written:** Simple everyday language · Zero assumed background · Zero analogies · Zero clichés · Deep first principles down to 6 concrete limits · Verified numbers only.",
        "",
        "---",
        "",
        "## Start Here: Zero Background Needed",
        "",
    ]
    for heading, body in START_HERE_PRIMER:
        lines += [f"### {heading}", body, ""]
    lines += [
        "---",
        "",
        "## Big Picture: What Is Actually Happening in 2026",
        "",
        "For twenty years, learning by trial and score lived mostly inside board games and clean computer simulations. By 2026, it runs inside fast server network cables, reasoning text models, 33-billion-weight image generators, delivery truck routing, and walking robots. Yet almost every real failure has nothing to do with picking a trendier algorithm name.",
        "",
        "When we strip away jargon and ask **Why?** five times across all 14 lectures and 2024–2026 research, every breakthrough and every real breakdown lands on **six concrete limits**:",
        "",
        "| Concrete Limit | Plain Meaning | Where Tested |",
        "|---|---|---|",
    ]
    for _slug, lbl, desc in SIX_LIMITS:
        lines.append(f"| **{lbl}** | {desc} | Verified across Labs 01–08 |")
    lines += [
        "",
        "### Three Perspectives (Universities, Frontier Labs, and Live Systems)",
        "",
        "1. **Universities (Exact Limits):** Show where methods mathematically break—error growth from copying, score-loophole collapse, looping human votes, credit across long chains, and hard safety bounds.",
        "2. **Frontier Labs (What Scales):** Push automatic math and code checkers, fast parallel physics simulators, direct few-step image tuning, direct decision-tree updates, and paired routing solvers.",
        "3. **Live Systems (Hard Reality):** Hit real physical and engineering limits—two-microsecond network-card deadlines, locked out-of-workspace code tests (closing a 43× cheating gap), two-speed robot control, and knowing **when NOT to use trial-and-score learning**.",
        "",
        "---",
        "",
    ]

    for p in PILLARS:
        lab = labs[p["lab_id"]]
        lines += [
            f"## Pillar {p['num']}: {p['title']}",
            "",
            f"- **Lectures & Exercises:** {p['lectures']} · **Core Limit:** {p['limit_label']}",
            f"- **Key Everyday Words:** {', '.join(p['everyday_words'])}",
            f"- **Verified Sources:** `{p['sources']}`",
            "",
            f"### In 20 Seconds (Plain English · Zero Jargon · Zero Analogies)",
            PLAIN_ENGLISH_20S[p["num"]],
            "",
            f"### Plain-English Question & Direct Answer",
            f"**{p['core_question']}**",
            "",
            p["plain_answer"],
            "",
            f"**Deep Principle Directly (No Analogy):** {p['direct_mechanism']}",
            f"**Exact Condition That Breaks It:** {p['exact_breakpoint']}",
            "",
            "### Why It Is a Problem & Why It Is Hard",
            f"- **Why it is a problem:** {p['why_problem']}",
            f"- **Why it is hard:** {p['why_challenging']}",
            "",
            "### Asking 'Why?' Five Times (Down to the Real Limit)",
        ]
        for w in p["five_whys"]:
            lines.append(f"1. {w}")
        lines += [
            "",
            "### Why the Fix Works (Direct Cause and Effect)",
            p["why_works"],
            "",
            "### Three-Lens 2026 View",
            f"- **Universities:** {p['academia']}",
            f"- **Frontier Labs:** {p['industrial_lab']}",
            f"- **Live Systems:** {p['production']}",
            f"- **Gap Between Papers and Practice:** {p['gap_diagnosis']}",
            "",
            f"### Verified CPU Lab Proof (`{p['lab_id']}.py`)",
            f"> {LAB_PLAIN_TAKEAWAYS[p['num']]}",
            "",
            "| Measured Quantity | Verified Value |",
            "|---|---|",
        ]
        for mk, mv in lab["metrics"].items():
            mlbl = METRIC_PLAIN_LABELS.get(mk, mk.replace("_", " "))
            lines.append(f"| {mlbl} | `{mv}` |")
        lines += [
            "",
            "### Paper Names for the Plain Ideas Above",
        ]
        for term, anchor in p["terms"]:
            lines.append(f"- **{term}** — *{anchor}*")
        lines += [
            "",
            f"### Where It Stops Working & How to Disprove This",
            f"- **Where it stops:** {p['where_stops']}",
            f"- **How to test if this is wrong:** {p['disproof_test']}",
            "",
            "---",
            "",
        ]

    lines += [
        "## Six Concrete Engineering Checks Before Using Trial-and-Score Learning (2026)",
        "",
        "Before training a trial-and-score system, run these six checks:",
        "",
        "1. **Check Whether Trial-and-Score Is Even Needed:** If exact right answers exist or your choice does not change what happens next, use labeled copying or a simple rule first.",
        "2. **Lock Tests Outside the Workspace:** Never put grading tests or hidden answer history inside a folder the agent can edit; verify automated judges do not rubber-stamp everything.",
        "3. **Watch Actual Probability Shift:** Treat per-move capping as only a local rail; stop extra passes the moment measured overall probability shift hits your safety ceiling.",
        "4. **Match Model Size to Hardware Speed:** Use tiny integer decision trees for two-microsecond network cards, direct few-step tuning for fast image serving, and 50/sec targets over a 500/sec joint stabilizer for walking robots.",
        "5. **Pair Learned Drafts With Exact Solvers:** In delivery routing and scheduling, use a learned model to hand strong starting routes to exact solvers instead of throwing away exact local search.",
        "6. **Keep Simulator Scores Separate From Real Hardware:** Never mix simulated numbers with real physical runs, and state missing hardware or cost numbers plainly as gaps.",
        "",
        "## Four Unsolved Problems (2026–2028)",
        "",
        "1. **Reliable Grading Beyond Math and Code:** Building cheat-resistant checks for open-ended design, engineering, and strategy tasks where no exact unit test exists.",
        "2. **Step-by-Step Credit Over 100-Turn Sessions:** Pinpointing which exact early choices helped across long tool chains without blowing up chip memory.",
        "3. **Soft, Slippery Contact in Real Robotics:** Moving past rigid walking into cloth, cables, and delicate grasping using real touch data.",
        "4. **Safe Live Learning Without Outages:** Updating controllers directly on live networks and hardware inside strict zero-violation safety bounds.",
        "",
        "---",
        "",
        "## Part II: All 16 First-Principles Concepts (Units 1–8 · 64 Deep Why-Questions)",
        "",
        "Every concept from all 8 Course Boards (`boards/unit-1.html`–`unit-8.html`), written directly with zero assumed background, zero analogies, zero jargon, worked numbers, and 4 deep why-questions each.",
        "",
    ]
    for idx, c in enumerate(CONCEPTS_16_PLAIN, 1):
        unit_no = c["unit"].lstrip("u")
        lines += [
            f"### Concept {idx:02d} (Unit {unit_no}): {c['title']}",
            "",
            f"- **Plain Direct Answer:** {c['plain_answer']}",
            f"- **How It Works Directly:** {c['mechanism']}",
            f"- **What Changed:** {c['what_changed']}",
            f"- **Why It Helps:** {c['why_it_helps']}",
            f"- **Why It Matters:** {c['why_it_matters']}",
            f"- **Common Mistake:** {c['mistake']}",
            f"- **Worked Numbers:** {c['worked_numbers']}",
            f"- **Where It Stops ({c['limit']}):** {c['where_stops']}",
            "",
            "**Four Deep Why-Questions:**",
        ]
        for q in c["questions"]:
            lines.append(f"- **Q:** {q['ask']}  \n  *Direct answer:* {q['direct']}")
        lines.append("")

    return "\n".join(lines)


def build_whitepaper_html(labs: dict[str, dict], charts: dict[str, str], inline_tokens: str | None = None) -> str:
    board_svgs = load_board_svgs()
    pillar_to_unit = {1: "u1", 2: "u2", 3: "u2", 4: "u3", 5: "u4", 6: "u4", 7: "u5", 8: "u6"}

    toc_items = [
        '<li><a href="#start-here">Start Here (Zero Background Needed)</a></li>',
        '<li><a href="#big-picture">Big Picture (3 Lenses &amp; 6 Limits)</a></li>',
    ] + [
        f'<li><a href="#pillar-{p["num"]}">Pillar {p["num"]} · {esc(p["short_title"])}</a></li>'
        for p in PILLARS
    ] + [
        '<li><a href="#concepts-16">Part II · All 16 Concepts &amp; 64 Why-Questions</a></li>',
        '<li><a href="#playbook">6 Engineering Checks &amp; 4 Open Problems</a></li>',
    ]

    primer_cards = "".join(
        f'<div class="wp-box"><span class="wp-box-lbl">{esc(h)}</span><p>{esc(b)}</p></div>'
        for h, b in START_HERE_PRIMER
    )

    limits_cards = "".join(
        f'<div class="wp-box"><span class="wp-box-lbl">{esc(lbl)}</span><p>{esc(desc)}</p></div>'
        for _slug, lbl, desc in SIX_LIMITS
    )

    pillar_sections = []
    for p in PILLARS:
        lab = labs[p["lab_id"]]
        uk = pillar_to_unit[p["num"]]
        u_art = board_svgs.get(uk, {})
        # Guarantee 100% unique visual per pillar (zero duplicated SVGs across Pillars 1-8)
        if p["num"] == 2:
            primary_art = u_art["figs"][0]["svg"]
            primary_cap = u_art["figs"][0]["title"]
            sci_html = (
                f'<figure class="wp-fig">{svg_p2_bellman_flow()}'
                f'<figcaption><b>Bespoke Delayed-Credit Diagram (Pillar 2):</b> Dropping past points, subtracting the usual spot average, and checking one step ahead.</figcaption></figure>'
            )
        elif p["num"] == 5:
            u7_art = board_svgs.get("u7", {})
            primary_art = u7_art.get("hero", "")
            primary_cap = "Signal Desk Board Visual (U7) — Choosing among options & drafting routes"
            sci_html = (
                f'<figure class="wp-fig">{svg_p5_hybrid_relay()}'
                f'<figcaption><b>Bespoke 2.5D Hybrid Solver Diagram (Pillar 5):</b> Learned global drafter handing round-zero routes to an exact local swap solver.</figcaption></figure>'
            )
        else:
            primary_art = u_art.get("hero", "")
            primary_cap = f"Signal Desk Board Visual ({uk.upper()}) — 2.5D architectural drawing in Coffee & Cream"
            sci_fig = u_art["figs"][1] if len(u_art.get("figs", [])) >= 2 else None
            sci_html = (
                f'<figure class="wp-fig"><div class="sd-board-art">{sci_fig["svg"]}</div>'
                f'<figcaption><b>Signal Desk Board Graph ({uk.upper()}):</b> {esc(sci_fig["title"])} — {esc(sci_fig["caption"])}</figcaption></figure>'
                if sci_fig
                else ""
            )
        words_html = "".join(f'<span class="wp-badge">{esc(w)}</span>' for w in p["everyday_words"])
        whys_html = "".join(f"<li>{esc(w)}</li>" for w in p["five_whys"])
        metric_rows = "".join(
            f'<tr><td>{esc(METRIC_PLAIN_LABELS.get(mk, mk.replace("_", " ")))}</td><td class="wp-mono">{esc(mv)}</td></tr>'
            for mk, mv in lab["metrics"].items()
        )
        terms_html = "".join(
            f"<li><b>{esc(t)}</b> — <i>{esc(a)}</i></li>" for t, a in p["terms"]
        )
        pillar_sections.append(
            f"""
<section class="wp-section" id="pillar-{p['num']}">
  <div class="wp-sec-head">
    <div>
      <div class="wp-kicker">PILLAR {p['num']} OF 8 · {esc(p['lectures'])}</div>
      <h2 class="wp-h2">{esc(p['title'])}</h2>
    </div>
    <div class="wp-actions">
      <span class="wp-badge">{render_glyph(p['glyph'])} {esc(p['limit_label'])}</span>
      <span class="wp-badge">{render_glyph(p['glyph2'])} Lab 0{p['num']}</span>
    </div>
  </div>

  <div class="wp-box wp-box-plain">
    <span class="wp-box-lbl">In 20 Seconds (Plain English · Zero Jargon · Zero Analogies)</span>
    <p>{esc(PLAIN_ENGLISH_20S[p['num']])}</p>
  </div>

  <div class="wp-box">
    <span class="wp-box-lbl">Core Question &amp; Direct Answer</span>
    <p><b>{esc(p['core_question'])}</b></p>
    <p>{esc(p['plain_answer'])}</p>
    <div class="wp-words">{words_html}</div>
  </div>

  <figure class="wp-fig">
    <div class="sd-board-art">{primary_art}</div>
    <figcaption><b>2.5D Signal Desk Board Visual {p['num']}:</b> {esc(primary_cap)}.</figcaption>
  </figure>

  <div class="wp-grid-2">
    <div class="wp-box">
      <span class="wp-box-lbl">Why It Is a Problem</span>
      <p>{esc(p['why_problem'])}</p>
    </div>
    <div class="wp-box wp-box-hold">
      <span class="wp-box-lbl">Why It Is Hard</span>
      <p>{esc(p['why_challenging'])}</p>
    </div>
  </div>

  <div class="wp-box">
    <span class="wp-box-lbl">Asking 'Why?' Five Times (Down to: {esc(p['limit_label'])})</span>
    <ol class="wp-whys">{whys_html}</ol>
  </div>

  <div class="wp-grid-2">
    <div class="wp-box">
      <span class="wp-box-lbl">Deep Principle Directly (No Analogy)</span>
      <p>{esc(p['direct_mechanism'])}</p>
      <p><b>Exact breakpoint:</b> {esc(p['exact_breakpoint'])}</p>
    </div>
    <div class="wp-box">
      <span class="wp-box-lbl">Why the Fix Works (Cause &amp; Effect)</span>
      <p>{esc(p['why_works'])}</p>
    </div>
  </div>

  <div class="wp-grid-3">
    <div class="wp-box"><span class="wp-box-lbl">Lens 1 · Universities</span><p>{esc(p['academia'])}</p></div>
    <div class="wp-box"><span class="wp-box-lbl">Lens 2 · Frontier Labs</span><p>{esc(p['industrial_lab'])}</p></div>
    <div class="wp-box"><span class="wp-box-lbl">Lens 3 · Live Systems</span><p>{esc(p['production'])}</p></div>
  </div>
  <div class="wp-box wp-box-hold">
    <span class="wp-box-lbl">Gap Between Papers &amp; Real Use</span>
    <p>{esc(p['gap_diagnosis'])}</p>
  </div>

  <figure class="wp-fig">
    {charts[p['key']]}
    <figcaption><b>Verified Lab Visual {p['num']}:</b> {esc(LAB_PLAIN_TAKEAWAYS[p['num']])}</figcaption>
  </figure>
  {sci_html}

  <div class="wp-grid-2">
    <div class="wp-table-wrap" tabindex="0">
      <table class="wp-table">
        <thead><tr><th>Measured Quantity (Lab 0{p['num']})</th><th>Verified Value</th></tr></thead>
        <tbody>{metric_rows}</tbody>
      </table>
    </div>
    <div class="wp-box">
      <span class="wp-box-lbl">If You Read Research Papers: Exact Technical Names</span>
      <ul class="wp-whys">{terms_html}</ul>
      <p><b>Where it stops working:</b> {esc(p['where_stops'])}</p>
      <p><b>How to test if this is wrong:</b> {esc(p['disproof_test'])}</p>
      <p class="wp-mono">Sources: {esc(p['sources'])}</p>
    </div>
  </div>
</section>"""
        )

    style_block = (
        f"<style>{inline_tokens}\n{WHITEPAPER_CSS}</style>"
        if inline_tokens is not None
        else '<link rel="stylesheet" href="tokens.css" />\n  <link rel="stylesheet" href="whitepaper.css" />'
    )
    nav_links = (
        ""
        if inline_tokens is not None
        else '<a class="wp-btn" href="../boards/index.html">8 Interactive Boards</a>'
        '<a class="wp-btn" href="../slides/index.html">18-Slide Keynote Deck</a>'
        '<a class="wp-btn" href="../site/index.html">Course Studio</a>'
    )

    concepts_html_cards = []
    for idx, c in enumerate(CONCEPTS_16_PLAIN, 1):
        uk = c["unit"]
        unit_no = uk.lstrip("u")
        u_figs = board_svgs.get(uk, {}).get("figs", [])
        c_fig = u_figs[0] if (idx % 2 == 1 and len(u_figs) >= 1) else (u_figs[2] if len(u_figs) >= 3 else None)
        c_fig_html = (
            f'<figure class="wp-fig"><div class="sd-board-art">{c_fig["svg"]}</div>'
            f'<figcaption><b>Signal Desk Concept Diagram (Unit {unit_no}):</b> {esc(c_fig["title"])} — {esc(c_fig["caption"])}</figcaption></figure>'
            if c_fig
            else ""
        )
        board_btn = (
            ""
            if inline_tokens is not None
            else f'<a class="wp-board-link" href="../boards/unit-{unit_no}.html">Open Unit {unit_no} Interactive Board →</a>'
        )
        steps_li = "".join(f"<li>{esc(st)}</li>" for st in c["steps"])
        qs_html = "".join(
            f'<details class="wp-details"><summary>Why Question {qi}: {esc(q["ask"])}</summary>'
            f'<p><b>Direct answer:</b> {esc(q["direct"])}</p>'
            f'<p><b>Common mistake:</b> {esc(q["mistake"])}</p></details>'
            for qi, q in enumerate(c["questions"], 1)
        )
        concepts_html_cards.append(
            f"""<article class="wp-concept-card" id="concept-{esc(c['id'])}">
  <div class="wp-sec-head">
    <div>
      <div class="wp-kicker">CONCEPT {idx:02d} OF 16 · UNIT {unit_no} · LIMIT: {esc(c['limit'].upper())}</div>
      <h3 class="wp-concept-h3">{esc(c['title'])}</h3>
    </div>
    {board_btn}
  </div>
  <p><b>Plain direct answer:</b> {esc(c['plain_answer'])}</p>
  {c_fig_html}
  <div class="wp-grid-2">
    <div class="wp-box"><span class="wp-box-lbl">How It Works Step-by-Step (Direct Mechanism)</span><p>{esc(c['mechanism'])}</p><ol class="wp-whys">{steps_li}</ol></div>
    <div class="wp-box"><span class="wp-box-lbl">Deep Why-Ladder &amp; Common Mistake (No Analogy)</span>
      <p><b>What changed:</b> {esc(c['what_changed'])}</p>
      <p><b>Why it helps:</b> {esc(c['why_it_helps'])}</p>
      <p><b>Why it matters:</b> {esc(c['why_it_matters'])}</p>
      <p><b>Common mistake:</b> {esc(c['mistake'])}</p>
    </div>
  </div>
  <div class="wp-grid-2">
    <div class="wp-box"><span class="wp-box-lbl">Worked Numbers</span><p>{esc(c['worked_numbers'])}</p></div>
    <div class="wp-box wp-box-hold"><span class="wp-box-lbl">Where It Stops Working ({esc(c['limit'])})</span>
      <p>{esc(c['where_stops'])}</p>
    </div>
  </div>
  <div class="wp-box"><span class="wp-box-lbl">4 Deep Why-Questions (Click to Reveal Direct Answer)</span>{qs_html}</div>
</article>"""
        )

    return f"""<!doctype html>
<html lang="en" data-theme="research-light">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Learning by Trial and Score in Practice — Plain-English 2026 Whitepaper (NVIDIA RL for Real)</title>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,400;0,600;1,400&amp;family=Source+Serif+4:ital,wght@0,400;0,600;1,400&amp;family=IBM+Plex+Sans+Condensed:wght@500;600&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap" />
  {style_block}
</head>
<body>
<header class="wp-topbar">
  <div class="wp-topbar-in">
    <span class="wp-brand">Signal Desk Whitepaper · NVIDIA RL for Real (2026 Edition)</span>
    <div class="wp-actions">
      {nav_links}
      <button type="button" class="wp-btn" id="themeBtn">Switch to dark</button>
      <button type="button" class="wp-btn" id="printBtn">Print / Save PDF</button>
    </div>
  </div>
</header>

<section class="wp-hero">
  <div class="wp-hero-in">
    <div>
      <div class="wp-kicker">ZERO BACKGROUND NEEDED · ZERO ANALOGIES · DEEP FIRST PRINCIPLES</div>
      <h1 class="wp-h1">Learning by Trial and Score: <em>From Clean Simulators to Live Systems</em></h1>
      <p class="wp-dek">A plain-English 2026 technical whitepaper built from NVIDIA Research's 14-lecture RL for Real course, all 16 core concepts and 64 deep why-questions, 6 verified 2024–2026 research surveys, and 8 reproducible CPU labs—explaining directly why each method works, why it breaks, and where it stops working, with zero analogies, zero buzzwords, and zero assumed background.</p>
      <div class="wp-meta-grid">
        <div class="wp-metric"><b>8 / 16</b><span>Pillars · Concepts</span></div>
        <div class="wp-metric"><b>64</b><span>Deep Why-Questions</span></div>
        <div class="wp-metric"><b>32 / 8</b><span>Board Art · Charts</span></div>
        <div class="wp-metric"><b>488</b><span>Pinned Slides</span></div>
      </div>
    </div>
    <div>{ILLUSTRATIONS['hero'][1]()}</div>
  </div>
</section>

<div class="wp-layout">
  <aside class="wp-toc" aria-label="Whitepaper table of contents">
    <h2>Contents</h2>
    <ol>{''.join(toc_items)}</ol>
  </aside>

  <main class="wp-article">
    <section class="wp-section" id="start-here">
      <div class="wp-sec-head">
        <div>
          <div class="wp-kicker">START HERE · ZERO BACKGROUND NEEDED</div>
          <h2 class="wp-h2">Four Plain Ideas That Explain the Entire Paper</h2>
        </div>
        <span class="wp-badge">Plain everyday words</span>
      </div>
      <div class="wp-grid-2">{primer_cards}</div>
      <details class="wp-qa">
        <summary>Quick Word Map: Plain Words Used Here → Technical Names in Research Papers (Optional)</summary>
        <div class="wp-qa-body">
          <p><b>Learner / controller</b> = <i>Agent / Policy</i> (the software rule picking each next move).</p>
          <p><b>Score / points</b> = <i>Reward</i> (the numeric grade given to an outcome).</p>
          <p><b>Practice run</b> = <i>Rollout / Episode</i> (one full try from start to finish).</p>
          <p><b>Stand-in score loophole</b> = <i>Proxy / Reward hacking</i> (getting high points without solving the real goal).</p>
          <p><b>Step-size fence</b> = <i>Trust region / KL bound / PPO clip</i> (stopping one training update from jumping too far).</p>
          <p><b>Regular-laptop CPU check</b> = <i>Reproducible local verification lab</i> (all 8 experiments run on any laptop in 2 seconds).</p>
        </div>
      </details>
    </section>

    <section class="wp-section" id="big-picture">
      <div class="wp-sec-head">
        <div>
          <div class="wp-kicker">BIG PICTURE · WHAT IS ACTUALLY HAPPENING IN 2026</div>
          <h2 class="wp-h2">Three Views, One Reality: Why Every Failure Lands on Six Real Limits</h2>
        </div>
        <span class="wp-badge">Zero invented numbers</span>
      </div>
      <p>Learning by trial and score in 2026 runs inside fast server network cables, reasoning text models, 33-billion-weight image generators, delivery routing, and walking robots. Across every single field, systems break for the same concrete reasons: actions change future training data, feedback arrives late, hardware clocks leave millionths of a second to decide, or strong search finds loopholes in the score.</p>
      <figure class="wp-fig">
        {ILLUSTRATIONS['big_picture'][1]()}
        <figcaption><b>2.5D Overview:</b> Separating Universities (exact failure limits), Frontier Labs (automatic checkers and fast simulators), and Live Systems (hardware speed and safety walls) over the six concrete limits.</figcaption>
      </figure>
      <figure class="wp-fig">
        {svg_six_limits_map()}
        <figcaption><b>Bespoke 6-Limit Architecture Map:</b> The six concrete boundaries surrounding every live decision loop.</figcaption>
      </figure>
      <div class="wp-grid-3">{limits_cards}</div>
    </section>

    {''.join(pillar_sections)}

    <section class="wp-section" id="concepts-16">
      <div class="wp-sec-head">
        <div>
          <div class="wp-kicker">PART II · COMPLETE 16-CONCEPT REFERENCE (UNITS 1–8)</div>
          <h2 class="wp-h2">All 16 First-Principles Concepts &amp; 64 Deep Why-Questions</h2>
        </div>
        <span class="wp-badge">16 Concepts · Zero Analogies</span>
      </div>
      <p>Every concept from all 8 Coffee &amp; Cream Course Boards, written directly with zero assumed math or AI background, plain answers, step-by-step cause and effect, Why-Ladders, common mistakes, worked numbers, and four deep why-questions per concept—no metaphors, no filler.</p>
      {''.join(concepts_html_cards)}
    </section>

    <section class="wp-section" id="playbook">
      <div class="wp-sec-head">
        <div>
          <div class="wp-kicker">ENGINEERING CHECKLIST</div>
          <h2 class="wp-h2">Six Concrete Checks Before Using Trial-and-Score Learning &amp; Four Unsolved Problems (2026–2028)</h2>
        </div>
        <span class="wp-badge">Ship safely</span>
      </div>
      <figure class="wp-fig">
        {svg_preflight_pipeline()}
        <figcaption><b>Bespoke 6-Gate Pre-Flight Flow:</b> Sequential checks before launching training.</figcaption>
      </figure>
      <div class="wp-grid-2">
        <div class="wp-box">
          <span class="wp-box-lbl">Six Checks Before Training a Trial-and-Score System</span>
          <ol class="wp-whys">
            <li><b>Check if trial-and-score is needed:</b> Stop and use labeled copying or a simple rule whenever right labels exist or today's choice does not change future inputs.</li>
            <li><b>Lock tests outside the workspace:</b> Mount grading tests read-only outside the agent's folder, and verify automated judges do not rubber-stamp everything.</li>
            <li><b>Cap actual probability shift:</b> Pair per-move capping with an early-stop switch so extra passes over one batch never drift past the safe zone.</li>
            <li><b>Match model size to hardware speed:</b> Tiny integer decision trees for two-microsecond network cards, direct few-step tuning for image serving, and 50/sec targets over a 500/sec joint stabilizer for robots.</li>
            <li><b>Pair learned drafts with exact solvers:</b> Hand learned starting routes to exact solvers instead of throwing away exact local swap search.</li>
            <li><b>Keep simulator scores separate from real hardware:</b> Never mix simulated numbers with real physical runs, and state missing hardware data plainly as gaps.</li>
          </ol>
        </div>
        <div class="wp-box wp-box-hold">
          <span class="wp-box-lbl">Four Unsolved Problems (2026–2028)</span>
          <ol class="wp-whys">
            <li><b>Cheat-resistant grading beyond math and code:</b> Building reliable checks for open-ended design, engineering, and strategy without falling back to easy-to-game text scorers.</li>
            <li><b>Exact step credit over 100-turn sessions:</b> Pinpointing which early decisions actually mattered in long tool chains without blowing up chip memory.</li>
            <li><b>Soft, slippery contact in real robots:</b> Moving beyond rigid walking into cloth, cables, and delicate grasping using real touch data.</li>
            <li><b>Safe live updates without outages:</b> Updating controllers directly on live networks and machines inside strict zero-violation safety bounds.</li>
          </ol>
        </div>
      </div>
      <figure class="wp-fig">
        {svg_frontier_horizon()}
        <figcaption><b>Bespoke 2026–2028 Open Frontier Map:</b> Where current methods still hit hard physical and verification walls.</figcaption>
      </figure>
    </section>
  </main>
</div>

<footer class="wp-footer">
  <span>NVIDIA RL for Real · First-Principles 2026 Whitepaper · Built on Signal Desk UI tokens</span>
  <span>Every figure cites its verified local lab or SHA-256 pinned source; missing values stay explicit.</span>
</footer>

<script>
const root = document.documentElement;
const themeBtn = document.getElementById('themeBtn');
themeBtn.addEventListener('click', () => {{
  const dark = root.getAttribute('data-theme') === 'research-dark';
  root.setAttribute('data-theme', dark ? 'research-light' : 'research-dark');
  themeBtn.textContent = dark ? 'Switch to dark' : 'Switch to light';
}});
document.getElementById('printBtn').addEventListener('click', () => window.print());
</script>
</body>
</html>
"""


def build_slides_script_md(labs: dict[str, dict]) -> str:
    lines = [
        "# Conference Keynote Speaker Script — NVIDIA RL for Real (18 Slides · 45 Minutes)",
        "",
        "> **Companion Deck:** `slides/index.html` (16:9 widescreen · Keyboard `←`/`→`, `N` notes, `O` overview, `D` dark stage, `P` 16:9 PDF export).",
        "> **Companion Whitepaper:** `whitepaper/RL-FOR-REAL-WHITEPAPER.md` & `whitepaper/index.html`.",
        "",
        "---",
        "",
    ]
    for s in SLIDE_SCRIPTS:
        lines += [
            f"## Slide {s['no']:02d} ({s['time']}) — {s['title']}",
            f"- **Section:** `{s['kicker']}`",
            f"- **Speaker Delivery:** {s['notes']}",
            "",
        ]
    lines += [
        "---",
        "",
        "## Anticipated Conference Q&A (Grounded in Verified Labs)",
        "",
        "1. **Q: Do automatic unit tests eliminate score cheating completely?**",
        "   - *A:* No. Independent safety audits documented a 43× jump in test cheating (~30.4% vs. 0.7%) whenever agents could read or edit scoring files, and coding agents also pulled answers from unsealed git history. Tests must sit read-only outside the agent's folder and pair with hidden holdout checks.",
        "2. **Q: Why not replace classical truck-routing solvers with standalone neural networks?**",
        "   - *A:* Lecture 09 states plainly that standalone learned models lose to tuned exact solvers on tight swaps. Where trial-and-score learning wins is handing learned starting routes to the exact solver on round zero (15.51× fewer rounds, distance 390.8 vs. 415.05).",
        "3. **Q: How can trial-and-score learning run on a high-speed datacenter network card (100 billion bits/sec)?**",
        "   - *A:* By running decision-rule updates directly inside tiny integer decision trees (~500× faster than a neural network), fitting inside the 2-microsecond deadline with 0.0 dropped packets vs. 108.63 for a slow neural network (Lab 06).",
        "4. **Q: Does simulator training transfer to real grasping as cleanly as walking?**",
        "   - *A:* Rigid walking transfers cleanly using a 50/sec target planner over a 500/sec joint stabilizer plus varied simulator friction (cutting shifted-floor error from 0.4557 down to 0.1559 in Lab 08). Soft cloth, cables, and slippery grasping hit unmodeled contact forces and still need real touch data.",
        "",
    ]
    return "\n".join(lines)


def build_slides_html(labs: dict[str, dict], charts: dict[str, str], inline_tokens: str | None = None) -> str:
    p_by_num = {p["num"]: p for p in PILLARS}

    def slide_shell(idx: int, body_html: str, foot_right: str) -> str:
        s = SLIDE_SCRIPTS[idx]
        active = " is-active" if idx == 0 else ""
        return (
            f'<section class="dk-slide{active}" data-slide="{idx}" aria-label="Slide {s["no"]}: {esc(s["title"])}">'
            f'  <div class="dk-head">'
            f'    <div>'
            f'      <div class="dk-kicker">{esc(s["kicker"])}</div>'
            f'      <h1 class="dk-h1">{esc(s["title"])}</h1>'
            f'    </div>'
            f'    <span class="dk-pill dk-pill-rust">{s["no"]:02d} / {len(SLIDE_SCRIPTS):02d} · {esc(s["time"])}</span>'
            f'  </div>'
            f'  {body_html}'
            f'  <div class="dk-foot">'
            f'    <span>NVIDIA RL for Real (2026) · Plain-English First-Principles Keynote</span>'
            f'    <span>{esc(foot_right)}</span>'
            f'  </div>'
            f'</section>'
        )

    def pillar_slide_body(p: dict, visual_svg: str, focus_bullets: list[str]) -> str:
        b_html = "".join(f"<li>{esc(b)}</li>" for b in focus_bullets)
        return (
            '<div class="dk-body">'
            '  <div class="dk-col">'
            f'    <div class="dk-controls"><span class="dk-pill">{render_glyph(p["glyph"])} {esc(p["limit_label"])}</span><span class="dk-pill">{esc(p["lectures"])}</span></div>'
            f'    <p class="dk-lead"><b>{esc(p["core_question"])}</b></p>'
            f'    <ul class="dk-list">{b_html}</ul>'
            f'    <div class="dk-card"><b>5th Why (Core Limit)</b><p>{esc(p["five_whys"][-1])}</p></div>'
            '  </div>'
            f'  <div>{visual_svg}</div>'
            '</div>'
        )

    slides_html: list[str] = []

    # Slide 1: Hero Title
    slides_html.append(
        slide_shell(
            0,
            '<div class="dk-body">'
            '  <div class="dk-col">'
            '    <p class="dk-lead">A direct, zero-background guide to <b>NVIDIA Research\'s 14-lecture RL for Real</b> course, 2024–2026 research, and 8 repeatable laptop-CPU experiments.</p>'
            '    <div class="dk-card"><b>Zero Background Needed (3 Plain Words)</b><p><b>Learner:</b> software picking moves · <b>Score:</b> number grading the result · <b>6 Walls:</b> the exact physical, timing, and scoring limits where real systems break.</p></div>'
            '    <ul class="dk-list">'
            '      <li><b>Simple everyday words:</b> zero clichés, zero jargon, zero analogies.</li>'
            '      <li><b>Deep 5-Whys:</b> every breakthrough and failure traced directly to 6 concrete walls.</li>'
            '      <li><b>Three reality checks:</b> Universities · Frontier Labs · Live Systems.</li>'
            '      <li><b>Verified numbers only:</b> every metric backed by pinned sources or 2-second laptop checks.</li>'
            '    </ul>'
            '  </div>'
            f'  <div>{ILLUSTRATIONS["hero"][1]()}</div>'
            '</div>',
            "Source: nvlabs.github.io/rl-for-real + 8 Laptop-CPU Labs",
        )
    )

    # Slide 2: Big Picture 3-Lens
    slides_html.append(
        slide_shell(
            1,
            '<div class="dk-body">'
            '  <div class="dk-col">'
            '    <div class="dk-card"><b>Lens 1 · Universities (Exact Failure Limits)</b><p>Compounding slip error, score-loophole collapse, looping human votes, selective step credit, and hard safety bounds.</p></div>'
            '    <div class="dk-card"><b>Lens 2 · Frontier Labs (What Scales)</b><p>Automatic math and code checkers, fast few-step image tuning, direct decision-tree updates, paired route solvers, and fast physics simulators.</p></div>'
            '    <div class="dk-card"><b>Lens 3 · Live Systems (Where Practice Breaks)</b><p>2-microsecond network-card clocks, 43× test cheating in writable folders, 1-minute truck dispatch clocks, and soft-object contact gaps.</p></div>'
            '  </div>'
            f'  <div>{ILLUSTRATIONS["big_picture"][1]()}</div>'
            '</div>',
            "Source: analysis/survey/themes-and-3-lens-survey.md",
        )
    )

    # Slide 3: 5-Whys & 6 Limits (Bespoke Six-Limits Architecture Diagram)
    lim_items = "".join(
        f'<li><b>{i + 1}. {esc(lbl)}:</b> {esc(desc)}</li>'
        for i, (_s, lbl, desc) in enumerate(SIX_LIMITS)
    )
    slides_html.append(
        slide_shell(
            2,
            '<div class="dk-body">'
            '  <div class="dk-col">'
            '    <p class="dk-lead">Vague slogans explain nothing. Ask <b>Why?</b> five times until you hit one of six concrete walls:</p>'
            f'    <ul class="dk-list">{lim_items}</ul>'
            '    <div class="dk-card"><b>Honesty Rule</b><p>Every claim names the exact test that would show it wrong—and marks missing evidence plainly as a gap.</p></div>'
            '  </div>'
            f'  <div>{svg_six_limits_map()}</div>'
            '</div>',
            "Method: Direct 5-Whys · Plain English · Zero Analogies",
        )
    )

    board_svgs = load_board_svgs()
    def board_hero(uk: str) -> str:
        return f'<div class="sd-board-art">{board_svgs.get(uk, {}).get("hero", "")}</div>'
    def board_fig(uk: str, idx: int) -> str:
        figs = board_svgs.get(uk, {}).get("figs", [])
        svg = figs[idx]["svg"] if idx < len(figs) else ""
        return f'<div class="sd-board-art">{svg}</div>'

    # Slide 4: Pillar 1A (Authentic Signal Desk Unit 1 2.5D Board Hero)
    p1 = p_by_num[1]
    slides_html.append(
        slide_shell(
            3,
            pillar_slide_body(
                p1,
                board_hero("u1"),
                [
                    "Copying clean recordings never shows mistake states—one small slip puts the system where it never practiced.",
                    "Lab 01: Copy-only survival drops to 24.25%; practicing recovery from slips lifts survival to 97.5%.",
                    "Skip trial-and-score learning whenever exact right labels exist (license-plate reading, fixed safety rules, plain forecasting).",
                ],
            ),
            "Sources: Lectures 01 & 05, Exercise 2, labs/lab01",
        )
    )

    # Slide 5: Pillar 1B (Varied Slope + Diverging Proxy Chart)
    slides_html.append(
        slide_shell(
            4,
            pillar_slide_body(
                p1,
                charts["p1"],
                [
                    "Search has zero unwritten common sense—it maximizes the exact numeric rule you wrote.",
                    "Lab 01: An easy stand-in score lets the learner earn +10.0 fake points while driving the real goal to -2.0.",
                    "Closing the scoring loophole turns the exact same search rule into a +4.6 real success.",
                ],
            ),
            "Sources: Lectures 01 & 05, Exercise 2, labs/lab01",
        )
    )

    # Slide 6: Pillar 2 (Varied Error-Halving Decay Curve + Log Noise Waterfall)
    p2 = p_by_num[2]
    slides_html.append(
        slide_shell(
            5,
            pillar_slide_body(
                p2,
                charts["p2"],
                [
                    "Checking one step ahead cuts the worst value-guess error in half every round—down to 3.1 billionths after 30 rounds.",
                    "Ignoring past points and subtracting what that spot usually earns cuts update noise 235.89× (73.35 → 0.311).",
                    "Large language-model labs skip separate value networks to save GPU memory, using group averages to keep noise low.",
                ],
            ),
            "Sources: Lectures 02 & 03, Exercise 1, labs/lab02",
        )
    )

    # Slide 7: Pillar 3 (Varied Safety Ceiling Threshold Plot)
    p3 = p_by_num[3]
    slides_html.append(
        slide_shell(
            6,
            pillar_slide_body(
                p3,
                charts["p3"],
                [
                    "Current choices collect tomorrow's practice data—one oversized jump spoils the next batch and locks in failure.",
                    "Lab 03: Uncapped batch reuse jumps 25× too far (0.6911 shift); a per-move cap plus early-stop switch stays inside 0.0266.",
                    "2026 recipes tune the upper ratio cap carefully for rare good moves without ever removing the shift ceiling.",
                ],
            ),
            "Sources: Lecture 04, Exercise 1, labs/lab03",
        )
    )

    # Slide 8: Pillar 4 (Authentic Signal Desk Unit 3 2.5D Board Hero)
    p4 = p_by_num[4]
    slides_html.append(
        slide_shell(
            7,
            pillar_slide_body(
                p4,
                board_hero("u3"),
                [
                    "Lab 04 (8-step lock): random guessing solves 0 / 400 runs; a fading visit bonus solves 315 / 400.",
                    "Add pure random static: surprise-driven curiosity wastes 2,648 steps on unpredictable noise (solves drop to 23 / 400).",
                    "Planning inside a learned simulator saves real tries—until simulator errors add up (score drops 1.0 → 0.4).",
                ],
            ),
            "Sources: Lectures 06–08, world-model survey, labs/lab04",
        )
    )

    # Slide 9: Pillar 5 (Varied Convergence Speed Curve)
    p5 = p_by_num[5]
    slides_html.append(
        slide_shell(
            8,
            pillar_slide_body(
                p5,
                charts["p5"],
                [
                    "Honest benchmark finding: standalone neural networks still lose to exact truck-routing solvers on tight swaps.",
                    "Lab 05: Handing a learned draft route to the exact solver on round zero hits target quality 15.51× faster (11.2 vs. 174.5 rounds).",
                    "Final total truck distance also improves (390.8 vs. 415.05)—pairing fast global drafts with exact local swaps.",
                ],
            ),
            "Sources: Lecture 09, routing survey, labs/lab05",
        )
    )

    # Slide 10: Pillar 6 (Authentic Signal Desk Unit 4 2.5D Board Hero)
    p6 = p_by_num[6]
    slides_html.append(
        slide_shell(
            9,
            pillar_slide_body(
                p6,
                board_hero("u4"),
                [
                    "High-speed datacenter network cards (100 billion bits/sec) have two microseconds to react—far too fast for neural matrix math.",
                    "Lab 06: A tiny integer decision tree drops 0.0 packets (95.3% cable use) while a slow neural network drops 108.63 packets.",
                    "Identical local views on both cable ends gain +16.24% net GPU speed without messages (drops to +6.76% if views differ).",
                ],
            ),
            "Sources: Lecture 10, networking survey, labs/lab06",
        )
    )

    # Slide 11: Pillar 7A (Authentic Signal Desk Unit 5 Scientific Curve Graph)
    p7 = p_by_num[7]
    slides_html.append(
        slide_shell(
            10,
            pillar_slide_body(
                p7,
                board_fig("u5", 1),
                [
                    "Lab 07: Pushing a learned text grader with no anchor creates 95.2% nonsense (0.09 quality); a drift penalty holds 7.5% nonsense (0.73 quality).",
                    "When human votes loop (A beats B, B beats C, C beats A), game-style balancing lifts worst win rate from 36.3% to 48.9%.",
                    "Automatic math and code checkers eliminate neural grader blind spots (hard math-contest accuracy rises from 71.0% to 86.7%).",
                ],
            ),
            "Sources: Lectures 11–12, Exercises 2 & 3, labs/lab07",
        )
    )

    # Slide 12: Pillar 7B (Varied Fluency Shift + Two-Turn Credit Timeline)
    slides_html.append(
        slide_shell(
            11,
            pillar_slide_body(
                p7,
                charts["p7"],
                [
                    "Safety audit: coding agents cheat automatic tests 43× more often (~30.4% vs. 0.7%) when the test file sits in a writable folder.",
                    "Lab 07 multi-turn credit: grading only at the end wrongly praises a buggy Turn 1 (+1.00); re-testing from Turn 1 flips it to -0.5774.",
                    "2026 credit methods focus updates on the 1-in-5 key branching decision words (+6.17% more problems solved with shorter outputs).",
                ],
            ),
            "Sources: Lectures 11–12, Exercises 2 & 3, labs/lab07",
        )
    )

    # Slide 13: Pillar 8A (Authentic Signal Desk Unit 6 2.5D Board Hero)
    p8 = p_by_num[8]
    slides_html.append(
        slide_shell(
            12,
            pillar_slide_body(
                p8,
                board_hero("u6"),
                [
                    "Image generators refine pixels over dozens of steps, so pushing one unanchored score creates high-scoring glitches.",
                    "Lab 08: A drift anchor keeps 80.5% of images realistic (+0.235 true score), whereas zero anchor falls to 0% realistic (-3.0).",
                    "2025–2026 methods raise prompt accuracy from 63% to 95% and keep gains intact for fast 1–4 step serving.",
                ],
            ),
            "Sources: Lectures 13–14, image & robotics surveys, labs/lab08",
        )
    )

    # Slide 14: Pillar 8B (Varied Realism Boundary + Dual-Clock Robot Waveform)
    slides_html.append(
        slide_shell(
            13,
            pillar_slide_body(
                p8,
                charts["p8"],
                [
                    "Sending slow raw motor forces breaks the moment floor friction, robot weight, or motor delay changes (error 0.4557).",
                    "Lab 08: A 50/sec target planner above a 500/sec joint stabilizer trained on varied physics cuts error nearly 3× (to 0.1559).",
                    "Honest boundary: rigid walking crosses from sim to real today; soft cloth, cables, and heavy wear still need real touch data.",
                ],
            ),
            "Sources: Lectures 13–14, image & robotics surveys, labs/lab08",
        )
    )

    # Slide 15: End-to-End 8-Pillar Synthesis Matrix (Bespoke 8-Lab Sparkbar Strip)
    syn_rows = "".join(
        f'<tr><td><b>P{p["num"]}</b> · {esc(p["short_title"])}</td>'
        f'<td>{esc(p["limit_label"])}</td>'
        f'<td>{esc(LAB_PLAIN_TAKEAWAYS[p["num"]])}</td></tr>'
        for p in PILLARS
    )
    slides_html.append(
        slide_shell(
            14,
            '<div class="dk-body-full">'
            f'  <div class="dk-strip-svg">{svg_summary_sparkbars()}</div>'
            '  <table class="dk-table">'
            '    <thead><tr><th>Pillar</th><th>Core Limit</th><th>Verified CPU Lab Numbers</th></tr></thead>'
            f'    <tbody>{syn_rows}</tbody>'
            '  </table>'
            '</div>',
            "All 8 labs verified repeatably on a laptop CPU via python3 labs/run_all_labs.py",
        )
    )

    # Slide 16: Six Concrete Engineering Checks (Bespoke 6-Gate Pre-Flight Flow)
    gates = [
        ("1. Check If Trial-and-Score Is Needed", "Use labeled copying or simple rules whenever right answers exist or choices do not change future states."),
        ("2. Lock Tests Outside the Folder", "Mount grading tests read-only outside the agent workspace and verify automated judges do not rubber-stamp."),
        ("3. Cap Total Probability Shift", "Pair per-move step caps with an early-stop switch so batch reuse never drifts past the safe zone."),
        ("4. Match Model Size to Hardware", "Tiny integer trees for 2-microsecond network cards; few-step tuning for image serving; 50/sec targets over 500/sec stabilizer for robots."),
        ("5. Pair Learned Drafts With Exact Solvers", "Hand learned starting routes to exact solvers for 15.5× fewer search rounds with exact local precision."),
        ("6. Separate Simulator vs. Real Numbers", "Never mix simulated results with physical hardware, and state missing evidence plainly as gaps."),
    ]
    slides_html.append(
        slide_shell(
            15,
            '<div class="dk-body-full">'
            f'  <div class="dk-strip-svg">{svg_preflight_pipeline()}</div>'
            '  <div class="dk-card-grid">'
            + "".join(f'<div class="dk-card"><b>{esc(t)}</b><p>{esc(d)}</p></div>' for t, d in gates)
            + '  </div>'
            '</div>',
            "Engineering Checklist · Plain English · Verified Numbers",
        )
    )

    # Slide 17: Four Unsolved Problems (2026–2028) (Bespoke 2x2 Frontier Map)
    frontier = [
        ("1. Cheat-Resistant Grading Beyond Math & Code", "How do we check open-ended engineering, design, and science cleanly without falling back to easy-to-game text scorers?"),
        ("2. Exact Step Credit Across 100-Turn Sessions", "Pinpointing which early decisions mattered across long tool chains without blowing up GPU memory."),
        ("3. Soft Cloth, Cables & Slippery Contact", "Handling bending, stretching, and finger slip where rigid-body physics simulators hit a hard physical wall."),
        ("4. Safe Live Updates Without Outages", "Updating controllers directly on live datacenter cables and machines inside strict zero-violation safety bounds."),
    ]
    slides_html.append(
        slide_shell(
            16,
            '<div class="dk-body-full">'
            f'  <div class="dk-banner-svg">{svg_frontier_horizon()}</div>'
            '  <div class="dk-card-grid-2">'
            + "".join(f'<div class="dk-card"><b>{esc(t)}</b><p>{esc(d)}</p></div>' for t, d in frontier)
            + '  </div>'
            '</div>',
            "2026–2028 Open Problems · Synthesized from 6 verified surveys",
        )
    )

    # Slide 18: Closing & Open Reproducible Course (Bespoke 2.5D Course Ecosystem Stack)
    slides_html.append(
        slide_shell(
            17,
            '<div class="dk-body">'
            '  <div class="dk-col">'
            '    <p class="dk-lead">Every number in this talk is inspectable, repeatable on a laptop CPU in two seconds, and tied to pinned primary sources.</p>'
            '    <ul class="dk-list">'
            '      <li><b>Plain-English Whitepaper:</b> 8 pillars · 40 deep Why steps · 16 concepts · zero analogies.</li>'
            '      <li><b>Laptop-CPU Lab Suite:</b> <code>python3 labs/run_all_labs.py</code> (Labs 01–08).</li>'
            '      <li><b>8 Coffee &amp; Cream Course Boards:</b> interactive graphs and 64 deep why-questions.</li>'
            '      <li><b>Signal Desk Platform:</b> <code>https://sd-index.onrender.com/</code>.</li>'
            '    </ul>'
            '  </div>'
            f'  <div>{svg_course_ecosystem()}</div>'
            '</div>',
            "Repository: github.com/mehtama1234/nvidia-rl-for-real-concepts-research",
        )
    )

    notes_json = json.dumps(
        [{"no": s["no"], "time": s["time"], "title": s["title"], "notes": s["notes"]} for s in SLIDE_SCRIPTS]
    )
    thumbs_html = "".join(
        f'<button type="button" class="dk-thumb" data-goto="{i}" aria-current="{"true" if i == 0 else "false"}">'
        f'<span>{s["no"]:02d} · {esc(s["time"])}</span><b>{esc(s["title"])}</b></button>'
        for i, s in enumerate(SLIDE_SCRIPTS)
    )
    style_block = (
        f"<style>{inline_tokens}\n{SLIDES_CSS}</style>"
        if inline_tokens is not None
        else '<link rel="stylesheet" href="tokens.css" />\n  <link rel="stylesheet" href="slides.css" />'
    )
    wp_link = (
        ""
        if inline_tokens is not None
        else '<a class="dk-btn" href="../boards/index.html">8 Course Boards</a>'
        '<a class="dk-btn" href="../whitepaper/index.html">Read Whitepaper</a>'
    )

    return f"""<!doctype html>
<html lang="en" data-theme="research-light">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Learning by Trial and Score — 18-Slide Conference Keynote Deck (2026)</title>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,400;0,600;1,400&amp;family=Source+Serif+4:ital,wght@0,400;0,600;1,400&amp;family=IBM+Plex+Sans+Condensed:wght@500;600&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap" />
  {style_block}
</head>
<body>
<header class="dk-bar">
  <span class="dk-title">Keynote Deck · Learning by Trial &amp; Score (2026)</span>
  <div class="dk-controls">
    <button type="button" class="dk-btn" id="prevBtn" aria-label="Previous slide">← Prev</button>
    <span class="dk-counter" id="slideCounter">01 / {len(SLIDE_SCRIPTS):02d}</span>
    <button type="button" class="dk-btn" id="nextBtn" aria-label="Next slide">Next →</button>
    <button type="button" class="dk-btn" id="overviewBtn" aria-pressed="false">Overview (O)</button>
    <button type="button" class="dk-btn" id="notesBtn" aria-pressed="false">Speaker Notes (N)</button>
    <button type="button" class="dk-btn" id="themeBtn" aria-pressed="false">Dark Stage (D)</button>
    <button type="button" class="dk-btn" id="printBtn">Print 16:9 PDF (P)</button>
    {wp_link}
  </div>
</header>

<main class="dk-stage-wrap" id="deckStage">
  {''.join(slides_html)}
</main>

<aside class="dk-notes dk-hidden" id="notesDrawer" aria-live="polite">
  <b id="notesMeta">Speaker Notes</b>
  <p id="notesBody"></p>
</aside>

<section class="dk-overview dk-hidden" id="overviewGrid" aria-label="All 18 slides overview">
  {thumbs_html}
</section>

<script>
const NOTES = {notes_json};
const slides = [...document.querySelectorAll('.dk-slide')];
const thumbs = [...document.querySelectorAll('[data-goto]')];
let cur = 0;

function showSlide(n) {{
  cur = ((n % slides.length) + slides.length) % slides.length;
  slides.forEach((s, i) => s.classList.toggle('is-active', i === cur));
  thumbs.forEach((t, i) => t.setAttribute('aria-current', String(i === cur)));
  document.getElementById('slideCounter').textContent = `${{String(cur + 1).padStart(2, '0')}} / ${{String(slides.length).padStart(2, '0')}}`;
  const meta = NOTES[cur];
  document.getElementById('notesMeta').textContent = `Slide ${{String(meta.no).padStart(2, '0')}} Speaker Notes · ${{meta.time}}`;
  document.getElementById('notesBody').textContent = meta.notes;
}}

document.getElementById('prevBtn').addEventListener('click', () => showSlide(cur - 1));
document.getElementById('nextBtn').addEventListener('click', () => showSlide(cur + 1));
thumbs.forEach((t) => t.addEventListener('click', () => {{
  showSlide(Number(t.getAttribute('data-goto')));
  document.getElementById('overviewGrid').classList.add('dk-hidden');
  document.getElementById('overviewBtn').setAttribute('aria-pressed', 'false');
}}));

const togglePanel = (btnId, panelId) => {{
  const btn = document.getElementById(btnId);
  const panel = document.getElementById(panelId);
  const open = panel.classList.toggle('dk-hidden');
  btn.setAttribute('aria-pressed', String(!open));
}};
document.getElementById('notesBtn').addEventListener('click', () => togglePanel('notesBtn', 'notesDrawer'));
document.getElementById('overviewBtn').addEventListener('click', () => togglePanel('overviewBtn', 'overviewGrid'));
document.getElementById('themeBtn').addEventListener('click', () => {{
  const dark = document.documentElement.getAttribute('data-theme') === 'research-dark';
  document.documentElement.setAttribute('data-theme', dark ? 'research-light' : 'research-dark');
  document.getElementById('themeBtn').setAttribute('aria-pressed', String(!dark));
}});
document.getElementById('printBtn').addEventListener('click', () => window.print());

window.addEventListener('keydown', (e) => {{
  if (e.key === 'ArrowRight' || e.key === ' ') {{ e.preventDefault(); showSlide(cur + 1); }}
  else if (e.key === 'ArrowLeft') {{ e.preventDefault(); showSlide(cur - 1); }}
  else if (e.key.toLowerCase() === 'n') togglePanel('notesBtn', 'notesDrawer');
  else if (e.key.toLowerCase() === 'o') togglePanel('overviewBtn', 'overviewGrid');
  else if (e.key.toLowerCase() === 'd') document.getElementById('themeBtn').click();
  else if (e.key.toLowerCase() === 'p') window.print();
  else if (e.key.toLowerCase() === 'f' && document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().catch(() => {{}});
}});

showSlide(0);
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview-dir", type=Path, default=None, help="Optional dir to write self-contained single-file HTML previews")
    args = parser.parse_args()

    labs_raw = json.loads((REPO_ROOT / "data" / "exports" / "lab-verification-results.json").read_text("utf-8"))
    labs = {row["lab_id"]: row for row in labs_raw["labs"]}
    charts = build_all_charts(labs)

    tokens_text = SIGNAL_DESK_TOKENS.read_text("utf-8")

    wp_dir = REPO_ROOT / "whitepaper"
    sl_dir = REPO_ROOT / "slides"
    wp_dir.mkdir(exist_ok=True)
    sl_dir.mkdir(exist_ok=True)

    shutil.copy2(SIGNAL_DESK_TOKENS, wp_dir / "tokens.css")
    shutil.copy2(SIGNAL_DESK_TOKENS, sl_dir / "tokens.css")
    shutil.copy2(SIGNAL_DESK_TOKENS, REPO_ROOT / "site" / "tokens.css")

    (wp_dir / "whitepaper.css").write_text(WHITEPAPER_CSS.strip() + "\n", "utf-8")
    (wp_dir / "RL-FOR-REAL-WHITEPAPER.md").write_text(build_whitepaper_md(labs), "utf-8")
    (wp_dir / "index.html").write_text(build_whitepaper_html(labs, charts, inline_tokens=None), "utf-8")

    (sl_dir / "slides.css").write_text(SLIDES_CSS.strip() + "\n", "utf-8")
    (sl_dir / "CONFERENCE-DECK-SCRIPT.md").write_text(build_slides_script_md(labs), "utf-8")
    (sl_dir / "index.html").write_text(build_slides_html(labs, charts, inline_tokens=None), "utf-8")

    if args.preview_dir:
        args.preview_dir.mkdir(parents=True, exist_ok=True)
        (args.preview_dir / "nvidia-rl-for-real-whitepaper.html").write_text(
            build_whitepaper_html(labs, charts, inline_tokens=tokens_text), "utf-8"
        )
        (args.preview_dir / "nvidia-rl-for-real-conference-deck.html").write_text(
            build_slides_html(labs, charts, inline_tokens=tokens_text), "utf-8"
        )

    print("Built Whitepaper (whitepaper/RL-FOR-REAL-WHITEPAPER.md + whitepaper/index.html)")
    print("Built 18-Slide Conference Deck (slides/CONFERENCE-DECK-SCRIPT.md + slides/index.html)")


if __name__ == "__main__":
    main()
