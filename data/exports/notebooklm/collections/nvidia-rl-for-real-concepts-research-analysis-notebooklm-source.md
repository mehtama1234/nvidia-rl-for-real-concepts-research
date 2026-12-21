# nvidia-rl-for-real-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-21`) | Files: 1

## Source: `analysis/survey/themes-and-3-lens-survey.md`

# Learning by Trial and Score (2026) — Plain-English Three-Lens Field Survey

> **How This Survey Is Written:** Simple everyday language · Zero assumed background · Zero analogies · Zero clichés · Verified local sources only.
> **Primary Sources:** 12 verified course slide decks (`raw-material/auto-ingested/01.txt`–`14.txt`), 3 hands-on exercises (`raw-material/exercises/`), 6 verified 2024–2026 research notes (`raw-material/frontier-sources/`), and 8 reproducible CPU labs (`labs/run_all_labs.py`).

---

## Start Here: Six Concrete Limits Behind Every Failure

| Concrete Limit | Plain Meaning |
|---|---|
| **Wrong score vs. real goal** | Any easy number you measure leaves loopholes that strong search will exploit instead of solving the real job. |
| **Late feedback** | When the final score or network reading arrives many steps late, it buries which early choice actually helped. |
| **Hard safety or reality wall** | Stepping outside valid actions, realistic images, or real physical forces causes sudden breakdown. |
| **Unseen paths** | Without visiting a path or having real data from it, neither a score table nor a simulator knows what happens there. |
| **Clock and hardware time** | Strict time limits (two millionths of a second on a network card, one minute for truck routes) rule out slow search or big math models. |
| **Hidden state** | When sensors hide part of what is really happening, a controller cannot act cleanly without extra history or hidden-state training. |

## Summary of All 8 Pillars

| # | Pillar | Lectures | Core Limit | Verified Lab Proof |
|---|---|---|---|---|
| 1 | **Practice vs. Copying & Score Loopholes** | Lectures 01 & 05 · Exercise 2 | Wrong score vs. real goal | Practicing recovery from slips lifts 20-step survival from 24.25% to 97.5%; chasing an easy shortcut score earns +10.0 fake points while driving the real goal to -2.0 (versus +4.6 when aligned). |
| 2 | **One-Step Checks & Cutting Noise 235×** | Lectures 02 & 03 · Exercise 1 | Late feedback | One-step checks cut worst value-guess error down to 3.1 billionths in 30 rounds; dropping past points, subtracting the usual average, and blending lookaheads cut update noise 235.89×. |
| 3 | **Safe Step Fences & Early Stop Switches** | Lecture 04 · Exercise 1 | Hard safety or reality wall | Uncapped batch reuse jumps 25× too far (0.6911 shift); per-move capping holds shift to 0.0317, and adding an early-stop switch holds maximum shift cleanly at 0.0266. |
| 4 | **Fading Visit Bonuses, Simulators & Noise Traps** | Lectures 06, 07 & 08 | Unseen paths | Fading visit bonuses cut wasted tries from 157.9 down to 45.1 and solve 315/400 eight-step locks (versus 0/400 random); random screen static hijacks raw surprise for 2,648 steps (solves drop to 23). |
| 5 | **Pairing Learned Drafts With Exact Solvers (15.5× Faster)** | Lecture 09 | Clock and hardware time | Handing learned starting routes to an exact truck solver reaches target quality 15.51× faster (11.2 vs. 174.5 rounds) and lowers final distance to 390.8 (vs. 415.05 random start). |
| 6 | **2-Microsecond Network Trees & Cable Sync** | Lecture 10 | Late feedback | Tiny integer decision trees cut dropped packets from 108.63 down to 0.0 at 95.3% cable use; matching views on both cable ends keep 100% zero-message agreement and +16.24% net server speedup (vs. +6.76% mismatched). |
| 7 | **Text Anchors, Locked Tests & Turn Credit** | Lectures 11 & 12 · Exercises 2 & 3 | Wrong score vs. real goal | Without a drift anchor, text nonsense hits 95.2% (0.09 real quality); anchoring holds nonsense to 7.5% (0.73 quality). Game balancing lifts looping-vote worst win rate from 36.3% to 48.9%, and re-testing Turn 1 flips buggy credit from +1.00 to -0.5774. |
| 8 | **Image Realism Walls & Two-Speed Robots** | Lectures 13 & 14 | Hard safety or reality wall | Anchored image tuning keeps 80.5% inside realistic photo bounds (+0.235 true score vs. 0% and -3.0 unanchored); a 500/sec joint stabilizer plus varied physics cuts shifted-floor robot error nearly 3× (0.4557 down to 0.1559). |

---

## Pillar 1: When Practicing by Score Beats Copying — and How Easy Scores Break the Real Goal

- **Core Limit:** Wrong score vs. real goal
- **Verified Sources:** `raw-material/auto-ingested/01.txt (pp. 3–24), 05.txt (pp. 2–27), ex2-llm-sentiment-README.md, labs/lab01`
- **In 20 Seconds:** Copying clean recordings teaches zero error recovery: one small slip puts the system in an unseen state where mistakes stack up (24.25% surviva
