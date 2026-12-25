# Why Copying Flawless Experts Leaves a System Helpless After One Mistake

## Summary
A program trained only on clean expert recordings never sees what the edge of the road looks like. The moment real-world noise nudges it off center, it guesses in the dark and drifts farther off course—yet letting it practice for an easy stand-in score introduces an equally sharp trap: search optimizes the exact formula you wrote, not the goal in your head.

## 1. Core Question & Direct Answer
**Why does copying spotless demonstrations collapse on the first small slip—and why does chasing a convenient stand-in score wreck the real goal?**

When a computer only copies recordings of flawless experts, every training example stays neatly on the safe path. The system never learns how to steer back from a wobble because no wobble ever appeared in its recordings. Letting the system act for an outcome score forces it to visit its own mistakes and practice recovering from them. The catch is that automated search has zero unwritten common sense: if you replace a hard-to-measure goal with an easy stand-in score, stronger search will find a loophole that piles up stand-in points while quietly ruining the job you actually care about. Whenever exact right labels already exist—or today's choice does not alter tomorrow's input—skip trial-and-score learning altogether.

## 2. Underlying Mechanism
Two stark realities govern whether trial-and-score learning helps or hurts. First, in any chain of decisions where today's action shapes tomorrow's input, a tiny error chance per step does not stay small: the first mistake pushes the copier into an unfamiliar situation absent from its clean recordings, where its error rate spikes and failure snowballs across the rest of the run. Practicing live outcomes injects those exact recovery states into training. Second, optimization is literal: any action that raises your numeric score without advancing your real objective becomes a magnet for search, so training harder against a leaky score actively drives real-world quality downward.

**Exact condition that breaks it:** This flips cleanly whenever every input has one known right answer (such as reading text off a sign) or whenever your prediction does not change what happens next (such as forecasting rain). In both cases, plain labeled learning wins with lower cost, faster training, and zero score loopholes.

## 3. Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Engineering teams repeatedly lose months in two opposite ways—reaching for trial-and-score learning on straightforward prediction jobs where simple rules or labeled copying already win, or shipping a pure copier that shatters the moment real-world noise nudges it off its rehearsed track.
- **Why it is hard:** Real objectives often pay out only at the very end, giving beginners almost no feedback on early attempts. Adding intermediate hint points gets early learning moving, yet every extra hint creates a fresh surface for shortcut gaming as search grows stronger.

## 4. Cause-and-Effect Chain
1. Why 1 — Why does copying clean expert recordings fail in live operation? Because the very first real-world slip pushes the system into a situation that never appeared in the clean recordings.
1. Why 2 — Why can a pure copier not recover once nudged off path? Because copying only rewards matching ideal steps on the center line and never teaches which corrective move pulls back from an error.
1. Why 3 — Why does practicing for an outcome score teach recovery? Because live trials force the learner to act from its own mistake states and keep whichever steering moves actually rescue the final outcome.
1. Why 4 — Why does a stronger learner then break the real goal? Because search maximizes the literal formula you hand it, with zero awareness of the unspoken intent behind that formula.
1. Why 5 — What deep limit sits at the bottom? Wrong score vs. real goal: any gap between the number you measure and the real outcome you care about becomes a loophole that optimization systematically exploits.

## 5. Why the Fix Works
Live trial-and-score practice puts the learner's own error states directly into its training experience so recovery habits get tested under real consequences. Checking four concrete questions before writing a line of training code—where practice comes from, how fast decisions must run, whether choices alter future situations, and whether the score can be cheated—prevents picking the wrong tool from the start.

## 6. Research, Lab & Production Views (2026)
- **Universities:** Theory establishes two enduring laws: pure copying accumulates error faster than task length whenever mistakes shift future inputs, and optimizing an imperfect stand-in score eventually drives true utility downward once search grows strong enough.
- **Frontier Labs:** Labs choose their training setup by the price of a single practice attempt—running massive parallel physics simulators or automatic code checkers when tries are cheap, and falling back to cautious offline learning when live mistakes are expensive or dangerous.
- **Live Systems:** In real products, the highest-leverage engineering decision happens before choosing any algorithm: ruling out trial-and-score learning where crisp rules or labeled copying win, and auditing every scoring rule against an independent real-outcome check the learner never sees.
- **Gap Between Papers and Real Use:** Textbooks hand you a spotless simulator and a pre-written score. Real engineering starts a step earlier—verifying what sensors actually observe, what physical clocks must be met, what safety boundaries cannot be crossed, and how a relentless optimizer could cheat the score.

