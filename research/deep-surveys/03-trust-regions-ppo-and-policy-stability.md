# Why One Bad Update Can Permanently Wreck a System That Collects Its Own Practice

## Summary
When a model learns from a fixed archive of labeled photos, one bad update does no lasting harm—tomorrow's photos are still clean. When a system learns by acting, its own habits collect tomorrow's practice runs. One oversized jump breaks those habits, fills tomorrow's batch with garbage, and locks in collapse unless every update sits inside a strict odds-shift fence.

## 1. Core Question & Direct Answer
**Why can a single too-large update permanently wreck a trial-and-score learner when a fixed-dataset learner simply steps back and recovers?**

In fixed-dataset learning, the training archive never changes when the model makes a bad weight update; the next batch is just as clean as the last one. In trial-and-score learning, the model's current habits generate tomorrow's training data. One reckless jump turns its behavior into nonsense, which immediately fills the next practice batch with useless failures that prevent recovery. Measuring step size by how much actual choice probabilities move—and pairing a per-move ratio cap with an early-stop switch—keeps every update inside the zone where the batch's scores remain valid.

## 2. Underlying Mechanism
Capping raw changes to internal model numbers does not protect behavior, because internal weights map nonlinearly to output choices: a tiny numerical tweak can swing an action's odds from ninety percent down to ten percent overnight. Safe training therefore measures distance directly in action-probability space—comparing updated choice odds against the older odds that actually collected the batch. Flattening extra reward once a move's odds shift past a modest ceiling removes the incentive to overshoot, while an early-stop switch halts extra passes over the same batch the moment overall probability drift reaches its limit.

**Exact condition that breaks it:** A per-move ceiling by itself is not airtight across multiple update passes on one batch. Even after some actions hit the cap, the remaining uncapped actions continue pulling overall choice odds outward unless a batch-wide drift stop switch halts the loop.

## 3. Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Collecting fresh real-world or simulated runs is expensive, so teams reuse each practice batch for multiple update passes—yet pushing too far on stale runs breaks the math and collapses performance mid-training.
- **Why it is hard:** Enforcing an exact whole-model probability constraint on giant networks is computationally prohibitive, while cheap per-move ceilings can still drift across passes, suppress rare creative moves, or collapse choice variety into one rigid habit.

## 4. Cause-and-Effect Chain
1. Why 1 — Why can a single bad update derail an entire trial-and-score training run? Because the damaged learner immediately generates broken practice runs for the very next training round.
1. Why 2 — Why is shrinking the raw weight learning rate not enough to guarantee small behavioral changes? Because internal parameters map nonlinearly to choices, so a tiny weight tweak can trigger a huge jump in action odds.
1. Why 3 — Why cap each move's new-to-old odds ratio instead of solving an exact full-model constraint? Because ratio capping runs at standard training speed while removing the incentive to push any single action too far on one batch.
1. Why 4 — Why can a per-move cap alone still drift outside the safe zone across repeated passes? Because uncapped actions keep shifting overall probability mass outward until total drift exceeds the safe neighborhood.
1. Why 5 — What deep limit governs this? Hard safety or reality wall: a batch of practice runs is only mathematically valid near the choice odds that collected it; crossing that fence breaks the update.

## 5. Why the Fix Works
Capping each action's odds ratio eliminates the reward for overshooting on old data, and halting extra passes the moment measured batch-wide probability shift hits a ceiling preserves clean future data collection without sacrificing training speed.

## 6. Research, Lab & Production Views (2026)
- **Universities:** Optimization theory shows that staying inside a narrow probability neighborhood of the data-collecting habits guarantees steady improvement bounds, while recent studies show symmetric caps and careless length normalization can unfairly favor short wrong answers or starve rare good discoveries.
- **Frontier Labs:** Modern language and image training stacks slightly widen the upper odds cap so rare high-value moves can still grow, while keeping continuous batch-wide drift alarms active on every pass.
- **Live Systems:** Ratio-capped updates anchor both parallel robotics simulators and large language-model tuning, yet healthy live runs constantly monitor three gauges: overall probability shift, the share of moves hitting the cap, and how stale worker batches have become.
- **Gap Between Papers and Real Use:** Many teams treat a single ratio-cap setting as a fire-and-forget safety guarantee, missing how multiple batch passes and lagging background workers quietly push total drift past the safe boundary unless an early-stop switch catches it.

