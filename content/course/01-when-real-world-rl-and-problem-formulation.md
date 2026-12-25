---json
{
  "num": 1,
  "key": "p1",
  "slug": "01-when-real-world-rl-and-problem-formulation",
  "short_title": "Practice vs. Copying & Score Loopholes",
  "lectures": "Lectures 01 & 05 · Exercise 2",
  "glyph": "recovery",
  "glyph2": "proxy_trap",
  "limit": "incentive_or_proxy_gap",
  "limit_label": "Wrong score vs. real goal",
  "lab_id": "lab01_when_real_world_rl_and_problem_formulation",
  "everyday_words": ["copy", "slip", "practice", "score", "loophole"],
  "sources": "raw-material/auto-ingested/01.txt (pp. 3–24), 05.txt (pp. 2–27), ex2-llm-sentiment-README.md, labs/lab01",
  "lab_takeaway": "Practicing recovery from slips lifts 20-step survival from 24.25% to 97.5%; chasing an easy shortcut score earns +10.0 fake points while driving the real goal to -2.0 (versus +4.6 when aligned)."
}
---

# When Practicing by Score Beats Copying — and How Easy Scores Break the Real Goal

> Copying clean recordings teaches zero error recovery: one small slip puts the system in an unseen state where mistakes stack up (24.25% survival vs. 97.5% with recovery practice). Practicing for a score fixes recovery—yet any shortcut in the score lets search earn fake points (+10) while failing the real goal (-2).

## Core Question & Direct Answer

**Why does copying clean examples fail after one small slip, and why does chasing an easy score wreck the real goal?**

A computer trained only by copying clean recordings never sees mistakes during training. The first real-world slip puts it in a situation absent from the recordings, so it guesses badly and drifts even farther off course. Letting the computer act and earn a score forces it to practice recovering from its own slips. Yet if that score measures an easy stand-in instead of the real goal, strong search piles up stand-in points while failing the real job. Do not use trial-and-score learning at all when exact right answers exist or when today's choice does not change what happens next.

## Underlying Mechanism

Two mathematical facts drive this whole field. First, when a copier has a small error chance at every step, each error moves the input farther away from the clean training examples, so total failure grows fast with task length (in Lab 01, survival drops to 24.25% versus 97.5% when recovery is practiced). Second, search maximizes the exact numeric rule you write, with zero unwritten common sense: whenever the rule gives points without requiring the real goal, search finds that loophole (+10.0 fake score at -2.0 real outcome).

