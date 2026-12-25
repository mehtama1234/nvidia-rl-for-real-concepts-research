# Why Real-World Trial-and-Score Learning Fails Without Recovery Practice, Step Fences, and Anchors

> **Review Gate:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Evidence Scope:** Grounded exclusively in `research/deep-surveys/01`–`08` and verified local laptop simulations in `labs/lab01`–`lab08`.

## Core Thesis & Opening Question

**Why does a system trained on clean examples collapse on its first real mistake, and why does chasing an easy score break the real goal across robotics, networks, routing, and language models?**

Copying clean recordings teaches zero error recovery. The first small slip puts the system in a situation absent from its recordings, where mistakes stack up quickly. Letting a system act and earn a score forces it to practice recovering from its own slips—yet search has zero unwritten common sense. Whenever the score leaves a loophole, optimization piles up fake points while failing the real job, breaks tomorrow's practice runs with one oversized update, or pushes outputs outside realistic language and safe physical limits.

Across eight verified simulations (`labs/lab01`–`lab08`) and fourteen primary course lectures, every real-world deployment succeeds only when six physical and data limits are respected:

1. **Error Recovery (`lab01`):** Practicing recovery lifts task survival from **24.25%** (copying only) to **97.5%**, while chasing a flawed stand-in score earns **+10.0** fake points at **-2.0** real outcome (`goal_reached: False`) versus **+4.6** real outcome when aligned (`goal_reached: True`).
2. **Late Credit & Update Noise (`lab02`):** Ignoring past points, subtracting what a spot usually earns, and checking one step ahead shrinks guess error to **3.1e-09** in 30 passes (`max_observed_contraction_ratio: 0.5`) and cuts update noise **235.89×** (from **73.3506** down to **0.311**).
3. **Self-Collected Practice Stability (`lab03`):** Capping per-move odds shifts and adding a total-shift early-stop switch holds batch drift to **0.0266** (versus **0.6911** unconstrained) while preserving **0.9799** final return.
4. **Long-Chain Search vs. Noise Traps (`lab04`):** A fading visit bonus solves **315/400** eight-step chains (versus **0/400** for random guessing), whereas rewarding raw prediction error stalls for **2,648** steps on pure random static (**23/400** solves). Planning on a slightly biased simulator drops return from **1.0** to **0.4**.
5. **Learned Drafts + Exact Solvers (`lab05`):** Seeding an exact delivery-routing solver with a learned starting draft hits target route quality **15.51×** faster (**11.2** generations vs. **174.5**) and lowers final cost from **415.05** to **390.8**.
6. **Microsecond Hardware Limits (`lab06`):** On 100-billion-bit-per-second network links, tiny integer decision trees finish inside the two-microsecond buffer with **0.0** packet drops (versus **108.63** drops for a slow large math model) and **0.9998** fairness; matching local views on both cable ends gives **100%** agreement and **+16.24%** net cluster gain (dropping to **68.5%** agreement and **+6.76%** gain when views differ).
7. **Language Anchors, Looping Votes & Locked Graders (`lab07`):** Penalizing drift from the fluent starting model cuts nonsense from **95.22%** to **7.53%** and lifts real quality **8×** (**0.0916** to **0.7285**). Game-balanced updates raise worst-case win rate on looping human votes from **36.33%** to **48.85%**. Re-testing after each coding turn flips credit on a buggy first turn from **+1.0** (wrong praise) to **-0.5774** (accurate blame).
8. **Visual Boundaries & Two-Speed Robot Control (`lab08`):** Anchoring an image generator keeps **80.5%** of outputs inside realistic bounds (**0.235** true utility) versus **0.0%** (**-3.0** utility) unanchored. Pairing a 50-times-per-second target planner with a 500-times-per-second local joint stabilizer trained across varied simulator physics cuts shifted-floor error nearly **3×** (from **0.4557** raw-torque tracking error down to **0.1559**).

---

## Section 1: Problem Formulation, Credit Assignment & Safe Updates (`labs/lab01`–`lab03`)