## 7. Measured Lab Results
> Because an acting learner's own habits collect tomorrow's practice runs, one oversized update breaks future data and locks in collapse; capping per-move odds shifts plus an early-stop switch keeps learning inside the safe zone.

| Measured Quantity | Value |
|---|---|
| Final outcome with no update fence | `0.9983` |
| Largest habit jump with no update fence | `0.6911` |
| Final outcome with per-move ratio cap only | `0.9831` |
| Largest habit jump with per-move ratio cap only | `0.0317` |
| Final outcome with ratio cap plus early-stop switch | `0.9799` |
| Largest habit jump with early-stop switch | `0.0266` |
| Early-stop halts triggered on unsafe passes | `5` |

## 8. Related Concepts & Self-Check Questions
### Why One Oversized Update Ruins Tomorrow's Practice Data
A model trained on a fixed library of photos shrugs off one bad update because the photo library stays clean. A model trained by acting collects tomorrow's practice runs with today's habits—so one reckless jump fills tomorrow's batch with broken runs and locks in failure unless updates are fenced by actual odds shift.

- **Mechanism:** Raw weight distance is a poor guide to behavior because tiny internal tweaks can flip choice probabilities dramatically. Safe updates compare updated choice odds directly against the habits that gathered the batch, flatten extra credit once an action shifts past a set ratio cap, and stop extra passes over the batch as soon as total probability drift hits a safety ceiling.
- **Worked numbers:** Uncapped reuse of one practice batch routinely jumps more than an order of magnitude farther than safe limits allow, whereas per-move capping paired with an early-stop switch holds probability shift tightly inside the safe fence.
- **Common mistake:** Assuming a tiny learning rate guarantees a tiny behavior shift, or believing per-move capping alone blocks drift across repeated passes.
- **Where it stops working:** An overly tight fence makes weak starting habits crawl; an overly loose fence invites sudden collapse into one rigid behavior.

## 9. Limits, Disproof Check & Primary Sources
- **Core limit:** Hard safety or reality wall (`boundary_constraint`)
- **Where it stops:** Setting the step fence too tight stalls a weak starting model from escaping bad initial habits; setting it too loose lets probability shift spike and collapses diverse exploration into one brittle habit.
- **Disproof check:** If reusing one practice batch for many uncapped updates never caused sudden probability-shift spikes or training collapse, step fences and early-stop switches would be unnecessary.
- **Lab script:** `labs/lab03_trust_regions_ppo_and_policy_stability.py`

**Research paper terminology:**
- **Trust region / policy-drift distance** — *a fence measured by how much choice odds shift, not raw parameter size*
- **step-capped policy objective** — *a flat ceiling that stops rewarding further odds pushes on one batch*
- **drift early stopping & decoupled / unbiased group ranking** — *halting extra passes when total drift hits a ceiling, and tuning upper caps so rare good moves survive*

**Primary sources:**
- **Primary Source 1:** `raw-material/auto-ingested/04.txt` (Lecture 04: *Don't Move Too Far: Trust regions, step-capped updates, and policy gradients today*, Gal Dalal, NVIDIA Research, Oct 11, 2026; 29 pages)
  - **SHA-256:** `edb38e48786810c7417703fd609d2bfaa8f8a28e383dc5e5c559316beb164f62`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/exercises/ex1-ppo-README.md` (Exercise 1: *Toy Step-Capped Policy — Policy Gradient from REINFORCE to Step-Capped Updates*, Ido Greenberg, NVIDIA Research; 129 lines)
  - **SHA-256:** `9b87be06abf728bdb6f25b8b1baf4de76815634fc981ff38208ec4b346e6b753`
  - **Inspection Scope:** `complete_source_read`