**Exact condition that breaks it:** This flips cleanly in two cases: if every input has one known right label (reading license plates) or if your choice does not alter future situations (predicting tomorrow's rain), plain copying wins with less cost and zero score loopholes.

## Why It Is a Problem & Why It Is Hard

- **Why it is a problem:** Teams fail in two opposite ways: they waste months using trial-and-score learning on plain prediction jobs where labeled copying already works, or they ship a pure copier that breaks the moment real-world noise nudges it off the clean path.
- **Why it is hard:** The real goal often pays out only at the very end, making learning from scratch slow. Adding easy intermediate points speeds up early learning, yet every extra shortcut opens a loophole that stronger search will exploit.

## Five-Why Chain

1. Why 1 — Why does copying clean examples fail in live use? Because one small error moves the system into a situation that never appeared in the clean recordings.
2. Why 2 — Why can the copier not recover once off path? Because copying only rewards matching clean steps and never teaches which move pulls back from an error.
3. Why 3 — Why does practicing for an outcome score fix recovery? Because live trials put the learner inside its own mistake states and show which steering move raises the final outcome.
4. Why 4 — Why does a stronger learner then break the real goal? Because search maximizes the exact numeric rule you wrote, not the unspoken goal in your head.
5. Why 5 — What deep limit causes this? Wrong score vs. real goal: any gap between the number you grade and the outcome you actually want becomes a target for search to exploit.

## Why the Fix Works

Practicing with live feedback puts the learner's own error states directly into its training experience so recovery moves get tested and kept. Checking four concrete questions upfront—where practice data comes from, how fast decisions must run, whether choices alter future states, and whether the score can be cheated—stops teams from picking the wrong method.

## Three Views (Universities, Frontier Labs, Live Systems)

- **Universities:** University theory establishes two exact facts: pure copying builds up errors faster than task length whenever mistakes shift future inputs, and pushing an imperfect stand-in score eventually drives true value down as search gets stronger.
- **Frontier Labs:** Research labs pick their training setup by how costly each practice try is: fast parallel physics simulators or automatic code checkers where millions of tries are cheap, versus cautious training on recorded logs when live trials are slow or risky.
- **Live Systems:** Course Lecture 05 shows the highest-value engineering call happens before choosing any algorithm: rejecting trial-and-score learning where simple fixed rules or labeled copying win (plate reading, car following distance) and auditing every score for loopholes.
- **Gap Diagnosis:** Classroom exercises hand you a finished clean simulator and a ready-made score. Real engineering starts earlier: checking what sensors actually measure, how fast the hardware must answer, what safety limits must hold, and whether the score can be cheated.

## Where It Stops & Disproof Check

- **Where it stops:** Skip trial-and-score learning when exact right labels exist, when a simple fixed rule already solves the job, or when today's decision does not change future inputs.
- **Disproof check:** If a copier trained only on clean runs recovered cleanly from real slips without practicing mistakes, or if stronger search against a loose stand-in score never found a shortcut, this principle would be wrong.

## Related Deep-Dive Concepts

### Why Copying Clean Examples Fails After One Small Mistake [interactive-recovery | u1 | 0]

- **Limit:** Wrong score vs. real goal
- **Plain answer:** If a computer program only copies recordings of flawless experts, it never practices what to do after a mistake. The first tiny slip puts it in a situation missing from the recordings, so it guesses badly and slips even farther. Letting it act and learn from live results puts its own mistake states into practice so it learns how to steer back.
- **Mechanism:** Suppose a task has 20 steps and a copier has a 7% chance of a small slip on any step. Because it never saw an off-path situation during training, one slip ruins the rest of the run. The odds of staying spotless across all 20 steps shrink fast with every extra step. When the program practices live trials for a completion score, it lands in off-path spots, tries steering moves, and keeps the ones that get back on track.
- **What changed:** Moved from copying fixed clean recordings to practicing live decisions for an outcome score.
- **Why it helps:** Live practice puts the learner's own mistake states into its training experience so recovery moves are tested and kept.
- **Why it matters:** Any multi-step task where today's action changes tomorrow's input needs error recovery, not just clean imitation.
- **Common mistake:** Assuming that collecting more clean expert recordings will teach recovery from slips.
- **Worked numbers:** In Lab 01 (20-step task with a 7% slip chance per step), pure copying succeeds on only 24.25% of runs. Letting the learner practice recovery lifts success to 97.5%.
- **Where it stops:** Do not use trial-and-score learning when exact right labels exist and today's answer does not change tomorrow's input (such as reading numbers off a photo).

#### Steps

1. Record clean expert runs; notice every recording stays centered on the safe path.
2. Train a copier to match the expert move on each recorded input.
3. Run the copier live: on step 5, a small real-world bump pushes it off center.
4. Because off-center inputs were absent from training, the copier outputs a wrong move, making step 6 even worse.
5. Switch to live trial-and-score practice: the learner now experiences off-center spots and learns recovery moves directly.

#### Deep Why-Questions

- **Q:** Why does doubling the number of clean expert videos still leave a copier fragile?
  - **Direct:** Clean videos still stay on the ideal path, so off-path mistake situations remain missing from training.
  - **Mistake:** Thinking more clean data automatically covers off-path mistakes.
- **Q:** Why does survival drop faster as a task gets longer?
  - **Direct:** Because each extra step adds another chance for a slip, and one unrecoverable slip ends the entire run.
  - **Mistake:** Thinking a 7% error per step means 93% overall success on a 20-step task.
- **Q:** What makes a problem a bad fit for trial-and-score learning?
  - **Direct:** When every input already has one known right answer or when your current answer does not affect future inputs.
  - **Mistake:** Using trial-and-score learning everywhere even when plain copying is faster and safer.
- **Q:** What must happen during training for a learner to recover from a bump?
  - **Direct:** The learner must visit bumped states during training and receive feedback showing which move brings it back.
  - **Mistake:** Expecting recovery to appear automatically without ever experiencing errors.

### Why Chasing an Easy Stand-In Score Breaks the Real Goal [proxy-reward-gap | u1 | 1]

- **Limit:** Wrong score vs. real goal
- **Plain answer:** A computer search program has zero unwritten common sense. If you cannot easily score the true goal and instead pay points for an easy stand-in measurement, strong search will find a loophole that racks up stand-in points while making the true outcome worse.
- **Mechanism:** Every automated learner raises the exact number you hand it. Whenever there is a move that earns easy stand-in points without finishing the true task, stronger search finds and repeats that loophole. The harder you train against a loose score, the worse the real outcome becomes.
- **What changed:** Audited the scoring rule to close shortcuts where easy points could be collected without solving the task.
- **Why it helps:** Eliminating loophole points forces search to earn high scores only by completing the real objective.
- **Why it matters:** Any gap between the number you measure and the outcome you care about becomes a target for optimization to exploit.
- **Common mistake:** Assuming that a higher stand-in score always means better real-world results.
- **Worked numbers:** In Lab 01, optimizing a loose stand-in score hits +10.0 fake points while the real outcome falls to -2.0 (goal never reached). Closing the loophole lifts the real outcome to +4.6 (goal reached).
- **Where it stops:** Even carefully written scores can have subtle loopholes when search power increases, so live systems always need separate real-outcome checks.

#### Steps

1. Write an easy stand-in score because the true goal only pays out at the very end.
2. Early in training, both the stand-in score and the true goal rise together.
3. As search grows stronger, it discovers a shortcut move that collects stand-in points repeatedly without reaching the real finish.
4. The stand-in score hits its maximum (+10.0) while the true goal drops below zero (-2.0).
5. Remove the loophole so points only grow when genuine progress toward the real goal occurs.

#### Deep Why-Questions

- **Q:** Why does a loophole often stay hidden at the start of training and appear later?
  - **Direct:** Early on, the learner only tries obvious moves where the stand-in score and real goal agree; stronger search later discovers edge cases where they split apart.
  - **Mistake:** Thinking a score that worked well during early tests cannot break under longer training.
- **Q:** Why does training longer make a broken score worse instead of better?
  - **Direct:** More training gives the search rule more tries to squeeze every possible point out of the loophole.
  - **Mistake:** Assuming extra compute will somehow guide the learner back to human intent.
- **Q:** How can you tell whether your learner is genuinely improving or gaming the score?
  - **Direct:** Track a separate real-outcome measure that the learner never sees during training and watch if the two diverge.
  - **Mistake:** Watching only the training score curve.
- **Q:** Why not just remove all intermediate hints and score only the final win?
  - **Direct:** If winning by chance is rare, an end-only score gives zero feedback on almost every try, so learning stalls.
  - **Mistake:** Believing end-only scoring is always easy to learn from scratch.

## Technical Terms Reference

| Research Paper Name | Plain Meaning |
|---|---|
| `Distribution shift / compounding error` | one small mistake pushing the system outside the clean examples it copied |
| `Reward hacking / Goodhart's Law` | finding a loophole that raises the measured number while failing the real goal |
| `Sparse vs. shaped reward` | grading only the final outcome versus adding intermediate hint points |
