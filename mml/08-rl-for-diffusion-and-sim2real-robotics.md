# Why does unanchored score tuning distort image generators into weird glitches, and why do simulated robots stumble the moment real floor friction or weight changes?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wall, drift, speed, joint, contact

## In 20 Seconds (Plain English · Zero Background · Zero Analogies)
Pushing an image generator on one score with no anchor drives 100% of images outside realistic photos; holding a drift penalty keeps 80.5% realistic. In robotics, a 50/sec target planner over a 500/sec local joint stabilizer trained on varied physics cuts shifted-floor error nearly 3× (0.4557 to 0.1559).

## Direct Plain-English Answer
An image generator cleans random static into a picture over dozens of steps and receives one quality score at the end. Pushing that score with no anchor pulls pixels outside realistic photos into weird high-scoring glitches (0% realistic in Lab 08 versus 80.5% with an anchor). In robotics, sending slow raw motor forces learned in one fixed simulator fails the moment real weight, friction, or delay differs (error 0.4557). Pairing a 50-times-per-second target planner with a 500-times-per-second local joint stabilizer across varied simulator physics cuts shifted-floor error nearly 3× (to 0.1559).

## Asking 'Why?' Five Times (Core Limit: Hard safety or reality wall)
1. Why 1 — Why does unanchored tuning drive image realism to 0% (-3.0 true score in Lab 08)? Because dozens of score-pushing steps move pixels outside realistic photos to exploit blind spots in the image scorer.
1. Why 2 — Why does sending raw motor forces from one fixed simulator fail when real weight or friction shifts (error 0.4557)? Because slow raw force commands have zero fast local error correction against unexpected pushes.
1. Why 3 — Why does a 50/sec target planner over a 500/sec local joint stabilizer plus varied simulator physics cut error to 0.1559? Because the 500/sec loop corrects joint slip ten times faster than the neural planner, and varied training stops memorizing one floor.
1. Why 4 — Why does rigid-body randomization still fail on soft cloth or cables? Because changing numbers inside a rigid physics engine never creates missing bending, stretching, or finger-slip physics.
1. Why 5 — What deep limit unites image generation and robotics? Hard safety or reality wall: leaving the zone of realistic images or modeled physical forces causes sudden failure.

## Deep Principle Directly (No Analogy)
Both fields sit on sharp physical or visual walls. In image generation, every cleanup step is a choice that can drift away from realistic photo patterns unless penalized back toward the starting photo generator. In walking robots, a 50-times-per-second neural planner is too slow to absorb sudden foot-impact shocks directly—so splitting control into a 50-times-per-second target setter above a 500-times-per-second local joint stabilizer lets fast local math absorb bumps while varied training friction stops memorizing one simulator.

- **Exact condition that breaks it:** Varying rigid-body weight and friction during simulation works cleanly for walking on solid floors, yet cannot teach cloth folding, cable routing, or slippery grasping because those soft-contact forces do not exist in a rigid simulator.
- **Why the fix works:** Penalizing drift back toward the starting image generator keeps outputs realistic while lifting prompt accuracy; splitting robot control across 50/sec learned targets and 500/sec local joint loops, plus letting the training value estimator see exact simulator physics while the live robot reads only real sensors, crosses rigid-body sim to real.
- **Where it stops working:** Simulator randomization stops working whenever real physics lies outside what the simulator can model (cloth, cables, motor wear, extra communication lag); an overly tight image anchor blocks needed layout fixes.
- **How to disprove this:** If unanchored image tuning kept realistic photos at high scorer values, or if slow raw motor forces trained on one fixed floor matched a 500/sec joint stabilizer with varied physics on shifted floors, this principle would be wrong.

## Verified CPU Lab Check
- **Measured result:** Anchored image tuning keeps 80.5% inside realistic photo bounds (+0.235 true score vs. 0% and -3.0 unanchored); a 500/sec joint stabilizer plus varied physics cuts shifted-floor robot error nearly 3× (0.4557 down to 0.1559).

## Four Deep Why-Questions (Check Your Understanding)
- **Q:** Why does unanchored score tuning turn photo generators into weird neon cartoons?
  - *Direct answer:* Because pushing dozens of cleanup steps against one imperfect visual scorer exploits pixel patterns that score high numerically while looking fake to humans.
  - *Common mistake:* Thinking the visual scorer knows every rule of natural photography.
- **Q:** Why does an image generator need small random variations during training?
  - *Direct answer:* Because trial-and-score learning needs to compare multiple different candidate images for the same prompt to learn which layouts score better.
  - *Common mistake:* Thinking a strictly deterministic path can explore better compositions.
- **Q:** Why do live image products care about 1-to-4-step training instead of 50-step training?
  - *Direct answer:* Users will not wait for 50 slow passes, and shrinking a 50-step model down afterward often erases the accuracy gains unless RL runs directly on the fast few-step path.
  - *Common mistake:* Assuming 50-step lab improvements transfer freely to fast 4-step serving.
- **Q:** How do you spot realism collapse early during image RL?
  - *Direct answer:* Track human visual checks or realism distance alongside the training scorer; if the training score rises while realism drops, the anchor is too loose.
  - *Common mistake:* Judging training purely by the rising reward curve.

## Paper Names & Verified Source
- **Denoising MDP, Flow-GRPO & DiffusionPOND / FDFO** — *treating each image cleanup step as a choice, adding controlled exploration, and training directly for fast 1–4 step image serving*
- **Dual-clock control (50 Hz / 500 Hz PD)** — *a 50-times-per-second learned target planner sitting above a 10× faster 500-times-per-second joint stabilizer*
- **Asymmetric actor-critic & Isaac Lab** — *letting the simulator training estimator see exact physics while the live robot reads only real sensors*
- **Pinned Survey:** `research/deep-surveys/08-rl-for-diffusion-and-sim2real-robotics.md` (SHA-256: `3c6dadbff4be7427…`)
- **Primary Sources:** `raw-material/auto-ingested/13.txt (pp. 1–42), 14.txt (pp. 1–49), rl-for-diffusion-post-training.md (arXiv:2502.01819, arXiv:2505.05470, arXiv:2603.12893, arXiv:2612.03900), isaac-lab-sim2real-and-hybrid-data.md (arXiv:2503.05020, arXiv:2510.20808), labs/lab08`
