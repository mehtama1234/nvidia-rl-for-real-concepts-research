---json
{
  "num": 3,
  "key": "p3",
  "slug": "03-trust-regions-ppo-and-policy-stability",
  "short_title": "Safe Step Fences & Early Stop Switches",
  "lectures": "Lecture 04 · Exercise 1",
  "glyph": "clip_wall",
  "glyph2": "loop",
  "limit": "boundary_constraint",
  "limit_label": "Hard safety or reality wall",
  "lab_id": "lab03_trust_regions_ppo_and_policy_stability",
  "everyday_words": ["step", "jump", "batch", "fence", "stop"],
  "sources": "raw-material/auto-ingested/04.txt (pp. 1–29), ex1-ppo-README.md, rlvr-credit-assignment-and-verifier-gaming.md (arXiv:2503.20783, arXiv:2605.05965), labs/lab03",
  "lab_takeaway": "Uncapped batch reuse jumps 25× too far (0.6911 shift); per-move capping holds shift to 0.0317, and adding an early-stop switch holds maximum shift cleanly at 0.0266."
}
---

# Why One Oversized Update Ruins Tomorrow's Practice — and How Step Fences Stop It

> In trial-and-score learning, the model's current habits collect tomorrow's practice runs. One oversized odds jump breaks tomorrow's data and locks in collapse—so safe training caps per-move odds shifts and halts extra passes the moment overall shift hits a ceiling.

## Core Question & Direct Answer

**Why can one too-large update wreck a trial-and-score learner permanently when a fixed-dataset learner simply steps back?**

When you train on a fixed library of labeled photos, a bad update does not harm the library—the next batch is still clean, so the model recovers. In trial-and-score learning, the model's own current habits collect tomorrow's practice runs. One oversized jump sends the model into broken habits that collect useless garbage runs, locking in failure. Measuring step size by how much choice odds actually shift—and putting a cap plus an early-stop switch on every batch—keeps learning inside the safe zone.

## Underlying Mechanism

A tiny change in internal model numbers can flip a choice's odds from 90% down to 10%, so capping raw internal-number steps does not protect the learner. Safe updates instead measure the odds shift between the old habits that collected the batch and the updated habits. In Lab 03, reusing one batch with no cap jumps 25× too far (shift 0.6911) and breaks; capping each move's odds ratio helps (0.0317), and adding an early-stop switch holds the shift cleanly inside 0.0266.

**Exact condition that breaks it:** A per-move ceiling alone does not guarantee safety across multiple passes over the same batch: individual moves stop getting pushed, yet uncapped moves keep pulling overall choice odds outward unless a total-shift stop switch halts the pass.

## Why It Is a Problem & Why It Is Hard

- **Why it is a problem:** Reusing collected practice runs for several update passes saves costly simulation time, yet pushing too far on old runs makes the update math invalid and collapses performance mid-training.
- **Why it is hard:** Computing an exact full-model probability fence on a giant model is too slow, while cheap per-move ceilings can still drift, stall rare good ideas, or erase choice variety.

## Five-Why Chain

1. Why 1 — Why can one bad update ruin an entire training run? Because the damaged learner immediately generates broken practice runs for the next round.
2. Why 2 — Why is capping raw internal weight steps not enough? Because internal numbers map nonlinearly to actions: a tiny tweak can cause a massive jump in action odds.
3. Why 3 — Why cap the new-to-old action odds ratio instead of solving an exact full-model constraint? Because capping the ratio runs at standard training speed while removing the payoff for pushing any action too far.
4. Why 4 — Why can a per-move ratio cap alone still drift past the safe limit across several passes? Because even after some actions hit the cap, the remaining uncapped actions keep shifting overall choice odds.
5. Why 5 — What deep limit governs this? Hard safety or reality wall: a batch of practice runs is only mathematically valid near the choice odds that collected it; crossing that boundary breaks the update.

## Why the Fix Works

Capping each move's probability ratio removes the incentive to overshoot on a single batch, and halting extra passes the moment measured overall odds shift crosses a fixed limit (0.0266 in Lab 03) keeps tomorrow's data collection healthy.

## Three Views (Universities, Frontier Labs, Live Systems)

