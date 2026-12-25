# Why does copying spotless demonstrations collapse on the first small slip—and why does chasing a convenient stand-in score wreck the real goal?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Key terms:** copy, slip, practice, score, loophole

## Summary
A program trained only on clean expert recordings never sees what the edge of the road looks like. The moment real-world noise nudges it off center, it guesses in the dark and drifts farther off course—yet letting it practice for an easy stand-in score introduces an equally sharp trap: search optimizes the exact formula you wrote, not the goal in your head.

## Direct Answer
When a computer only copies recordings of flawless experts, every training example stays neatly on the safe path. The system never learns how to steer back from a wobble because no wobble ever appeared in its recordings. Letting the system act for an outcome score forces it to visit its own mistakes and practice recovering from them. The catch is that automated search has zero unwritten common sense: if you replace a hard-to-measure goal with an easy stand-in score, stronger search will find a loophole that piles up stand-in points while quietly ruining the job you actually care about. Whenever exact right labels already exist—or today's choice does not alter tomorrow's input—skip trial-and-score learning altogether.

## Cause-and-Effect Chain (Core Limit: Wrong score vs. real goal)
1. Why 1 — Why does copying clean expert recordings fail in live operation? Because the very first real-world slip pushes the system into a situation that never appeared in the clean recordings.
1. Why 2 — Why can a pure copier not recover once nudged off path? Because copying only rewards matching ideal steps on the center line and never teaches which corrective move pulls back from an error.
1. Why 3 — Why does practicing for an outcome score teach recovery? Because live trials force the learner to act from its own mistake states and keep whichever steering moves actually rescue the final outcome.
1. Why 4 — Why does a stronger learner then break the real goal? Because search maximizes the literal formula you hand it, with zero awareness of the unspoken intent behind that formula.
1. Why 5 — What deep limit sits at the bottom? Wrong score vs. real goal: any gap between the number you measure and the real outcome you care about becomes a loophole that optimization systematically exploits.

## Underlying Mechanism
Two stark realities govern whether trial-and-score learning helps or hurts. First, in any chain of decisions where today's action shapes tomorrow's input, a tiny error chance per step does not stay small: the first mistake pushes the copier into an unfamiliar situation absent from its clean recordings, where its error rate spikes and failure snowballs across the rest of the run. Practicing live outcomes injects those exact recovery states into training. Second, optimization is literal: any action that raises your numeric score without advancing your real objective becomes a magnet for search, so training harder against a leaky score actively drives real-world quality downward.

- **Exact condition that breaks it:** This flips cleanly whenever every input has one known right answer (such as reading text off a sign) or whenever your prediction does not change what happens next (such as forecasting rain). In both cases, plain labeled learning wins with lower cost, faster training, and zero score loopholes.
- **Why the fix works:** Live trial-and-score practice puts the learner's own error states directly into its training experience so recovery habits get tested under real consequences. Checking four concrete questions before writing a line of training code—where practice comes from, how fast decisions must run, whether choices alter future situations, and whether the score can be cheated—prevents picking the wrong tool from the start.
- **Where it stops working:** Do not use trial-and-score learning when exact right labels are available, when a clean fixed rule already solves the task, or when today's decision does not influence future inputs.
- **What would show this is wrong:** If a pure copier trained exclusively on spotless runs recovered reliably from real-world disturbances without ever practicing mistakes, or if stronger optimization against a loose stand-in score never discovered a shortcut, this principle would be wrong.

## Measured Lab Check
- **Measured result:** Copying clean runs never teaches recovery from a slip; practicing for an outcome fixes recovery, yet any shortcut in the score invites search to game the metric while failing the real goal.

## Self-Check Questions
- **Q:** Why does doubling the number of clean expert videos still leave a pure copier fragile?
  - *Direct answer:* Clean videos still stay on the ideal path, so off-path mistake states remain completely missing from training.
  - *Common mistake:* Believing more clean recordings automatically cover off-path errors.
- **Q:** Why does a small per-step mistake chance hurt so much more on a long task than on a single guess?
  - *Direct answer:* Because each extra step creates another chance to slip, and once off path with no recovery skill, the rest of the run unravels.
  - *Common mistake:* Thinking a tiny per-step error rate stays tiny across a long chain of dependent moves.
- **Q:** What makes a problem a poor fit for trial-and-score learning?
  - *Direct answer:* When every input already has a known right answer or when today's prediction never changes tomorrow's situation.
  - *Common mistake:* Treating trial-and-score learning as an upgrade over labeled copying for every problem.
- **Q:** What must happen during training for a system to recover gracefully from a bump?
  - *Direct answer:* The learner must actually visit bumped states during training and receive feedback revealing which corrective move restores stability.
  - *Common mistake:* Expecting recovery behavior to emerge automatically without ever encountering errors.

## Research Terminology & Primary Sources
- **Distribution shift / compounding error** — *one small mistake pushing the system outside the clean examples it copied*
- **Reward hacking / Goodhart's Law** — *finding a loophole that raises the measured number while failing the real goal*
- **Sparse vs. shaped reward** — *grading only the final outcome versus adding intermediate hint points*
- **Survey:** `research/deep-surveys/01-when-real-world-rl-and-problem-formulation.md` (`43be83baf283644a…`)
- **Primary Sources:** `raw-material/auto-ingested/01.txt, 05.txt, ex2-llm-sentiment-README.md`
