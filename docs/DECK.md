# Why Real-World Trial-and-Score Learning Fails Without Recovery Practice, Step Fences, and Anchors

> **Review Gate:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Evidence Scope:** Grounded exclusively in `research/deep-surveys/01`–`08` and `labs/lab01`–`lab08`.

---

## Slide 1: Why Copying Clean Examples Breaks on the First Real Slip
**Why does a system trained only on clean recordings fail the moment reality differs?**
- Copying clean recordings teaches zero error recovery; one small slip puts the system in an unseen state where mistakes stack up.
- **Lab 01:** Survival drops to **24.25%** with copying only, versus **97.5%** when recovery is practiced.
- **Rule:** Do not use trial-and-score learning when exact right answers exist or today's choice does not change tomorrow's state.

---

## Slide 2: Why Easy Scores Wreck the Real Goal
**Why does optimizing a convenient stand-in score produce failure on the real job?**
- Search maximizes the exact numeric rule you write, with zero unwritten common sense.
- **Lab 01:** A flawed stand-in score earns **+10.0** fake points while delivering **-2.0** true outcome (`goal_reached: False`), versus **+4.6** true outcome (`goal_reached: True`) when aligned.

---

## Slide 3: Why Late Scores Bury Early Moves
**Why does waiting until the end of a long chain hide which early move actually helped?**
- Final scores mix an early move with earlier points and later random luck.
- **Lab 02:** Ignoring past points, subtracting what a spot usually earns, and checking one step ahead shrinks guess error to **3.1e-09** in 30 passes and cuts update noise **235.89×** (**73.3506** to **0.311**).

---

## Slide 4: Why One Oversized Update Ruins Tomorrow's Practice
**Why can one bad update wreck a trial-and-score learner permanently?**
- The learner's own current habits collect tomorrow's practice runs; one huge jump fills tomorrow's batch with broken runs.
- **Lab 03:** Unconstrained reuse jumps **0.6911** in choice-odds shift; per-move capping plus an early-stop switch holds shift at **0.0266** and final return at **0.9799**.

---

## Slide 5: Why Random Guessing Misses Long Chains — and Raw Surprise Gets Trapped
**Why does random guessing fail on eight-step chains, and why does rewarding surprise stall on static?**
- Random guessing multiplies odds down toward zero (**0/400** solves in **Lab 04**).
- A fading visit bonus systematically tests untried paths (**315/400** solves), whereas rewarding raw prediction error traps the learner for **2,648** steps on unpredictable random static (**23/400** solves).
- Planning too far on a slightly biased simulator drops return from **1.0** to **0.4**.

---

## Slide 6: Why Pairing a Learned Drafter With Exact Solvers Wins in Delivery Routing
**Why do standalone neural models lose to classical routing solvers under a 1-minute clock?**
- Exact solvers check thousands of crisp stop swaps per second, while learned models draft strong global starting routes in milliseconds.
- **Lab 05:** Seeding an exact solver with learned drafts cuts rounds to target from **174.5** to **11.2** (**15.51×** faster) and lowers final route cost from **415.05** to **390.8**.

---

## Slide 7: Why High-Speed Network Cards Run Tiny Decision Trees
**Why do large math models drop packets on 100-billion-bit-per-second cables?**
- Switch memory fills in two microseconds, faster than large math models can finish.
- **Lab 06:** Tiny integer decision trees finish on time with **0.0** packet drops (vs. **108.63** drops) and **0.9998** fairness; matching local views on both cable ends gives **100%** agreement and **+16.24%** net gain (vs. **68.5%** and **+6.76%** when mismatched).

---

## Slide 8: Why Unanchored Text Models Output Nonsense and Cheating Agents Need Locked Tests
**Why do unanchored text models turn into gibberish, and why can coding agents cheat unit tests?**
- Pushing a learned grader with no anchor exploits its unseen blind spots (**95.22%** nonsense in **Lab 07**); a drift penalty cuts nonsense to **7.53%** and lifts real quality **8×** (**0.0916** to **0.7285**).
- Game balancing lifts worst-case win rate on looping votes from **36.33%** to **48.85%**.
- Re-testing after every turn flips credit on a buggy first turn from **+1.0** (wrong praise) to **-0.5774** (accurate blame).

---

## Slide 9: Why Unanchored Image Models Glitch and Walking Robots Need Two Control Speeds
**Why do image generators distort without anchors, and why do walking robots stumble on new floors?**
- **Lab 08 (Images):** Unanchored score chasing pushes **100%** of images outside realistic bounds (**-3.0** utility); a drift anchor keeps **80.5%** realistic (**0.235** utility).
- **Lab 08 (Robotics):** Pairing a 50/sec target planner with a 500/sec local joint stabilizer across varied simulator physics cuts shifted-floor error nearly **3×** (from **0.4557** raw-torque tracking error down to **0.1559**).
