# Why can one too-large update wreck a trial-and-score learner permanently when a fixed-dataset learner simply steps back?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** step, jump, batch, fence, stop

## In 20 Seconds (Plain English · Zero Background · Zero Analogies)
In trial-and-score learning, the model's current habits collect tomorrow's practice runs. One oversized odds jump breaks tomorrow's data and locks in collapse—so safe training caps per-move odds shifts and halts extra passes the moment overall shift hits a ceiling.

## Direct Plain-English Answer
When you train on a fixed library of labeled photos, a bad update does not harm the library—the next batch is still clean, so the model recovers. In trial-and-score learning, the model's own current habits collect tomorrow's practice runs. One oversized jump sends the model into broken habits that collect useless garbage runs, locking in failure. Measuring step size by how much choice odds actually shift—and putting a cap plus an early-stop switch on every batch—keeps learning inside the safe zone.

## Asking 'Why?' Five Times (Core Limit: Hard safety or reality wall)
1. Why 1 — Why can one bad update ruin an entire training run? Because the damaged learner immediately generates broken practice runs for the next round.
1. Why 2 — Why is capping raw internal weight steps not enough? Because internal numbers map nonlinearly to actions: a tiny tweak can cause a massive jump in action odds.
1. Why 3 — Why cap the new-to-old action odds ratio instead of solving an exact full-model constraint? Because capping the ratio runs at standard training speed while removing the payoff for pushing any action too far.
1. Why 4 — Why can a per-move ratio cap alone still drift past the safe limit across several passes? Because even after some actions hit the cap, the remaining unclipped actions keep shifting overall choice odds.
1. Why 5 — What deep limit governs this? Hard safety or reality wall: a batch of practice runs is only mathematically valid near the choice odds that collected it; crossing that boundary breaks the update.

## Deep Principle Directly (No Analogy)
A tiny change in internal model numbers can flip a choice's odds from 90% down to 10%, so capping raw parameter steps does not protect the learner. Safe updates instead measure the odds shift between the old habits that collected the batch and the updated habits. In Lab 03, reusing one batch with no cap jumps 25× too far (shift 0.6911) and breaks; capping each move's odds ratio helps (0.0317), and adding an early-stop switch holds the shift cleanly inside 0.0266.

- **Exact condition that breaks it:** A per-move ceiling alone does not guarantee safety across multiple passes over the same batch: individual moves stop getting pushed, yet unclipped moves keep pulling overall choice odds outward unless a total-shift stop switch halts the pass.
- **Why the fix works:** Capping each move's probability ratio removes the incentive to overshoot on a single batch, and halting extra passes the moment measured overall odds shift crosses a fixed limit (0.0266 in Lab 03) keeps tomorrow's data collection healthy.
- **Where it stops working:** If the fence is set too tight, a weak starting model cannot move fast enough to discover better habits; if set too loose, odds shift spikes and variety collapses into one rigid habit.
- **How to disprove this:** If reusing a practice batch for many uncapped updates never caused probability-shift spikes or score collapse, step fences and early-stop switches would be unnecessary.

## Verified CPU Lab Check
- **Measured result:** Uncapped batch reuse jumps 25× too far (0.6911 shift); per-move capping holds shift to 0.0317, and adding an early-stop switch holds maximum shift cleanly at 0.0266.

## Four Deep Why-Questions (Check Your Understanding)
- **Q:** Why is an oversized update far more dangerous in trial-and-score learning than in labeled photo learning?
  - *Direct answer:* Because a labeled dataset stays fixed after a bad step, whereas a broken acting system immediately collects broken future training data.
  - *Common mistake:* Assuming the next training round will automatically undo a bad step.
- **Q:** Why does capping raw weight changes fail to keep behavior steady?
  - *Direct answer:* Because small changes to internal weights can produce sudden, massive swings in the output choice odds.
  - *Common mistake:* Assuming weight distance equals behavior distance.
- **Q:** Why is an early-stop switch still needed even when each individual move is capped?
  - *Direct answer:* Moves that have not yet hit the cap keep pulling the overall odds outward across repeated passes until total shift crosses the safe limit.
  - *Common mistake:* Assuming a per-move cap automatically caps total drift.
- **Q:** What happens if you reuse one practice batch for too many passes?
  - *Direct answer:* The new habits drift far away from the old habits that collected the batch, making the batch's scores invalid for the new habits.
  - *Common mistake:* Thinking more passes over old practice runs always squeeze out more learning.

## Paper Names & Verified Source
- **Trust region / KL divergence** — *a fence measured by how much choice odds shift, not raw parameter size*
- **PPO clipped objective** — *a flat ceiling that stops rewarding further odds pushes on one batch*
- **KL early stopping & DAPO / Dr. GRPO** — *halting extra passes when total drift hits a ceiling, and tuning upper caps so rare good moves survive*
- **Pinned Survey:** `research/deep-surveys/03-trust-regions-ppo-and-policy-stability.md` (SHA-256: `56b5c7992ca6bca7…`)
- **Primary Sources:** `raw-material/auto-ingested/04.txt (pp. 1–29), ex1-ppo-README.md, rlvr-credit-assignment-and-verifier-gaming.md (arXiv:2503.20783, arXiv:2605.05965), labs/lab03`
