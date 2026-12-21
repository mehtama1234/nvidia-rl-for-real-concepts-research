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
