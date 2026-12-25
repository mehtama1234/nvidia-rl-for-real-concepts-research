"""Canonical re-export of course content loaded directly from content/course/*.md.

Zero prose is duplicated in Python: every whitepaper section, conference slide,
deep survey, and MML brief pulls directly from the hand-crafted Markdown files
under content/course/.
"""

from __future__ import annotations

from course_md_source import (
    load_pillars_and_concepts,
    load_slide_scripts,
    load_start_here,
)

START_HERE_PRIMER, SIX_LIMITS, METRIC_PLAIN_LABELS = load_start_here()
PILLARS, PLAIN_ENGLISH_20S, LAB_PLAIN_TAKEAWAYS, _CONCEPTS = load_pillars_and_concepts()
SLIDE_SCRIPTS = load_slide_scripts()
