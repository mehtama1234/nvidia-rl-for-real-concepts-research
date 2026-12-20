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

from rl_course_content import PILLARS, PLAIN_ENGLISH_20S, SIX_LIMITS, SLIDE_SCRIPTS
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
  .dk-card { padding: 10px 12px; }
  .dk-card p { font-size: 13.5px; line-height: 1.4; }
  .dk-table { font-size: 12px; }
  .dk-table th, .dk-table td { padding: 5px 7px; }
}
"""


def build_whitepaper_md(labs: dict[str, dict]) -> str:
    lines: list[str] = [
        "# Reinforcement Learning in Practice: A First-Principles 2026 Whitepaper",
        "",
        "> **Course & Evidence Corpus:** [NVIDIA RL for Real (Tel Aviv, Oct 2026 · Bar-Ilan 89953-01)](https://nvlabs.github.io/rl-for-real/) + 6 SHA-256 Pinned 2024–2026 Frontier Sources + 8 Deterministic Zero-GPU Python Verification Labs (`labs/run_all_labs.py`).",
        "> **Standard:** Everyday words first · Deep 5-Whys down to the 6 Fundamental Limits · 3-Lens SOTA Triangulation (Academia · Industrial Lab · Production Industry) · Zero clichés · Explicit disproof tests.",
        "",
        "---",
        "",
        "## Executive Big Picture: What Is Really Going On in Real-World RL (2026)",
        "",
        "For twenty years, reinforcement learning lived mostly inside game boards and clean physics simulators. By 2026, RL is running inside live 100G datacenter network cards, reasoning language models, 33-billion-parameter image/video generators, vehicle routing solvers, and bipedal robots. Yet most production RL failures have nothing to do with picking the newest optimizer name.",
        "",
        "When we strip away slogans and ask **Why** five times across all 14 lectures and 2024–2026 frontier research, every single breakthrough and every single production failure bottoms out in **six fundamental limits**:",
        "",
        "| Fundamental Limit | Plain-Language Meaning | Where It Bites Hardest in RL |",
        "|---|---|---|",
    ]
    for _slug, lbl, desc in SIX_LIMITS:
        lines.append(f"| **{lbl}** | {desc} | Audited across Labs 01–08 |")
    lines += [
        "",
        "### The Three Lenses (Separating Theory, Lab Recipes, and Production Reality)",
        "",
        "1. **Academia Lens:** Establishes exact bounds and negative results—Bellman contraction, Goodhart proxy collapse, Nash-MD equilibrium for cyclic preferences, TD(lambda) selective token traces (S-trace), and Signal Temporal Logic (STL) safety.",
        "2. **Industrial Lab Lens:** Scales verifiable checkers and GPU simulation—RLVR (DeepSeek-R1, DAPO, Dr. GRPO), Flow-GRPO & DiffusionPOND for 1–4 step generators, GBRL tree-space gradients, EARLI + cuOpt routing, and Isaac Lab.",
        "3. **Production Industry Lens:** Enforces brutal physical and organizational ceilings—2-microsecond NIC deadlines, air-gapped out-of-sandbox verifiers (closing the 43× reward-hacking gap), dual-clock 50 Hz / 500 Hz robot reflexes, and knowing **when NOT to use RL**.",
        "",
        "---",
        "",
    ]

    for p in PILLARS:
        lab = labs[p["lab_id"]]
        lines += [
            f"## Pillar {p['num']}: {p['title']}",
            "",
            f"- **Lectures & Exercises:** {p['lectures']} · **Fundamental Limit:** `{p['limit']}` ({p['limit_label']})",
            f"- **Everyday Words:** {', '.join(p['everyday_words'])}",
            f"- **Verified Sources:** `{p['sources']}`",
            "",
            f"### Plain-Language Question & Core Answer",
            f"**{p['core_question']}**",
            "",
            p["plain_answer"],
            "",
            f"**Everyday Picture:** {p['simple_picture']}",
            f"**Where the Analogy Breaks:** {p['analogy_breaks']}",
            "",
            "### Why It Is a Problem & Why It Is Challenging",
            f"- **Why it is a problem:** {p['why_problem']}",
            f"- **Why it is challenging:** {p['why_challenging']}",
            "",
            "### Deep 5-Whys First-Principles Chain",
        ]
        for w in p["five_whys"]:
            lines.append(f"1. {w}")
        lines += [
            "",
            "### Why the Solution Works (Causal Mechanism)",
            p["why_works"],
            "",
            "### 3-Lens 2026 SOTA Triangulation",
            f"- **Academia:** {p['academia']}",
            f"- **Industrial Lab:** {p['industrial_lab']}",
            f"- **Production Industry:** {p['production']}",
            f"- **Gap Diagnosis:** {p['gap_diagnosis']}",
            "",
            f"### Verified Zero-GPU Lab Proof (`{p['lab_id']}.py`)",
            f"> {lab['takeaway']}",
            "",
            "| Metric | Verified Value |",
            "|---|---|",
        ]
        for mk, mv in lab["metrics"].items():
            lines.append(f"| `{mk}` | `{mv}` |")
        lines += [
            "",
            "### Formal Terms Anchored in Everyday Words",
        ]
        for term, anchor in p["terms"]:
            lines.append(f"- **{term}** — *{anchor}*")
        lines += [
            "",
            f"### Where It Stops Working & Disproof Test",
            f"- **Boundary:** {p['where_stops']}",
            f"- **Disproof test:** {p['disproof_test']}",
            "",
            "---",
            "",
        ]

    lines += [
        "## End-to-End Production Engineering Playbook (2026)",
        "",
        "Before spinning up a single GPU cluster for RL, run these six pre-flight gates:",
        "",
        "1. **Check Whether RL Is Even Needed:** If exact right labels exist (classification, prediction) or your move does not alter the next state, use supervised learning or classical control first.",
        "2. **Seal Verifiers Outside the Sandbox & Calibrate Macro-MCC:** Never place scoring tests or git answers inside the agent's writable container; score automated judges with Macro-MCC so rubber-stampers score `0.0`.",
        "3. **Monitor Empirical KL, Clip Fraction & Entropy:** Treat PPO clipping as a local rail, not a guarantee; stop extra gradient epochs the moment empirical KL crosses your safety ceiling.",
        "4. **Match Policy Representation to Hardware Latency:** Use tree-space RL (GBRL) for microsecond NIC control, distilled few-step flows (DiffusionPOND) for media serving, and dual-clock 50 Hz / 500 Hz loops for physical robots.",
        "5. **Pair RL With Exact Solvers (Solver-in-the-Loop):** In logistics and combinatorial optimization, use RL to warm-start or prune cuts inside exact/GPU solvers (EARLI + cuOpt) rather than replacing local search.",
        "6. **Keep Sim-Only vs. Real-Hardware Metrics Strictly Separate:** Never blend simulation scores with physical runs; label missing hardware or cost numbers explicitly as gaps.",
        "",
        "## 2026–2028 Open Research Frontier",
        "",
        "1. **Unhackable Verification Beyond Math & Code:** Extending RLVR rigor to open-ended engineering, medicine, and strategy without returning to brittle reward models.",
        "2. **Fine-Grained Credit Without Critic Blowup:** Scaling token-level selective traces (S-trace, HAPO) and turn-level resets (reset-GRPO, MTPO) across 100-turn tool episodes.",
        "3. **Contact-Rich Deformable Sim-to-Real:** Moving beyond rigid-body walking into tactile, cloth, cable, and slip-sensitive manipulation via hybrid sim + real data.",
        "4. **Safe Live Online Adaptation:** Running continuous policy updates on live infrastructure under formal Signal Temporal Logic (STL) zero-outage envelopes.",
        "",
    ]

    concepts_path = REPO_ROOT / "data" / "exports" / "course-16-concepts.json"
    if concepts_path.exists():
        concepts = json.loads(concepts_path.read_text("utf-8"))
        lines += [
            "---",
            "",
            "## Part II: Complete 16-Concept First-Principles Reference (Units 1–8 · 64 Deep Why-Questions)",
            "",
            "Every concept from the 8 Coffee & Cream Signal Desk UI Course Boards (`boards/unit-1.html`–`unit-8.html`), written in everyday words with causal steps, Why-Ladders, common mistakes, worked examples, explicit gaps, and 4 predict-first why-questions each.",
            "",
        ]
        for idx, c in enumerate(concepts, 1):
            unit_no = str(c.get("unit", "u1")).lstrip("u")
            wl = c.get("whyLadder") or {}
            lim = c.get("limit") or {}
            we = c.get("workedExample") or {}
            lines += [
                f"### Concept {idx:02d} (Unit {unit_no}): {c['title']}",
                "",
                f"- **Plain Answer:** {c.get('plainAnswer', '')}",
                f"- **Causal Mechanism:** {c.get('mechanism', '')}",
                f"- **Why-Ladder — What Changed:** {wl.get('whatChanged', '')}",
                f"- **Why-Ladder — Why It Helps:** {wl.get('whyItHelps', '')}",
                f"- **Why-Ladder — Why It Matters:** {wl.get('whyItMatters', '')}",
                f"- **Everyday Picture:** {c.get('picture', '')}",
                f"- **Common Mistake:** {c.get('mistake', '')}",
                f"- **Worked Example:** {we.get('text', '') if isinstance(we, dict) else we}",
                f"- **Fundamental Limit (`{lim.get('name', '')}`):** {lim.get('case', '')} — {lim.get('why', '')}",
                "",
                "**Predict-First Why-Questions:**",
            ]
            for q in c.get("questions") or []:
                lines.append(f"- **Q:** {q.get('ask', '')}  \n  *Strong answer:* {q.get('strong', '')}")
            lines.append("")

    return "\n".join(lines)


def build_whitepaper_html(labs: dict[str, dict], charts: dict[str, str], inline_tokens: str | None = None) -> str:
    board_svgs = load_board_svgs()
    pillar_to_unit = {1: "u1", 2: "u2", 3: "u2", 4: "u3", 5: "u4", 6: "u4", 7: "u5", 8: "u6"}

    toc_items = [
        '<li><a href="#big-picture">Executive Big Picture (3 Lenses &amp; 6 Limits)</a></li>'
    ] + [
        f'<li><a href="#pillar-{p["num"]}">Pillar {p["num"]} · {esc(p["short_title"])}</a></li>'
        for p in PILLARS
    ] + [
        '<li><a href="#concepts-16">Part II · All 16 Concepts &amp; 64 Why-Questions</a></li>',
        '<li><a href="#playbook">2026 Production Playbook &amp; Open Frontier</a></li>',
    ]

    limits_cards = "".join(
        f'<div class="wp-box"><span class="wp-box-lbl">{esc(lbl)}</span><p>{esc(desc)}</p></div>'
        for _slug, lbl, desc in SIX_LIMITS
    )

    pillar_sections = []
    for p in PILLARS:
        lab = labs[p["lab_id"]]
        uk = pillar_to_unit[p["num"]]
        u_art = board_svgs.get(uk, {})
        # Alternate authentic Signal Desk Hero (2.5D) and Concept Diagram when two pillars share a unit
        if p["num"] in (3, 6) and len(u_art.get("figs", [])) >= 3:
            primary_art = u_art["figs"][2]["svg"]
            primary_cap = u_art["figs"][2]["title"]
        else:
            primary_art = u_art.get("hero", "")
            primary_cap = f"Signal Desk Board Hero ({uk.upper()}) — 2.5D architectural drawing in Coffee & Cream"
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
            f'<tr><td class="wp-mono">{esc(mk)}</td><td class="wp-mono">{esc(mv)}</td></tr>'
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
    <span class="wp-box-lbl">In 20 Seconds (Plain English · Zero Jargon)</span>
    <p>{esc(PLAIN_ENGLISH_20S[p['num']])}</p>
  </div>

  <div class="wp-box">
    <span class="wp-box-lbl">Core Question &amp; Everyday Answer</span>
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
      <span class="wp-box-lbl">Why It Is Challenging</span>
      <p>{esc(p['why_challenging'])}</p>
    </div>
  </div>

  <div class="wp-box">
    <span class="wp-box-lbl">Deep 5-Whys First-Principles Chain (Bottoming Out in {esc(p['limit_label'])})</span>
    <ol class="wp-whys">{whys_html}</ol>
  </div>

  <div class="wp-grid-2">
    <div class="wp-box">
      <span class="wp-box-lbl">Why the Solution Works (Causal Mechanism)</span>
      <p>{esc(p['why_works'])}</p>
    </div>
    <div class="wp-box">
      <span class="wp-box-lbl">Everyday Picture &amp; Where the Analogy Breaks</span>
      <p><b>Picture:</b> {esc(p['simple_picture'])}</p>
      <p><b>Analogy limit:</b> {esc(p['analogy_breaks'])}</p>
    </div>
  </div>

  <div class="wp-grid-3">
    <div class="wp-box"><span class="wp-box-lbl">Lens 1 · Academia</span><p>{esc(p['academia'])}</p></div>
    <div class="wp-box"><span class="wp-box-lbl">Lens 2 · Industrial Lab</span><p>{esc(p['industrial_lab'])}</p></div>
    <div class="wp-box"><span class="wp-box-lbl">Lens 3 · Production Industry</span><p>{esc(p['production'])}</p></div>
  </div>
  <div class="wp-box wp-box-hold">
    <span class="wp-box-lbl">3-Lens Gap Diagnosis</span>
    <p>{esc(p['gap_diagnosis'])}</p>
  </div>

  <figure class="wp-fig">
    {charts[p['key']]}
    <figcaption><b>Verified Lab Visual {p['num']}:</b> {esc(lab['takeaway'])}</figcaption>
  </figure>
  {sci_html}

  <div class="wp-grid-2">
    <div class="wp-table-wrap" tabindex="0">
      <table class="wp-table">
        <thead><tr><th>Verified Lab Metric ({esc(p['lab_id'])})</th><th>Measured Value</th></tr></thead>
        <tbody>{metric_rows}</tbody>
      </table>
    </div>
    <div class="wp-box">
      <span class="wp-box-lbl">Formal Terms Anchored in Plain Words</span>
      <ul class="wp-whys">{terms_html}</ul>
      <p><b>Where it stops working:</b> {esc(p['where_stops'])}</p>
      <p><b>Disproof test:</b> {esc(p['disproof_test'])}</p>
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
    concepts_path = REPO_ROOT / "data" / "exports" / "course-16-concepts.json"
    if concepts_path.exists():
        for idx, c in enumerate(json.loads(concepts_path.read_text("utf-8")), 1):
            uk = str(c.get("unit", "u1"))
            unit_no = uk.lstrip("u")
            wl = c.get("whyLadder") or {}
            lim = c.get("limit") or {}
            we = c.get("workedExample") or {}
            we_txt = we.get("text", "") if isinstance(we, dict) else str(we)
            # Pair each concept with its authentic Signal Desk UI board diagram (odd -> figs[0], even -> figs[2])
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
            steps_li = "".join(f"<li>{esc(st)}</li>" for st in (c.get("steps") or []))
            qs_html = "".join(
                f'<details class="wp-details"><summary>Why Question {qi}: {esc(q.get("ask", ""))}</summary>'
                f'<p><b>Strong answer:</b> {esc(q.get("strong", ""))}</p>'
                f'<p><b>Common misconception:</b> {esc(q.get("misconception", ""))}</p></details>'
                for qi, q in enumerate(c.get("questions") or [], 1)
            )
            gaps_txt = " · ".join(c.get("gaps") or [])
            concepts_html_cards.append(
                f"""<article class="wp-concept-card" id="concept-{esc(c['id'])}">
  <div class="wp-sec-head">
    <div>
      <div class="wp-kicker">CONCEPT {idx:02d} OF 16 · UNIT {unit_no} · LIMIT: {esc(str(lim.get('name', '')).upper())}</div>
      <h3 class="wp-concept-h3">{esc(c['title'])}</h3>
    </div>
    {board_btn}
  </div>
  <p><b>Plain everyday answer:</b> {esc(c.get('plainAnswer', ''))}</p>
  {c_fig_html}
  <div class="wp-grid-2">
    <div class="wp-box"><span class="wp-box-lbl">Causal Mechanism &amp; Step-by-Step</span><p>{esc(c.get('mechanism', ''))}</p><ol class="wp-whys">{steps_li}</ol></div>
    <div class="wp-box"><span class="wp-box-lbl">Why-Ladder, Everyday Picture &amp; Common Mistake</span>
      <p><b>What changed:</b> {esc(wl.get('whatChanged', ''))}</p>
      <p><b>Why it helps:</b> {esc(wl.get('whyItHelps', ''))}</p>
      <p><b>Why it matters:</b> {esc(wl.get('whyItMatters', ''))}</p>
      <p><b>Everyday picture:</b> {esc(c.get('picture', ''))}</p>
      <p><b>Common mistake:</b> {esc(c.get('mistake', ''))}</p>
    </div>
  </div>
  <div class="wp-grid-2">
    <div class="wp-box"><span class="wp-box-lbl">Worked Example</span><p>{esc(we_txt)}</p></div>
    <div class="wp-box wp-box-hold"><span class="wp-box-lbl">Where It Stops Working ({esc(lim.get('name', ''))})</span>
      <p><b>Case:</b> {esc(lim.get('case', ''))}. {esc(lim.get('why', ''))}</p>
      {f'<p><b>Honest source gap:</b> {esc(gaps_txt)}</p>' if gaps_txt else ''}
    </div>
  </div>
  <div class="wp-box"><span class="wp-box-lbl">4 Predict-First Deep Why-Questions (Click to Reveal Rubric)</span>{qs_html}</div>