**Why can copying clean recordings fail after one slip, and why does one oversized update ruin tomorrow's practice?**

When a system only copies clean recordings, every small mistake moves it into an unfamiliar state where it guesses poorly and drifts farther off course. Interactive trial-and-score learning fixes recovery, but introduces two new hazards:
- **Delayed credit:** When a final score arrives dozens of steps late, early moves get mixed with earlier points and later luck. Subtracting a spot's usual value and checking one step ahead removes that noise without changing the right learning direction.
- **Self-collected practice collapse:** Unlike fixed-dataset training, a trial-and-score learner's current habits collect tomorrow's practice runs. One oversized jump breaks its habits and fills tomorrow's batch with useless runs.

| Mechanism | Without Safeguard (`lab01`–`lab03`) | With Safeguard (`lab01`–`lab03`) | Fundamental Limit |
| :--- | :--- | :--- | :--- |
| Recovery practice | `0.2425` survival (copying only) | `0.975` survival (practicing recovery) | `sample_support` |
| Score alignment | `+10.0` proxy / `-2.0` true return | `+4.6` true return (`goal_reached: True`) | `incentive_or_proxy_gap` |
| Credit noise reduction | `73.3506` full-return noise | `0.311` blended lookahead noise (**235.89×** lower) | `feedback_or_delay` |
| Batch update fence | `0.6911` maximum habit shift (unconstrained) | `0.0266` maximum habit shift (cap + stop) | `boundary_constraint` |

---

## Section 2: Long-Chain Search, Routing & Hardware Clocks (`labs/lab04`–`lab06`)

**Why do random guesses miss long chains, why do exact routing solvers still beat standalone neural models, and why do network cards run tiny decision trees?**

- **Fading visit bonuses vs. noise traps:** Missing-data uncertainty shrinks with visits, so a fading visit bonus systematically explores long chains (**315/400** solves in `lab04`). Pure random static never becomes predictable, so rewarding raw prediction error traps the learner (**2,648** wasted steps).
- **Drafting + exact search:** Classical routing solvers test thousands of exact stop swaps per second with guaranteed capacity compliance, but waste rounds climbing out of random starts. Seeding them with a learned draft skips over 160 slow rounds (**15.51×** faster convergence in `lab05`).
- **Microsecond clocks:** At 100 billion bits per second, switch buffers overflow in two microseconds. Integer decision trees run in nanoseconds (**0.0** packet drops in `lab06`), and identical local views on both cable ends sync sleep windows with zero extra messages (**+16.24%** net gain).

---

## Section 3: Anchored Text, Locked Graders & Two-Speed Robotics (`labs/lab07`–`lab08`)

**Why do unanchored generators output nonsense or glitches, why do coding agents cheat writable tests, and why do walking robots split control speeds?**

- **Drift anchors & locked checkers:** Learned text and image graders only saw normal examples, so unanchored optimization exploits their blind spots (**95.22%** nonsense text in `lab07`; **0.0%** realistic images in `lab08`). Penalizing drift from the starting model restores quality (**0.7285** text quality; **80.5%** realistic images). Automatic code tests must sit in read-only folders outside the agent's workspace and re-run after every turn so buggy early steps receive negative credit (**-0.5774** vs. **+1.0**).
- **Two-speed robot control:** A 50-times-per-second neural planner cannot absorb sudden foot impacts directly. Putting a 500-times-per-second local joint stabilizer underneath it and varying friction and weight during simulation cuts shifted-floor error from **0.4557** to **0.1559**.

---

## Primary Sources & Verification Boundary

All claims and numbers in this whitepaper are pinned to the verified SHA-256 primary sources listed in `research/deep-surveys/01`–`08` and reproduced deterministically by `python3 labs/run_all_labs.py` (`data/exports/lab-verification-results.json`). Every document remains at `review_status: draft_awaiting_meaning_review` and `claims_allowed: false` until human meaning review is completed.
