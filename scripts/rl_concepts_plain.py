"""Canonical re-export of all 16 core course concepts loaded directly from
content/course/01-*.md through 08-*.md. Zero duplicated prose in Python.
"""

from __future__ import annotations

from course_md_source import load_pillars_and_concepts

_, _, _, CONCEPTS_16_PLAIN = load_pillars_and_concepts()
