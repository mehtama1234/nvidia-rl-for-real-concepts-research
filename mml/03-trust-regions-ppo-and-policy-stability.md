# Why can a single too-large update permanently wreck a trial-and-score learner when a fixed-dataset learner simply steps back and recovers?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Key terms:** step, jump, batch, fence, stop

## Summary
When a model learns from a fixed archive of labeled photos, one bad update does no lasting harm—tomorrow's photos are still clean. When a system learns by acting, its own habits collect tomorrow's practice runs. One oversized jump breaks those habits, fills tomorrow's batch with garbage, and locks in collapse unless every update sits inside a strict odds-shift fence.

## Direct Answer
In fixed-dataset learning, the training archive never changes when the model makes a bad weight update; the next batch is just as clean as the last one. In trial-and-score learning, the model's current habits generate tomorrow's training data. One reckless jump turns its behavior into nonsense, which immediately fills the next practice batch with useless failures that prevent recovery. Measuring step size by how much actual choice probabilities move—and pairing a per-move ratio cap with an early-stop switch—keeps every update inside the zone where the batch's scores remain valid.

## Cause-and-Effect Chain (Core Limit: Hard safety or reality wall)
1. Why 1 — Why can a single bad update derail an entire trial-and-score training run? Because the damaged learner immediately generates broken practice runs for the very next training round.
1. Why 2 — Why is shrinking the raw weight learning rate not enough to guarantee small behavioral changes? Because internal parameters map nonlinearly to choices, so a tiny weight tweak can trigger a huge jump in action odds.
1. Why 3 — Why cap each move's new-to-old odds ratio instead of solving an exact full-model constraint? Because ratio capping runs at standard training speed while removing the incentive to push any single action too far on one batch.
1. Why 4 — Why can a per-move cap alone still drift outside the safe zone across repeated passes? Because uncapped actions keep shifting overall probability mass outward until total drift exceeds the safe neighborhood.
1. Why 5 — What deep limit governs this? Hard safety or reality wall: a batch of practice runs is only mathematically valid near the choice odds that collected it; crossing that fence breaks the update.

## Underlying Mechanism
Capping raw changes to internal model numbers does not protect behavior, because internal weights map nonlinearly to output choices: a tiny numerical tweak can swing an action's odds from ninety percent down to ten percent overnight. Safe training therefore measures distance directly in action-probability space—comparing updated choice odds against the older odds that actually collected the batch. Flattening extra reward once a move's odds shift past a modest ceiling removes the incentive to overshoot, while an early-stop switch halts extra passes over the same batch the moment overall probability drift reaches its limit.

- **Exact condition that breaks it:** A per-move ceiling by itself is not airtight across multiple update passes on one batch. Even after some actions hit the cap, the remaining uncapped actions continue pulling overall choice odds outward unless a batch-wide drift stop switch halts the loop.
- **Why the fix works:** Capping each action's odds ratio eliminates the reward for overshooting on old data, and halting extra passes the moment measured batch-wide probability shift hits a ceiling preserves clean future data collection without sacrificing training speed.
- **Where it stops working:** Setting the step fence too tight stalls a weak starting model from escaping bad initial habits; setting it too loose lets probability shift spike and collapses diverse exploration into one brittle habit.
- **What would show this is wrong:** If reusing one practice batch for many uncapped updates never caused sudden probability-shift spikes or training collapse, step fences and early-stop switches would be unnecessary.

## Measured Lab Check
- **Measured result:** Because an acting learner's own habits collect tomorrow's practice runs, one oversized update breaks future data and locks in collapse; capping per-move odds shifts plus an early-stop switch keeps learning inside the safe zone.

## Self-Check Questions
- **Q:** Why is one oversized update far more destructive in trial-and-score learning than in labeled photo classification?
  - *Direct answer:* Because a fixed photo archive stays untouched after a bad step, whereas a damaged acting system immediately gathers broken future practice runs.
  - *Common mistake:* Expecting the next training round to automatically wash out a bad update.
- **Q:** Why does capping raw weight changes fail to keep behavior smooth?
  - *Direct answer:* Because output odds respond nonlinearly to internal weights: a tiny weight step can trigger an abrupt jump in action probabilities.
  - *Common mistake:* Assuming weight distance equals behavioral distance.
- **Q:** Why is an early-stop switch still needed when every individual action already has a ratio cap?
  - *Direct answer:* Actions that have not yet hit the cap keep shifting overall choice probabilities across extra passes until batch-wide drift crosses the safe wall.
  - *Common mistake:* Assuming a per-move cap automatically caps overall drift.
- **Q:** What goes wrong when you squeeze too many update passes out of one practice batch?
  - *Direct answer:* The updated habits drift far from the old habits that collected those runs, turning the batch's scores into misleading guidance for the new habits.
  - *Common mistake:* Thinking more passes over old practice runs always extract more useful learning.

## Research Terminology & Primary Sources
- **Trust region / KL divergence** — *a fence measured by how much choice odds shift, not raw parameter size*
- **PPO clipped objective** — *a flat ceiling that stops rewarding further odds pushes on one batch*
- **KL early stopping & DAPO / Dr. GRPO** — *halting extra passes when total drift hits a ceiling, and tuning upper caps so rare good moves survive*
- **Survey:** `research/deep-surveys/03-trust-regions-ppo-and-policy-stability.md` (`267f3df93cd864c9…`)
- **Primary Sources:** `raw-material/auto-ingested/04.txt, ex1-ppo-README.md, arXiv:2503.20783, arXiv:2605.05965`
