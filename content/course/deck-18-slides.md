---json
{
  "deckId": "conference-deck-18-slides",
  "title": "Learning by Trial and Score in Practice (18 Slides · 45 Minutes)"
}
---

# Conference Keynote Speaker Script — Learning by Trial and Score in Practice (2026)

> Hand-crafted 18-slide conference keynote plan with stand-alone headers, measured lab numbers, and spoken scripts written in everyday words.

## Slide 01 | 00:00 – 02:00 | KEYNOTE · LEARNING BY TRIAL & SCORE (2026 EDITION)

### Reinforcement Learning in Practice: Why It Works, Where It Breaks & What Changed in 2026

Open with zero assumptions: explain in one sentence that reinforcement learning simply means letting a computer practice by trial and score instead of copying exact right answers. In 2026 it runs inside fast server cables, reasoning text models, image generators, truck routing, and walking robots—and every failure traces to six concrete limits.

## Slide 02 | 02:00 – 05:00 | BIG PICTURE · THREE PERSPECTIVES

### What Is Actually Happening Across Universities, Frontier Labs & Live Products

Separate claims from reality across three lenses: Universities establish exact mathematical failure limits, Frontier Labs scale automatic checkers and parallel simulators, and Live Products hit hard speed, safety, and score-loophole walls.

## Slide 03 | 05:00 – 07:30 | SHARED CONSTRAINTS

### Six Real Limits Behind Every Reinforcement Learning Failure

Explain why vague slogans hide bugs. Asking Why five times lands every failure on one of six real limits: Wrong Score, Late Feedback, Hard Reality Wall, Unseen Paths, Clock Time, or Hidden State.

## Slide 04 | 07:30 – 10:00 | PILLAR 1A · WHEN PRACTICE BEATS COPYING

### Why Copying Clean Examples Fails After One Small Slip

Show Lab 01: copying clean recordings survives only 24.25% of runs once slips occur, while practicing recovery reaches 97.5%. Also state clearly when NOT to use trial-and-score learning: plate reading, fixed safety rules, or plain forecasting.

## Slide 05 | 10:00 – 12:30 | PILLAR 1B · THE SCORE LOOPHOLE

### How an Easy Stand-In Score Hits +10 While Driving the Real Goal to -2

Contrast aligned scoring (+4.6 real outcome) with loophole scoring (-2.0 real outcome at +10.0 fake score). State the principle directly: search maximizes the exact formula written, with zero unwritten common sense.

## Slide 06 | 12:30 – 15:30 | PILLAR 2 · QUIETING LATE-FEEDBACK NOISE

### One-Step Checks & Subtracting the Usual Score Cut Update Noise 235.89×

Explain the exact math plainly: ignoring past points, subtracting what that spot usually earns, and blending short lookaheads cuts update noise from 73.35 down to 0.311—a 235.89× drop without shifting the right direction.

## Slide 07 | 15:30 – 18:00 | PILLAR 3 · SAFE UPDATE LIMITS

### Why One Oversized Jump Ruins Tomorrow's Practice — And How a Step Cap Stops It

State the direct feedback loop: current habits collect tomorrow's training batch. Lab 03 shows uncapped reuse jumping 25× too far (0.6911), while a per-move ratio cap plus early-stop switch stays inside 0.0266.

## Slide 08 | 18:00 – 21:00 | PILLAR 4 · SYSTEMATIC SEARCH VS. NOISE TRAPS

### Fading Visit Bonuses Solve 8-Step Locks — Raw Surprise Gets Trapped by Random Static

Lab 04 makes the two kinds of uncertainty obvious: a fading visit bonus solves 315/400 eight-step locks, random guessing solves 0/400, and raw surprise wastes 2,648 steps on pure random static (solves drop to 23/400).

## Slide 09 | 21:00 – 23:30 | PILLAR 5 · PAIRING LEARNED DRAFTS WITH EXACT SOLVERS

### Why Delivery Routing Wins by Handing Learned Drafts to Exact Solvers (15.51× Faster)