- **Universities:** Optimization theory shows that keeping new choice odds close to the data-collecting odds guarantees steady improvement bounds. 2025–2026 studies also show that symmetric caps and careless length division can unfairly favor short wrong answers or starve rare creative moves.
- **Frontier Labs:** Modern language and image training recipes widen the upper ratio cap slightly so rare good ideas can still grow, while keeping strict shift monitoring active on every pass.
- **Live Systems:** Capped probability updates power both parallel robotics simulators and language-model tuning, yet live training jobs must watch three meters continuously: measured overall odds shift, how many moves hit the cap, and how old worker batches are.
- **Gap Diagnosis:** Many teams assume setting one step-cap limit guarantees safety, overlooking that multiple passes and slow background workers quietly push overall shift past the safe limit unless an early-stop switch catches it.

## Where It Stops & Disproof Check

- **Where it stops:** If the fence is set too tight, a weak starting model cannot move fast enough to discover better habits; if set too loose, odds shift spikes and variety collapses into one rigid habit.
- **Disproof check:** If reusing a practice batch for many uncapped updates never caused probability-shift spikes or score collapse, step fences and early-stop switches would be unnecessary.

## Related Deep-Dive Concepts

### Why One Oversized Update Ruins Tomorrow's Practice Data [ppo-trust-region | u2 | 3]

- **Limit:** Hard safety or reality wall
- **Plain answer:** When a program learns from a fixed library of labeled photos, one bad update does no lasting harm because the photo library stays clean. When a program learns by acting, its own current habits collect tomorrow's practice runs. One huge jump breaks its habits, fills tomorrow's practice batch with garbage, and locks in collapse—so safe updates cap how much choice odds can move on any batch.
- **Mechanism:** Measuring update size by how much internal model numbers change is unreliable because a tiny tweak to those numbers can swing a choice's odds from 90% down to 10%. Safe training instead tracks how much the actual choice probabilities shift between the old habits that collected the batch and the updated habits. Capping each move's odds change and stopping extra passes the moment overall shift crosses a fixed limit keeps tomorrow's practice healthy.
- **What changed:** Limited updates by actual shift in choice probabilities instead of raw changes to internal model numbers, and added an early-stop switch.
- **Why it helps:** Keeping updated habits close to the habits that collected the batch prevents broken runs from poisoning the next round of training.
- **Why it matters:** Because the learner generates its own future data, leaving the safe update zone invalidates the math and causes irreversible collapse.
- **Common mistake:** Thinking a small raw learning rate guarantees a small shift in behavior, or that per-move capping alone prevents drift across many passes.
- **Worked numbers:** In Lab 03, reusing a batch with no cap jumps 25× too far (shift 0.6911). Per-move capping holds shift to 0.0317, and adding an early-stop switch holds it cleanly at 0.0266.
- **Where it stops:** Setting the safety limit too tight slows down learning when starting habits are weak; setting it too loose lets choice variety collapse into one rigid habit.

#### Steps

1. Collect a batch of practice runs using the current habits.
2. Compute an update to favor moves that beat expectations.
3. Measure the ratio between each move's new odds and old odds on that batch.
4. Flatten extra payoff once a move's odds shift past the allowed ceiling (for example, ±20%).
5. Check overall probability shift across the whole batch after each pass; stop early if shift hits the safety limit.

#### Deep Why-Questions

- **Q:** Why is an oversized update far more dangerous in trial-and-score learning than in labeled photo learning?
  - **Direct:** Because a labeled dataset stays fixed after a bad step, whereas a broken acting system immediately collects broken future training data.
  - **Mistake:** Assuming the next training round will automatically undo a bad step.
- **Q:** Why does capping raw weight changes fail to keep behavior steady?
  - **Direct:** Because small changes to internal weights can produce sudden, massive swings in the output choice odds.
  - **Mistake:** Assuming weight distance equals behavior distance.
- **Q:** Why is an early-stop switch still needed even when each individual move is capped?
  - **Direct:** Moves that have not yet hit the cap keep pulling the overall odds outward across repeated passes until total shift crosses the safe limit.
  - **Mistake:** Assuming a per-move cap automatically caps total drift.
- **Q:** What happens if you reuse one practice batch for too many passes?
  - **Direct:** The new habits drift far away from the old habits that collected the batch, making the batch's scores invalid for the new habits.
  - **Mistake:** Thinking more passes over old practice runs always squeeze out more learning.

## Technical Terms Reference

| Research Paper Name | Plain Meaning |
|---|---|
| `Trust region / KL divergence` | a fence measured by how much choice odds shift, not raw parameter size |
| `PPO clipped objective` | a flat ceiling that stops rewarding further odds pushes on one batch |
| `KL early stopping & DAPO / Dr. GRPO` | halting extra passes when total drift hits a ceiling, and tuning upper caps so rare good moves survive |
