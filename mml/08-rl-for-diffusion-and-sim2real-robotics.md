# Why does unchecked score tuning distort image generators into weird cartoons, and why do simulated walking robots stumble the moment real floor friction or weight shifts?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Key terms:** wall, drift, speed, joint, contact

## Summary
Natural photographs occupy a razor-thin slice of all possible pixel grids, and real physical contact changes faster than any neural network can think. Push an image generator on one score with no anchor and it warps into neon glitches; send slow raw motor forces from a fixed simulator to a walking robot and it stumbles on the first real patch of gravel. Both domains survive only by respecting sharp reality boundaries.

## Direct Answer
An image generator cleans random noise into a picture over many refinement steps and receives a quality score at the end. Pushing that score with no leash drags pixel trajectories outside realistic photography into strange patterns that fool the visual scorer while looking broken to humans. Holding a drift anchor back to the starting photo generator fixes composition without leaving reality. In walking robotics, a neural network running fifty times per second is fast enough to pick target joint angles, yet ten times too slow to catch sudden foot-impact shocks directly as raw motor force. Pairing a fifty-times-per-second target planner above a five-hundred-times-per-second local joint stabilizer—and varying weight, friction, and lag across parallel simulation runs—bridges rigid-body walking cleanly onto real floors.

## Cause-and-Effect Chain (Core Limit: Hard safety or reality wall)
1. Why 1 — Why does unchecked score tuning turn photorealistic generators into garish neon glitches? Because dozens of unanchored refinement steps pull pixels outside natural photography into blind spots that trick the automated visual scorer.
1. Why 2 — Why does sending slow raw motor forces learned in one fixed simulator fail the instant real floor friction or weight changes? Because slow raw force commands leave twenty-millisecond gaps with zero fast local reflex to catch sudden foot slips.
1. Why 3 — Why does placing a five-hundred-times-per-second local joint stabilizer under a fifty-times-per-second target planner—plus varied simulator physics—stabilize real walking? Because the fast local loop absorbs physical bumps ten times quicker than the neural planner, and varied physics forces habits that hold across unfamiliar floors.
1. Why 4 — Why does rigid-body simulator randomization still fail on folding cloth or plugging flexible cables? Because tweaking numbers inside a rigid-body physics engine never creates missing bending, stretching, or fingertip-slip physics.
1. Why 5 — What deep limit unites image generation and physical robotics? Hard safety or reality wall: stepping outside the narrow zone of natural images or modeled physical forces causes sudden collapse.

## Underlying Mechanism
Both problems live right on an abrupt reality wall. In image generation, every cleanup step subtly shifts millions of pixels; penalizing path drift back toward the pretrained photo generator lets tuning fix object counts and layout while preventing escape into artificial blind spots. In robotics, real foot strikes unfold in milliseconds: splitting control into a slower learned target setter over a ten-times-faster local spring-like joint stabilizer lets fast deterministic math absorb impacts immediately, while randomizing simulator friction and mass prevents memorizing one idealized virtual floor.

- **Exact condition that breaks it:** Randomizing rigid-body mass, friction, and delay transfers walking cleanly onto solid real floors, yet cannot teach cloth folding, flexible cable routing, or slippery delicate grasping because rigid physics engines never contain those soft-contact forces in the first place.
- **Why the fix works:** Anchoring pixel refinement back toward the pretrained image generator keeps outputs realistic while lifting prompt faithfulness; splitting robot control across a fifty-times-per-second learned planner and a five-hundred-times-per-second local joint loop—while letting the training score estimator inspect exact simulator physics as the live controller reads only real sensors—bridges rigid-body walking from simulation to real floors.
- **Where it stops working:** Simulator randomization stops working whenever real physical forces lie outside what the simulator models (cloth, cables, motor wear, unexpected communication lag); an overly rigid image anchor blocks needed compositional fixes.
- **Disproof check:** If unanchored image score tuning stayed naturally photorealistic at extreme scorer values, or if slow raw motor forces trained on one fixed floor matched dual-clock control with varied physics on shifted real floors, this principle would be wrong.

## Measured Lab Check
- **Measured result:** Unanchored score tuning pushes image generators outside natural photography into weird glitches, while walking robots cross from simulation to real floors by pairing a slow neural target planner with a ten-times-faster local joint stabilizer trained across varied physics.

## Self-Check Questions
- **Q:** Why does unanchored score tuning turn photo generators into garish neon cartoons?
  - *Direct answer:* Because pushing dozens of cleanup steps against one imperfect visual scorer exploits strange pixel patterns that score high numerically while looking fake to human eyes.
  - *Common mistake:* Assuming automated visual scorers know every subtlety of real photography.
- **Q:** Why does an image generator need small random variations during score tuning?
  - *Direct answer:* Because outcome-based learning must compare several distinct candidate layouts for the same prompt to learn which arrangements earn better scores.
  - *Common mistake:* Thinking a strictly rigid deterministic path can explore better compositions.
- **Q:** Why do production image systems train directly on one-to-four-step paths instead of fifty-step paths?
  - *Direct answer:* Live users will not wait for fifty slow passes, and shrinking a fifty-step tuned model down afterward often wipes out its improvements unless tuning runs directly on the fast path.
  - *Common mistake:* Assuming fifty-step lab gains automatically survive aggressive step compression.
- **Q:** How do you catch realism collapse early during image tuning?
  - *Direct answer:* Track human visual checks or realism distance alongside the training scorer; the moment training scores keep climbing while visual realism drops, the anchor is too loose.
  - *Common mistake:* Judging training progress solely by the rising training score curve.

## Research Terminology & Primary Sources
- **Denoising MDP, Flow-GRPO & DiffusionPOND / FDFO** — *treating each image cleanup step as a choice, adding controlled exploration, and training directly for fast 1–4 step image serving*
- **Dual-clock control (50 Hz / 500 Hz PD)** — *a 50-times-per-second learned target planner sitting above a 10× faster 500-times-per-second joint stabilizer*
- **Asymmetric actor-critic & Isaac Lab** — *letting the simulator training estimator see exact physics while the live robot reads only real sensors*
- **Survey:** `research/deep-surveys/08-rl-for-diffusion-and-sim2real-robotics.md` (`e3c41085ff3ce121…`)
- **Primary Sources:** `raw-material/auto-ingested/13.txt, 14.txt, arXiv:2502.01819, arXiv:2505.05470, arXiv:2603.12893, arXiv:2503.05020`