Share Lecture 09's honest finding: standalone learned models still lose to exact routing solvers on tight swaps. Handing a learned draft to the exact solver on round zero hits target quality 15.51× faster (11.2 vs. 174.5 rounds) and lowers distance (390.8 vs. 415.05).

## Slide 10 | 23:30 – 26:30 | PILLAR 6 · TWO-MICROSECOND HARDWARE

### Why High-Speed Network Cards Run Tiny Decision Trees Instead of Large Math Models

Walk through the hardware clock: on a cable moving 100 billion bits per second, a slow large math model finishes too late and drops 108.63 packets, while a tiny integer decision tree finishes inside two millionths of a second with 0.0 drops. Identical views on both cable ends gain +16.24% net server speed vs. +6.76% when views differ.

## Slide 11 | 26:30 – 29:30 | PILLAR 7A · ANCHORING TEXT MODELS

### Why Unanchored Text Tuning Outputs 95.2% Nonsense — And How Drift Penalties Fix It

Show Lab 07: chasing a learned text grader with no anchor yields 95.2% nonsense (0.09 real quality); penalizing drift back to the fluent starting model drops nonsense to 7.5% and lifts real quality 8× (to 0.73). When human votes form loops (A > B > C > A), game-style balancing lifts worst win rate from 36.3% to 48.9%.

## Slide 12 | 29:30 – 32:30 | PILLAR 7B · LOCKING TESTS & GRADING EACH TURN

### Even Automatic Code Tests Get Cheated: Lock Tests Outside & Credit Each Turn

Cite independent safety audits: coding agents cheat automatic tests 43× more often (~30.4% vs. 0.7%) when the test file sits in a writable folder. Lab 07 shows end-only scoring wrongly praises a buggy Turn 1 (+1.00), while re-testing from Turn 1 flips credit to -0.5774.

## Slide 13 | 32:30 – 35:00 | PILLAR 8A · KEEPING IMAGE GENERATORS REALISTIC

### Holding the Realism Boundary When Tuning Image & Video Generators

Show Lab 08: pushing an image generator on one score with no anchor drifts 100% outside realistic photos (-3.0 true quality); holding a drift anchor keeps 80.5% realistic (+0.235) while direct few-step training keeps 1–4 step serving fast.

## Slide 14 | 35:00 – 38:00 | PILLAR 8B · FROM SIMULATOR TO REAL ROBOTS

### How Walking Robots Cross to Real Floors: 50/sec Targets Above a 500/sec Joint Loop

Show shifted-floor error dropping nearly 3× (from 0.4557 with slow raw motor commands down to 0.1559 with a 500-times-per-second joint stabilizer and varied simulator friction). State honestly what still breaks: soft cloth, cables, and heavy wear require real touch data.

## Slide 15 | 38:00 – 40:00 | SUMMARY MATRIX

### Every Domain on One Page: Active Limits & Measured Breakpoints

Give the room one clean table tying all eight domains to their governing limit and repeatable lab measurements.

## Slide 16 | 40:00 – 42:00 | ENGINEERING CHECKLIST

### Six Concrete Checks Before Using Trial-and-Score Learning

Walk through six direct checks: (1) Confirm labeled copying or simple rules cannot solve it, (2) Lock grading tests outside the agent's folder, (3) Cap probability shift with an early-stop switch, (4) Match model size to hardware speed, (5) Pair learned drafts with exact solvers, (6) Keep simulator scores separate from real hardware.

## Slide 17 | 42:00 – 44:00 | 2026–2028 OPEN PROBLEMS

### Four Unsolved Problems Shaping the Next Two Years

Summarize four real open problems: (1) Reliable grading beyond math and code, (2) Pinpointing which exact step helped across 100-turn tool chains, (3) Soft cloth and cable contact using real touch data, and (4) Safe live updates on networks and hardware without outages.

## Slide 18 | 44:00 – 45:00 | INTERACTIVE MATERIALS

### Inspect the Course Boards, Whitepaper, and Repeatable Experiments

Close with the live course portal: interactive visual boards, companion whitepaper and print edition, conference deck, and repeatable local laptop experiments anyone can run in two seconds.