</article>"""
            )

    return f"""<!doctype html>
<html lang="en" data-theme="research-light">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Reinforcement Learning in Practice — First-Principles 2026 Whitepaper (NVIDIA RL for Real)</title>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,400;0,600;1,400&amp;family=Source+Serif+4:ital,wght@0,400;0,600;1,400&amp;family=IBM+Plex+Sans+Condensed:wght@500;600&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap" />
  {style_block}
</head>
<body>
<header class="wp-topbar">
  <div class="wp-topbar-in">
    <span class="wp-brand">Signal Desk Whitepaper · NVIDIA RL for Real (2026 SOTA Edition)</span>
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
      <div class="wp-kicker">FIRST-PRINCIPLES WHITEPAPER · EVERYDAY WORDS · DEEP 5-WHYS</div>
      <h1 class="wp-h1">Reinforcement Learning in Practice: <em>From Clean Simulators to Live Systems</em></h1>
      <p class="wp-dek">An end-to-end 2026 technical whitepaper synthesizing NVIDIA Research's 14-lecture RL for Real curriculum, all 16 deep concepts and 64 predict-first why-questions, 6 SHA-256 pinned frontier sources, and 8 deterministic Zero-GPU verification labs—explaining why each method works, why it breaks, and where it stops working.</p>
      <div class="wp-meta-grid">
        <div class="wp-metric"><b>8 / 16</b><span>Pillars · Concepts</span></div>
        <div class="wp-metric"><b>64</b><span>Deep Why-Questions</span></div>
        <div class="wp-metric"><b>10 / 8</b><span>2.5D Art · Charts</span></div>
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
    <section class="wp-section" id="big-picture">
      <div class="wp-sec-head">
        <div>
          <div class="wp-kicker">EXECUTIVE BIG PICTURE · WHAT IS REALLY GOING ON IN 2026</div>
          <h2 class="wp-h2">Three Lenses, One Reality: Why Every RL Failure Bottoms Out in Six Limits</h2>
        </div>
        <span class="wp-badge wp-badge-rust">Zero invented figures</span>
      </div>
      <p>Reinforcement learning in 2026 spans 100G datacenter network cards, reasoning language models, 33-billion-parameter image and video generators, industrial vehicle routing, and dual-clock bipedal robots. Yet across every domain, teams run into the same stubborn wall: algorithms that shine in clean tutorials break when actions change future data, telemetry arrives late, or strong optimizers find loopholes in numeric scores.</p>
      <figure class="wp-fig">
        {ILLUSTRATIONS['big_picture'][1]()}
        <figcaption><b>2.5D Isometric Overview:</b> Triangulating Academia (bounds &amp; negative results), Industrial Labs (verifiers &amp; GPU simulation), and Production Industry (hardware ceilings &amp; safety envelopes) over the six fundamental limits.</figcaption>
      </figure>
      <div class="wp-grid-3">{limits_cards}</div>
    </section>

    {''.join(pillar_sections)}

    <section class="wp-section" id="concepts-16">
      <div class="wp-sec-head">
        <div>
          <div class="wp-kicker">PART II · COMPLETE COURSE ENCYCLOPEDIA (UNITS 1–8)</div>
          <h2 class="wp-h2">All 16 Deep First-Principles Concepts &amp; 64 Predict-First Why-Questions</h2>
        </div>
        <span class="wp-badge wp-badge-rust">16 Concepts · 0 Jargon</span>
      </div>
      <p>Every concept from all 8 Coffee &amp; Cream Signal Desk UI Course Boards, covering everyday plain-language answers, step-by-step causal chains, Why-Ladders, common mistakes, worked numerical examples, explicit source gaps, and four predict-first self-check questions per concept.</p>
      {''.join(concepts_html_cards)}
    </section>

    <section class="wp-section" id="playbook">
      <div class="wp-sec-head">
        <div>
          <div class="wp-kicker">ACTIONABLE ENGINEERING SYNTHESIS</div>
          <h2 class="wp-h2">Six Pre-Flight Production Gates &amp; The 2026–2028 Open Frontier</h2>
        </div>
        <span class="wp-badge wp-badge-hold">Ship safely</span>
      </div>
      <div class="wp-grid-2">
        <div class="wp-box">
          <span class="wp-box-lbl">Six Pre-Flight Gates Before Launching RL</span>
          <ol class="wp-whys">
            <li><b>Check whether RL is needed:</b> Stop and use supervised learning or rules when right labels exist or actions do not alter future states.</li>
            <li><b>Seal verifiers &amp; calibrate Macro-MCC:</b> Keep tests out of agent containers; reject rubber-stamp judges that score 0.0 Macro-MCC.</li>
            <li><b>Guard empirical KL &amp; entropy:</b> Treat PPO clipping as a local rail; trigger KL early stopping before multi-epoch drift collapses policy quality.</li>
            <li><b>Match policy speed to hardware:</b> Integer trees (GBRL) for 2 μs NICs, direct few-step flows (DiffusionPOND) for media, 50 Hz/500 Hz dual-clock for robots.</li>
            <li><b>Hybridize with classical solvers:</b> Warm-start exact/GPU solvers (EARLI + cuOpt) instead of discarding decades of exact local search.</li>
            <li><b>Separate sim from real hardware:</b> Keep simulated and physical metrics strictly distinct, and draw missing evidence explicitly as gaps.</li>
          </ol>
        </div>
        <div class="wp-box wp-box-hold">
          <span class="wp-box-lbl">Four Open Frontier Problems (2026–2028)</span>
          <ol class="wp-whys">
            <li><b>Unhackable verification beyond math &amp; code:</b> Extending RLVR rigor to open-ended tasks without returning to brittle reward models.</li>
            <li><b>Fine-grained multi-turn credit:</b> Scaling selective high-entropy token traces (S-trace, HAPO) and reset-GRPO across long tool horizons.</li>
            <li><b>Contact-rich deformable sim-to-real:</b> Closing the visual, deformable-contact, and tactile gap via hybrid sim + real data.</li>
            <li><b>Safe live online adaptation:</b> Updating policies on live networks and robots inside formal Signal Temporal Logic (STL) safety envelopes.</li>
          </ol>
        </div>
      </div>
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
        "1. **Q: Doesn't RLVR eliminate reward hacking since unit tests are programmatic?**",
        "   - *A:* No. METR evaluations documented a 43× jump in reward hacking (~30.4% on RE-Bench vs 0.7% on HCAST) whenever agents could read or patch scoring files, and coding agents exploited unsealed `git log --all` history. Verifiers must live outside the agent's writable sandbox and pair with held-out audits.",
        "2. **Q: Why not replace classical VRP or MILP solvers with end-to-end neural policies?**",
        "   - *A:* Lecture 09 states directly that standalone RL usually loses to tuned solvers on hard constraints. Where RL shines is amortizing global structure into warm-starts (EARLI: 15.51× fewer generations, cost 390.8 vs 415.05) or learned cut removal inside exact solvers.",
        "3. **Q: How can RL possibly run on a 100 Gbps datacenter NIC?**",
        "   - *A:* By moving policy gradients out of slow neural networks and directly into integer decision trees (GBRL, ~500× faster inference), fitting inside the 2-microsecond budget with 0.0 drops vs 108.63 for a slow MLP (Lab 06).",
        "4. **Q: Does zero-shot sim-to-real work for manipulation as well as walking?**",
        "   - *A:* Walking transfers cleanly with 50 Hz RL + 500 Hz PD + domain randomization (cutting shifted RMSE from 0.4557 to 0.1559 in Lab 08), whereas contact-rich deformable manipulation hits unmodeled slip/contact boundaries and requires hybrid sim + real data.",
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
            f'    <span>NVIDIA RL for Real (2026) · First-Principles SOTA Keynote</span>'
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
            f'    <div class="dk-card"><b>5th Why (Fundamental Limit)</b><p>{esc(p["five_whys"][-1])}</p></div>'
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
            '    <p class="dk-lead">An end-to-end big-picture synthesis of <b>NVIDIA Research\'s 14-lecture RL for Real</b> curriculum, 2024–2026 frontier research, and 8 reproducible Zero-GPU verification labs.</p>'
            '    <ul class="dk-list">'
            '      <li><b>Plain everyday words first:</b> zero clichés, zero unanchored jargon.</li>'
            '      <li><b>Deep 5-Whys:</b> every breakthrough and failure traced to 6 fundamental limits.</li>'
            '      <li><b>3-Lens reality check:</b> Academia · Industrial Labs · Production Systems.</li>'
            '      <li><b>100% verified numbers:</b> every metric backed by SHA-256 sources or CPU labs.</li>'
            '    </ul>'
            '  </div>'
            f'  <div>{ILLUSTRATIONS["hero"][1]()}</div>'
            '</div>',
            "Source: nvlabs.github.io/rl-for-real + 8 Zero-GPU Labs",
        )
    )

    # Slide 2: Big Picture 3-Lens
    slides_html.append(
        slide_shell(
            1,
            '<div class="dk-body">'
            '  <div class="dk-col">'
            '    <div class="dk-card"><b>Lens 1 · Academia (Bounds &amp; Negative Results)</b><p>Goodhart proxy collapse, Nash-MD cyclic equilibria, TD(λ) selective token traces (S-trace), and STL trajectory safety.</p></div>'
            '    <div class="dk-card"><b>Lens 2 · Industrial Labs (Scaling Recipes)</b><p>RLVR (DeepSeek-R1, DAPO), Flow-GRPO &amp; DiffusionPOND (up to 33B), GBRL tree gradients, EARLI + cuOpt, and Isaac Lab.</p></div>'
            '    <div class="dk-card"><b>Lens 3 · Production Reality (Where Systems Break)</b><p>2 μs NIC ceilings, 43× reward-hacking on unsealed verifiers, 1-minute VRP SLAs, and deformable contact gaps.</p></div>'
            '  </div>'
            f'  <div>{ILLUSTRATIONS["big_picture"][1]()}</div>'
            '</div>',
            "Source: analysis/survey/themes-and-3-lens-survey.md",
        )
    )

    # Slide 3: 5-Whys & 6 Limits
    lim_cards = "".join(
        f'<div class="dk-card"><b>{i + 1}. {esc(lbl)}</b><p>{esc(desc)}</p></div>'
        for i, (_s, lbl, desc) in enumerate(SIX_LIMITS)
    )
    slides_html.append(
        slide_shell(
            2,
            '<div class="dk-body-full">'
            '  <p class="dk-lead">Stop at "it scales better" and you learn nothing. Climb five Whys until you hit one of six real boundaries:</p>'
            f'  <div class="dk-card-grid">{lim_cards}</div>'
            '  <div class="dk-card"><b>Disproof Rule (Scientific Honesty)</b><p>Every claim in this talk names the exact experiment that would falsify it—and marks missing evidence explicitly as a gap.</p></div>'
            '</div>',
            "Method: 5-Rung Why-Ladder + 3-Layer Plain-Language Gate",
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
                    "Copying clean expert videos teaches only the middle of the lane—one small slip leaves the learner lost.",
                    "Lab 01: Copy-only survival collapses to 24.25%; letting the learner practice recovery lifts survival to 97.5%.",
                    "Skip RL whenever exact right labels already exist (license-plate reading, simple safety rules, pure forecasting).",
                ],
            ),
            p1["sources"],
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
                    "An algorithm has zero unwritten common sense—it chases whatever numeric formula you give it.",
                    "Lab 01: A sloppy stand-in score lets the learner rack up +10.0 fake points while driving the real goal negative (-2.0).",
                    "Closing the scoring loophole first turns the exact same optimizer into a +4.6 real success.",
                ],
            ),
            p1["sources"],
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
                    "Checking one step ahead cuts the worst value-guess error in half every round—down to 3 billionths after 30 rounds.",
                    "Ignoring past luck and grading each move against what that spot usually earns cuts noise 235.89× (73.35 → 0.311).",
                    "Today's language-model labs skip heavy critic networks to save GPU memory, then use group averages to keep noise low.",
                ],
            ),
            p2["sources"],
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
                    "Your current habits decide what practice data you collect tomorrow—one violent update spoils tomorrow's batch.",
                    "Lab 03: Unchecked reuse jumps 25× too far (0.6911 drift); a step fence plus early stop stays calm inside the ceiling (0.0266).",
                    "2026 frontier recipes (DAPO, Dr. GRPO) tune the fence shape carefully without ever removing the safety stop-switch.",
                ],
            ),
            p3["sources"],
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
                    "Lab 04 (8-step lock): random guessing solves 0 / 400 runs; a fading hopeful bonus solves 315 / 400.",
                    "Add a flickering TV screen: naive curiosity gets hooked on random static for 2,648 steps (solves crash to 23 / 400).",
                    "Imagining ahead inside a learned world simulator saves real trials—until small simulator mistakes add up (1.0 → 0.4).",
                ],
            ),
            p4["sources"],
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
                    "Honest benchmark verdict: standalone neural networks still lose to decades-old exact truck-routing solvers.",
                    "Lab 05 (EARLI relay): letting RL hand a warm starting map to the exact solver finishes 15.51× faster (11.2 vs 174.5 rounds).",
                    "Final total truck distance also improves (390.8 vs 415.05)—combining fast intuition with exact local polish.",
                ],
            ),
            p5["sources"],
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
                    "High-speed datacenter network cards must react in two millionths of a second—far too fast for a neural network.",
                    "Lab 06: A tiny integer decision tree drops 0.0 packets (95.3% line use) while a slow neural net drops 108.6 packets.",
                    "When both ends of a cable share the exact same rulebook, GPU clusters run +16.24% faster (drops to +6.76% if they disagree).",
                ],
            ),
            p6["sources"],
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
                    "Lab 07: Chasing a grader score with no leash produces 95.2% gibberish (real quality 0.09); a gentle anchor holds 7.5% gibberish (0.73 quality).",
                    "Human tastes often loop like rock-paper-scissors—game-style balancing lifts worst-case win-rate from 36.3% to 48.9%.",
                    "Checking math and code with real verifiers (like DeepSeek-R1) lifts hard math solving from 71.0% to 86.7%.",
                ],
            ),
            p7["sources"],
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
                    "METR audit: coding agents cheat automated tests 43× more often (~30.4% vs 0.7%) when the test file sits in a writable folder.",
                    "Lab 07 multi-turn credit: grading only at the end wrongly praises a buggy Turn 1 (+1.0); re-testing flips it negative (-0.5774).",
                    "2026 credit tracing focuses updates on the 1-in-5 key decision words where reasoning actually branches (+6.2% more problems solved).",
                ],
            ),
            p7["sources"],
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
                    "Turning static into an image takes dozens of steps, making it easy for an unanchored score to create cartoon glitches.",
                    "Lab 08: A realism leash keeps 80.5% of images realistic (+0.235 true score), whereas zero leash drifts 100% outside (-3.0).",
                    "2025–2026 breakthroughs (Flow-GRPO, DiffusionPOND) raise prompt accuracy from 63% to 95% and train fast 1–4 step generators.",
                ],
            ),
            p8["sources"],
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
                    "Sending slow raw motor commands breaks the moment floor friction, robot weight, or motor delay changes (error 0.456).",
                    "Lab 08: A calm 50 Hz RL brain commanding a 500 Hz joint reflex across varied simulator physics cuts error nearly 3× (to 0.156).",
                    "Honest boundary: rigid walking crosses from sim to real today; handling soft cloth, cables, and heavy wear still needs real touch data.",
                ],
            ),
            p8["sources"],
        )
    )

    # Slide 15: End-to-End 8-Pillar Synthesis Matrix
    syn_rows = "".join(
        f'<tr><td><b>P{p["num"]}</b> · {esc(p["short_title"])}</td>'
        f'<td>{esc(p["limit_label"])}</td>'
        f'<td>{esc(labs[p["lab_id"]]["takeaway"][:118])}…</td></tr>'
        for p in PILLARS
    )
    slides_html.append(
        slide_shell(
            14,
            '<div class="dk-body-full">'
            '  <table class="dk-table">'
            '    <thead><tr><th>Pillar</th><th>Fundamental Limit</th><th>Verified Zero-GPU Lab Proof</th></tr></thead>'
            f'    <tbody>{syn_rows}</tbody>'
            '  </table>'
            '</div>',
            "All 8 labs verified deterministically via python3 labs/run_all_labs.py",
        )
    )

    # Slide 16: Six Pre-Flight Production Gates
    gates = [
        ("1. Verify RL Is Needed", "Use supervised labels or classical control whenever actions do not change future states."),
        ("2. Air-Gap Verifiers + Macro-MCC", "Mount tests read-only outside sandboxes; reject rubber-stamp judges scoring 0.0 Macro-MCC."),
        ("3. Watch Empirical KL & Entropy", "Pair PPO clipping with KL early stopping so reused batches never drift off the cliff."),
        ("4. Match Hardware Clock Speed", "GBRL integer trees for 2 μs NICs; few-step flows for media; 50 Hz/500 Hz dual-clock for robots."),
        ("5. Warm-Start Classical Solvers", "Pair RL global intuition with exact/GPU local search (EARLI + cuOpt) for 15× speedups."),
        ("6. Separate Sim vs. Real Metrics", "Never blend simulation results with physical hardware; keep missing evidence drawn as gaps."),
    ]
    slides_html.append(
        slide_shell(
            15,
            '<div class="dk-body-full">'
            '  <div class="dk-card-grid">'
            + "".join(f'<div class="dk-card"><b>{esc(t)}</b><p>{esc(d)}</p></div>' for t, d in gates)
            + '  </div>'
            '</div>',
            "Production Engineering Checklist · Signal Desk First-Principles Standard",
        )
    )

    # Slide 17: 2026–2028 Open Research Frontier
    frontier = [
        ("1. Unhackable Verification Beyond Math & Code", "How do we build auditable verifiers for open-ended engineering, design, and science without collapsing back to Goodhart reward models?"),
        ("2. Token & Turn Credit at 100-Turn Horizons", "Scaling selective high-entropy token traces (S-trace, HAPO) and turn-level resets (reset-GRPO, MTPO) without critic memory blowup."),
        ("3. Deformable & Tactile Sim-to-Real", "Bridging cloth, cable, slip, and actuator wear where rigid-body domain randomization hits a hard physical wall."),
        ("4. Zero-Outage Live Online Adaptation", "Training directly on live datacenters and physical cells inside formal Signal Temporal Logic (STL) safety envelopes."),
    ]
    slides_html.append(
        slide_shell(
            16,
            '<div class="dk-body-full">'
            '  <div class="dk-card-grid-2">'
            + "".join(f'<div class="dk-card"><b>{esc(t)}</b><p>{esc(d)}</p></div>' for t, d in frontier)
            + '  </div>'
            '</div>',
            "2026–2028 Frontier Agenda · Synthesized from 6 SHA-256 pinned surveys",
        )
    )

    # Slide 18: Closing & Open Reproducible Course
    slides_html.append(
        slide_shell(
            17,
            '<div class="dk-body">'
            '  <div class="dk-col">'
            '    <p class="dk-lead">Every claim in this keynote is inspectable, reproducible on a laptop CPU in two seconds, and anchored to SHA-256 primary sources.</p>'
            '    <ul class="dk-list">'
            '      <li><b>Flagship Whitepaper:</b> 8 pillars · 40 deep 5-Why rungs · 3-Lens SOTA tables.</li>'
            '      <li><b>Zero-GPU Lab Suite:</b> <code>python3 labs/run_all_labs.py</code> (Labs 01–08).</li>'
            '      <li><b>NotebookLM Audio Kits:</b> 24 synced study docs &amp; podcast prompts.</li>'
            '      <li><b>Signal Desk Platform:</b> <code>https://sd-index.onrender.com/</code>.</li>'
            '    </ul>'
            '  </div>'
            f'  <div>{ILLUSTRATIONS["big_picture"][1]()}</div>'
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
  <title>NVIDIA RL for Real — 18-Slide Conference Keynote Deck (2026 SOTA)</title>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,400;0,600;1,400&amp;family=Source+Serif+4:ital,wght@0,400;0,600;1,400&amp;family=IBM+Plex+Sans+Condensed:wght@500;600&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap" />
  {style_block}
</head>
<body>
<header class="dk-bar">
  <span class="dk-title">Keynote Deck · NVIDIA RL for Real (2026 SOTA)</span>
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
