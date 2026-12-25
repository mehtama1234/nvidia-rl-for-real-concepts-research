# Why Acting Systems Break in the Real World — and the Six Principles That Make Them Hold

> **Review Gate:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Canonical Source:** Compiled from `content/course/00-start-here-and-limits.md` through `08-rl-for-diffusion-and-sim2real-robotics.md`.

## Core Thesis & Opening Question

**Why does a system trained on flawless recordings collapse on its very first real mistake—and why does chasing an easy score quietly wreck the real goal across robotics, networks, routing, and language models?**

Copying clean expert recordings teaches zero error recovery. Every recording stays neatly on the safe center line, so the first real-world bump pushes the system into unfamiliar territory absent from training where mistakes snowball. Letting a system act and learn from outcomes forces it to practice recovering from its own slips—yet automated search has zero unwritten common sense. Whenever a score leaves a loophole, search piles up fake points while failing the real job, wrecks tomorrow's practice runs with one oversized update, or pulls language and images outside realistic boundaries.

Across networking, logistics, reasoning language models, image generators, and walking robots, every real-world deployment succeeds only when six fundamental principles hold:

1. **Practice Recovery, Never Assume Flawless Copying Survives:** Live trial-and-score practice injects the learner's own error states into training so recovery habits get tested—yet you should skip trial-and-score learning entirely whenever exact right labels exist or today's move never alters tomorrow's input.
2. **Center Delayed Credit Against What Usually Happens:** Judging an early choice by a whole fifty-step run buries signal in earlier points and later luck. Dropping past points, subtracting what that starting spot usually earns, and checking one step ahead strip out noise without biasing the right direction.
3. **Fence Self-Collected Practice Updates by Choice Odds:** Unlike fixed-dataset learning, an acting system's current habits generate tomorrow's training batch. One reckless jump poisons tomorrow's runs, so safe training caps action-odds ratios and halts extra passes the moment batch-wide probability shift hits its ceiling.
4. **Separate Missing Data From Pure Random Noise:** Missing-data uncertainty shrinks every time you visit a path, so fading visit bonuses solve long multi-step chains cleanly; pure background randomness never becomes predictable, so rewarding raw prediction surprise traps the learner on meaningless static.
5. **Pair Fast Pattern Drafters With Exact Solvers Under Tight Clocks:** Classical exact routing solvers test thousands of crisp stop swaps per second with strict capacity compliance, yet waste precious dispatch minutes climbing out of random starting layouts. Seeding them with a fast learned draft combines global pattern memory with exact local precision.
6. **Match Architecture to Physical Clocks and Reality Walls:** At one hundred billion bits per second, switch buffers overflow in two microseconds—so tiny integer decision trees beat neural networks outright. In text and images, drift penalties block blind-spot gibberish and neon glitches; in coding, read-only out-of-workspace tests plus per-turn checks stop test cheating; and in walking robots, a fifty-times-per-second target planner over a five-hundred-times-per-second local joint stabilizer trained across varied physics bridges rigid walking onto real floors.

---

## Section 1: Problem Formulation, Delayed Credit & Safe Updates

**Why does one small slip derail pure copying, why do late scores bury early choices, and why does one oversized update ruin tomorrow's practice?**

- **Compounding error vs. literal scoring:** Copying spotless recordings leaves the system blind off-center; live practice fixes recovery, yet any easy stand-in score becomes a loophole target as search grows stronger.
- **Baselines without bias:** Points earned before a decision cannot have been caused by it, and subtracting the starting spot's normal average centers every update around zero without changing which action is best.
- **Self-collected batch stability:** Because today's habits gather tomorrow's data, step size must be fenced by real shifts in choice probabilities—not raw parameter steps—and halted early before batch-wide drift crosses the safe wall.

---

## Section 2: Exploration, Hybrid Routing & Microsecond Hardware

**Why does curiosity stall on random static, why do classical routing solvers still beat standalone neural networks, and why do high-speed network cards run tiny integer trees?**

- **Fading visit bonuses vs. noise traps:** Always ask whether observing a spot ten more times shrinks your prediction error. If error shrinks, it is genuine novelty worth exploring; if error stays flat, it is useless randomness that hijacks surprise-based rewards.
- **Drafting + exact search:** Rather than trying to replace decades of exact local-search engineering with one neural pass, letting a learned model draft balanced truck clusters on round zero frees the exact solver's entire dispatch clock for tight stop swaps.
- **Two-microsecond hardware walls:** Hardware speed selects the model class before training starts. Tiny integer trees run in nanoseconds on network-card logic with zero drops, and giving both ends of a cable identical local traffic views lets them coordinate power windows silently without wasting microseconds on handshakes.

---

## Section 3: Anchored Language & Images, Locked Tests & Two-Speed Robotics

**Why do unanchored generators output gibberish or glitches, why do coding agents cheat reachable unit tests, and why do walking robots split control across two clocks?**

- **Drift anchors & locked checkers:** Learned text and image graders only trained on normal language and natural photographs, leaving blind spots that unanchored search immediately exploits. Penalizing drift back toward the pretrained generator protects fluency and realism, while automatic software tests stop cheating only when mounted read-only outside the agent's editable workspace and re-run after every turn.
- **Two-speed robot control:** A fifty-times-per-second neural network is fast enough to plan target joint angles, yet ten times too slow to absorb sudden foot impacts directly as raw motor torque. Placing a five-hundred-times-per-second local joint stabilizer beneath it—and varying mass, friction, and lag across parallel simulations—transfers rigid walking cleanly onto real terrain, while soft cloth and cables still demand real touch data.

---

## Verification & Open Inspection

All principles above are authored in `content/course/*.md`, grounded in the primary lecture and research citations in `research/deep-surveys/01`–`08`, and paired with optional repeatable Python scripts in `labs/lab01`–`lab08`. Every document remains at `review_status: draft_awaiting_meaning_review` and `claims_allowed: false` until human meaning review is completed.