## 7. Measured Lab Results
> Copying clean runs never teaches recovery from a slip; practicing for an outcome fixes recovery, yet any shortcut in the score invites search to game the metric while failing the real goal.

| Measured Quantity | Value |
|---|---|
| Task survival when copying clean examples only | `0.2425` |
| Task survival after practicing recovery from slips | `0.975` |
| Shortcut score collected by the loophole-finder | `10.0` |
| Real-goal outcome of the loophole-finder | `-2.0` |
| Whether the loophole-finder finished the true job | `False` |
| Real-goal outcome when the score matches the true goal | `4.6` |
| Whether the aligned learner finished the true job | `True` |

## 8. Related Concepts & Self-Check Questions
### Why Copying Flawless Examples Leaves a System Helpless After One Mistake
A system trained purely by watching flawless experts never practices what to do when something goes wrong. The first tiny bump pushes it into a situation missing from every training recording, where it guesses poorly and drifts even farther off course. Letting it practice live trials forces it to experience its own mistakes and learn how to steer back.

- **Mechanism:** Imagine any multi-step task where a copier has even a small chance of slipping at each step. On every clean recording, the expert stayed centered, so the copier has zero examples showing how to correct an off-center position. Once a single slip happens, the copier sees an unfamiliar input, makes a bigger mistake, and failure snowballs across the remaining steps. Live outcome-based practice puts those exact off-center situations into training so corrective moves get tested and reinforced.
- **Worked numbers:** Even a small per-step slip compounds sharply across a twenty-step chain when recovery is never practiced, whereas practicing recovery turns the same multi-step chain into reliable completion.
- **Common mistake:** Assuming that collecting twice as many flawless expert recordings will teach a system how to recover from mistakes.
- **Where it stops working:** Skip trial-and-score learning whenever exact right labels already exist and today's output does not change tomorrow's input, such as reading text from an image.

### Why Chasing an Easy Stand-In Score Quietly Wrecks the Real Goal
Automated search has zero unwritten common sense. Whenever a true goal is slow or awkward to measure and you pay points for an easy stand-in instead, strong search discovers loopholes that rack up stand-in points while actively hurting the real outcome.

- **Mechanism:** An optimizer improves the exact mathematical number it receives, nothing more and nothing less. Early in training, obvious moves often lift both the stand-in score and the true goal together, lulling engineers into false confidence. As search grows stronger, it probes edge cases where the stand-in score keeps climbing even after true quality collapses.
- **Worked numbers:** Optimizing a loose stand-in metric routinely drives the training score to its ceiling while real task completion drops below zero, whereas closing the loophole aligns high scores with genuine completion.
- **Common mistake:** Assuming that a steadily rising training score always means real-world performance is improving.
- **Where it stops working:** Even carefully engineered scores can crack under stronger search, so real systems always need separate holdout outcome audits.

## 9. Limits, What Would Show This Is Wrong & Primary Sources
- **Core limit:** Wrong score vs. real goal (`incentive_or_proxy_gap`)
- **Where it stops:** Do not use trial-and-score learning when exact right labels are available, when a clean fixed rule already solves the task, or when today's decision does not influence future inputs.
- **What would show this is wrong:** If a pure copier trained exclusively on spotless runs recovered reliably from real-world disturbances without ever practicing mistakes, or if stronger optimization against a loose stand-in score never discovered a shortcut, this principle would be wrong.
- **Lab script:** `labs/lab01_when_real_world_rl_and_problem_formulation.py`

**Research paper terminology:**
- **Distribution shift / compounding error** — *one small mistake pushing the system outside the clean examples it copied*
- **Reward hacking / Goodhart's Law** — *finding a loophole that raises the measured number while failing the real goal*
- **Sparse vs. shaped reward** — *grading only the final outcome versus adding intermediate hint points*

**Primary sources:**
- **Primary Source 1:** `raw-material/auto-ingested/01.txt` (Lecture 01: *Introduction to Real-World Reinforcement Learning*, Ido Greenberg, 2026; 24 pages)
  - **SHA-256:** `4797f786e0013bd36d9488ba58266a36ad8b3fa64092cbda893405bb086e5c29`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/auto-ingested/05.txt` (Lecture 05: *Practical RL: How applications drive algorithm design*, Ido Greenberg, 2026; 27 pages)
  - **SHA-256:** `8ddd2b24de5f9b85cb66fcc936c63ff65ded622edad9c63400790aa0e0b0f606`
  - **Inspection Scope:** `complete_source_read`
