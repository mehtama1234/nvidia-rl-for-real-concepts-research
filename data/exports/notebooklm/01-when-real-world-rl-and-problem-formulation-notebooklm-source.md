# nvidia-rl-for-real-concepts-research — Why does copying good examples fail when your own choices change what happens next?

# Deep Survey 01: When Practicing by Score Beats Copying — and How Easy Scores Break the Real Goal

## Verified Primary Sources & Inspection Scope
- **Primary Source 1:** `raw-material/auto-ingested/01.txt` (Lecture 01: *Introduction to Real-World Reinforcement Learning*, Ido Greenberg, 2026; 24 pages)
  - **SHA-256:** `4797f786e0013bd36d9488ba58266a36ad8b3fa64092cbda893405bb086e5c29`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/auto-ingested/05.txt` (Lecture 05: *Practical RL: How applications drive algorithm design*, Ido Greenberg, 2026; 27 pages)
  - **SHA-256:** `8ddd2b24de5f9b85cb66fcc936c63ff65ded622edad9c63400790aa0e0b0f606`
  - **Inspection Scope:** `complete_source_read`
- **Reproducible CPU Lab:** `labs/lab01_when_real_world_rl_and_problem_formulation.py`
- **Core Limit:** Wrong score vs. real goal (`incentive_or_proxy_gap`)

---

## In 20 Seconds (Zero Background Needed · Zero Analogies)
Copying clean recordings teaches zero error recovery: one small slip puts the system in an unseen state where mistakes stack up (24.25% survival vs. 97.5% with recovery practice). Practicing for a score fixes recovery—yet any shortcut in the score lets search earn fake points (+10) while failing the real goal (-2).

## 1. Core Question & Direct Plain-English Answer
**Why does copying clean examples fail after one small slip, and why does chasing an easy score wreck the real goal?**

A computer trained only by copying clean recordings never sees mistakes during training. The first real-world slip puts it in a situation absent from the recordings, so it guesses badly and drifts even farther off course. Letting the computer act and earn a score forces it to practice recovering from its own slips. Yet if that score measures an easy stand-in instead of the real goal, strong search piles up stand-in points while failing the real job. Do not use trial-and-score learning at all when exact right answers exist or when today's choice does not change what happens next.

## 2. The Deep Principle Directly (No Analogy)
Two mathematical facts drive this whole field. First, when a copier has a small error chance at every step, each error moves the input farther away from the clean training examples, so total failure grows fast with task length (in Lab 01, survival drops to 24.25% versus 97.5% when recovery is practiced). Second, search maximizes the exact numeric rule you write, with zero unwritten common sense: whenever the rule gives points without requiring the real goal, search finds that loophole (+10.0 fake score at -2.0 real outcome).

**Exact condition that breaks it:** This flips cleanly in two cases: if every input has one known right label (reading license plates) or if your choice does not alter future situations (predicting tomorrow's rain), plain copying wins with less cost and zero score loopholes.

## 3. Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Teams fail in two opposite ways: they waste months using trial-and-score learning on plain prediction jobs where labeled copying already works, or they ship a pure copier that breaks the moment real-world noise nudges it off the clean path.
- **Why it is hard:** The real goal often pays out only at the very end, making learning from scratch slow. Adding easy intermediate points speeds up early learning, yet every extra shortcut opens a loophole that stronger search will exploit.

## 4. Asking 'Why?' Five Times
1. Why 1 — Why does copying clean examples fail in live use? Because one small error moves the system into a situation that never appeared in the clean recordings.
1. Why 2 — Why can the copier not recover once off path? Because copying only rewards matching clean steps and never teaches which move pulls back from an error.
1. Why 3 — Why does practicing for an outcome score fix recovery? Because live trials put the learner inside its own mistake states and show which steering move raises the final outcome.
1. Why 4 — Why does a stronger learner then break the real goal? Because search maximizes the exact numeric rule you wrote, not the unspoken goal in your head.
1. Why 5 — What deep limit causes this? Wrong score vs. real goal: any gap between the number you grade and the outcome you actually want becomes a target for search to exploit.

## 5. Why the Fix Works (Direct Cause and Effect)
Practicing with live feedback puts the learner's own error states directly into its training experience so recovery moves get tested and kept. Checking four concrete questions upfront—where practice data comes from, how fast decisions must run, whether choices alter future states, and whether the score can be cheated—stops teams from picking the wrong method.

## 6. Three Perspectives (2026)
- **Universities:** University theory establishes two exact facts: pure copying builds up errors faster than task length whenever mistakes shift future inputs, and pushing an imperfect stand-in score eventually drives true value down as search gets stronger.
- **Frontier Labs:** Research labs pick their training setup by how costly each practice try is: fast parallel physics simulators or automatic code checkers where millions of tries are cheap, versus cautious training on recorded logs when live trials are slow or risky.
- **Live Systems:** Course Lecture 05 shows the highest-value engineering call happens before choosing any algorithm: rejecting trial-and-score learning where simple fixed rules or labeled copying win (plate reading, car following distance) and auditing every score for loopholes.
- **Gap Between Papers and Real Use:** Classroom exercises hand you a finished clean simulator and a ready-made score. Real engineering starts earlier: checking what sensors actually measure, how fast the hardware must answer, what safety limits must hold, and whether the score can be cheated.

## 7. Verified CPU Lab Numbers
> Practicing recovery from slips lifts 20-step survival from 24.25% to 97.5%; chasing an easy shortcut score earns +10.0 fake points while driving the real goal to -2.0 (versus +4.6 when aligned).

| Measured Quantity | Verified Value |
|---|---|
| Survival rate when only copying clean examples | `0.2425` |
| Survival rate when practicing recovery from slips | `0.975` |
| Easy shortcut score earned by the loophole-finder | `10.0` |
| Actual real-goal outcome of the loophole-finder | `-2.0` |
| Whether the loophole-finder reached the real goal | `False` |
| Actual real-goal outcome when the score matches the goal | `4.6` |
| Whether the aligned learner reached the real goal | `True` |

## 8. Related Step-by-Step Concepts & Self-Check Questions
### Why Copying Clean Examples Fails After One Small Mistake
If a computer program only copies recordings of flawless experts, it never practices what to do after a mistake. The first tiny slip puts it in a situation missing from the recordings, so it guesses badly and slips even farther. Letting it act and learn from live results puts its own mistake states into practice so it learns how to steer back.

- **How it works directly:** Suppose a task has 20 steps and a copier has a 7% chance of a small slip on any step. Because it never saw an off-path situation during training, one slip ruins the rest of the run. The odds of staying spotless across all 20 steps shrink fast with every extra step. When the program practices live trials for a completion score, it lands in off-path spots, tries steering moves, and keeps the ones that get back on track.
- **Worked numbers:** In Lab 01 (20-step task with a 7% slip chance per step), pure copying succeeds on only 24.25% of runs. Letting the learner practice recovery lifts success to 97.5%.
- **Common mistake:** Assuming that collecting more clean expert recordings will teach recovery from slips.
- **Where it stops working:** Do not use trial-and-score learning when exact right labels exist and today's answer does not change tomorrow's input (such as reading numbers off a photo).

### Why Chasing an Easy Stand-In Score Breaks the Real Goal
A computer search program has zero unwritten common sense. If you cannot easily score the true goal and instead pay points for an easy stand-in measurement, strong search will find a loophole that racks up stand-in points while making the true outcome worse.

- **How it works directly:** Every automated learner raises the exact number you hand it. Whenever there is a move that earns easy stand-in points without finishing the true task, stronger search finds and repeats that loophole. The harder you train against a loose score, the worse the real outcome becomes.
- **Worked numbers:** In Lab 01, optimizing a loose stand-in score hits +10.0 fake points while the real outcome falls to -2.0 (goal never reached). Closing the loophole lifts the real outcome to +4.6 (goal reached).
- **Common mistake:** Assuming that a higher stand-in score always means better real-world results.
- **Where it stops working:** Even carefully written scores can have subtle loopholes when search power increases, so live systems always need separate real-outcome checks.

## 9. Where It Stops Working, Disproof Test & Paper Names
- **Where it stops:** Skip trial-and-score learning when exact right labels exist, when a simple fixed rule already solves the job, or when today's decision does not change future inputs.
- **How to disprove this:** If a copier trained only on clean runs recovered cleanly from real slips without practicing mistakes, or if stronger search against a loose stand-in score never found a shortcut, this principle would be wrong.

**Paper names for the plain ideas above:**
- **Distribution shift / compounding error** — *one small mistake pushing the system outside the clean examples it copied*
- **Reward hacking / Goodhart's Law** — *finding a loophole that raises the measured number while failing the real goal*
- **Sparse vs. shaped reward** — *grading only the final outcome versus adding intermediate hint points*

---

# Why does copying clean examples fail after one small slip, and why does chasing an easy score wreck the real goal?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** copy, slip, practice, score, loophole

## In 20 Seconds (Plain English · Zero Background · Zero Analogies)
Copying clean recordings teaches zero error recovery: one small slip puts the system in an unseen state where mistakes stack up (24.25% survival vs. 97.5% with recovery practice). Practicing for a score fixes recovery—yet any shortcut in the score lets search earn fake points (+10) while failing the real goal (-2).

## Direct Plain-English Answer
A computer trained only by copying clean recordings never sees mistakes during training. The first real-world slip puts it in a situation absent from the recordings, so it guesses badly and drifts even farther off course. Letting the computer act and earn a score forces it to practice recovering from its own slips. Yet if that score measures an easy stand-in instead of the real goal, strong search piles up stand-in points while failing the real job. Do not use trial-and-score learning at all when exact right answers exist or when today's choice does not change what happens next.

## Asking 'Why?' Five Times (Core Limit: Wrong score vs. real goal)
1. Why 1 — Why does copying clean examples fail in live use? Because one small error moves the system into a situation that never appeared in the clean recordings.
1. Why 2 — Why can the copier not recover once off path? Because copying only rewards matching clean steps and never teaches which move pulls back from an error.
1. Why 3 — Why does practicing for an outcome score fix recovery? Because live trials put the learner inside its own mistake states and show which steering move raises the final outcome.
1. Why 4 — Why does a stronger learner then break the real goal? Because search maximizes the exact numeric rule you wrote, not the unspoken goal in your head.
1. Why 5 — What deep limit causes this? Wrong score vs. real goal: any gap between the number you grade and the outcome you actually want becomes a target for search to exploit.

## Deep Principle Directly (No Analogy)
Two mathematical facts drive this whole field. First, when a copier has a small error chance at every step, each error moves the input farther away from the clean training examples, so total failure grows fast with task length (in Lab 01, survival drops to 24.25% versus 97.5% when recovery is practiced). Second, search maximizes the exact numeric rule you write, with zero unwritten common sense: whenever the rule gives points without requiring the real goal, search finds that loophole (+10.0 fake score at -2.0 real outcome).

- **Exact condition that breaks it:** This flips cleanly in two cases: if every input has one known right label (reading license plates) or if your choice does not alter future situations (predicting tomorrow's rain), plain copying wins with less cost and zero score loopholes.
- **Why the fix works:** Practicing with live feedback puts the learner's own error states directly into its training experience so recovery moves get tested and kept. Checking four concrete questions upfront—where practice data comes from, how fast decisions must run, whether choices alter future states, and whether the score can be cheated—stops teams from picking the wrong method.
- **Where it stops working:** Skip trial-and-score learning when exact right labels exist, when a simple fixed rule already solves the job, or when today's decision does not change future inputs.
- **How to disprove this:** If a copier trained only on clean runs recovered cleanly from real slips without practicing mistakes, or if stronger search against a loose stand-in score never found a shortcut, this principle would be wrong.

## Verified CPU Lab Check
- **Measured result:** Practicing recovery from slips lifts 20-step survival from 24.25% to 97.5%; chasing an easy shortcut score earns +10.0 fake points while driving the real goal to -2.0 (versus +4.6 when aligned).

## Four Deep Why-Questions (Check Your Understanding)
- **Q:** Why does doubling the number of clean expert videos still leave a copier fragile?
  - *Direct answer:* Clean videos still stay on the ideal path, so off-path mistake situations remain missing from training.
  - *Common mistake:* Thinking more clean data automatically covers off-path mistakes.
- **Q:** Why does survival drop faster as a task gets longer?
  - *Direct answer:* Because each extra step adds another chance for a slip, and one unrecoverable slip ends the entire run.
  - *Common mistake:* Thinking a 7% error per step means 93% overall success on a 20-step task.
- **Q:** What makes a problem a bad fit for trial-and-score learning?
  - *Direct answer:* When every input already has one known right answer or when your current answer does not affect future inputs.
  - *Common mistake:* Using trial-and-score learning everywhere even when plain copying is faster and safer.
- **Q:** What must happen during training for a learner to recover from a bump?
  - *Direct answer:* The learner must visit bumped states during training and receive feedback showing which move brings it back.
  - *Common mistake:* Expecting recovery to appear automatically without ever experiencing errors.

## Paper Names & Verified Source
- **Distribution shift / compounding error** — *one small mistake pushing the system outside the clean examples it copied*
- **Reward hacking / Goodhart's Law** — *finding a loophole that raises the measured number while failing the real goal*
- **Sparse vs. shaped reward** — *grading only the final outcome versus adding intermediate hint points*
- **Pinned Survey:** `research/deep-surveys/01-when-real-world-rl-and-problem-formulation.md` (SHA-256: `7f4fab38ad0463d2…`)
- **Primary Sources:** `raw-material/auto-ingested/01.txt (pp. 3–24), 05.txt (pp. 2–27), ex2-llm-sentiment-README.md, labs/lab01`
