# Why does a controller that looks smooth in practice fall apart when it meets real limits?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wall, spring, drift, step, grip

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do learned picture makers and walking robots break when pushed past the safe walls of their training world?

Every generator and robot lives inside hard walls like image realism, joint stops, and floor grip. Pushing a picture maker past its realism wall turns clean art into noisy tricks, while a robot trained on one flat floor falls when real grip or timing shifts. Adding a fast virtual spring under each slow decision step steadies motion, and practicing varied slips stops small errors from turning into wild drift. If you never train on recovery and varied walls, one tiny bump ruins the whole run.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Diffusion RL frames denoising as a KL-anchored MDP with tiny PPO clip ranges (eps=1e-4) or discrete mirror descent (RL-D^2), while robotic RL pairs 50 Hz policies with 500 Hz PD spring-damper loops, asymmetric actor-critic training, DAgger/noisy recovery, and domain randomization.
2. **Why it helps:** Anchoring diffusion updates to p_ref prevents collapse onto argmax proxy loopholes across 16,384-dim latent steps; running 500 Hz PD position targets damps joint velocity between 20 ms policy updates (raising learning AUC from 0.38 for torque to 0.84 for PD); and varying friction, delays, and start states exposes recovery states before deployment.
3. **Why that matters:** It directly enforces the boundary_constraint limit: neither generative chains nor floating-base robots can cross likelihood, contact-force, joint-limit, or actuator-timing boundaries without catastrophic collapse or physical falls.
4. **Simple picture:** Imagine riding a bicycle on wet gravel after practicing only on a smooth indoor track: shock absorbers (fast PD springs) absorb tiny bumps between steering adjustments, and practicing skids on varied surfaces keeps one slip from throwing you off the road.
5. **What would disprove it:** If raw torque control matches PD position targets in learning AUC (reported: 0.38 vs 0.84), if vision-only insertion matches vision-plus-touch on real hardware (reported ADEPT: 3/10 vs 8/10), or if beta->0 diffusion RL avoids reward-hacking noise collapse, the boundary-constraint explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A flight simulator pilot who only flies in calm weather with perfect instruments struggles in real crosswinds until trained with wind-shear randomization and autopilot dampers.
- **Where the analogy breaks:** An airplane stays airborne continuously without intermittent ground impacts, whereas a legged robot's floating base can only exert force through discontinuous foot-ground contacts, and diffusion RL operates over a 50-step stochastic latent chain with a single terminal score.
- **Boundary / counterexample:** Two simulators can agree while sharing an unrealistic robot model, offline Diffusion-DPO cannot explore beyond its preference dataset, and removing tactile sensing drops real-world insertion success sharply (8/10 to 3/10 in ADEPT).
- **Transfer puzzle:** A warehouse team trains a robotic arm in simulation to plug power cables into tight sockets using raw motor torque commands, a single fixed socket friction value, and only a wrist camera. In simulation it succeeds 98% of the time, but on the real workbench it oscillates and misses 7 out of 10 insertions. *Which three boundary-respecting interface and training changes from Lecture 14 should the team make first?*
  - *Strong answer:* Switch from raw torque to a high-rate PD position-target interface to damp oscillations, randomize contact friction/delays/poses in simulation, and add touch/force feedback (as in ADEPT) plus recovery starts around ~50% success (as in AlphaNIST).
  - *Common misconception:* Assumes training the raw-torque neural network for more simulation episodes on the same fixed socket model will eliminate real-world insertion failures.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Denoising MDP & DDPO / Flow-GRPO / RL-D^2** (treating each small denoising step as a guarded decision anchored to the base model so reward pressure stays inside the realism wall), **PD Position-Target Interface (50 Hz Policy / 500 Hz PD)** (pairing slow robot decisions with a fast virtual spring and damper at each joint), **Asymmetric Actor-Critic & Domain Randomization** (letting the training coach see hidden floor grip while forcing the deployed robot to survive varied surfaces using only onboard sensors), **DAgger & Varied-Start Curricula (AlphaNIST / RoboGPC / Metatron)** (practicing from half-finished or slipped states so small errors do not snowball into unstoppable drift)
- **Source:** `research/deep-surveys/08-rl-for-diffusion-and-sim2real-robotics.md` (SHA-256: `b11387428bcedaea…`)
- **What proof does not establish:** Lectures 13 and 14 show strong empirical gains on image alignment, discrete diffusion policies, and humanoid/arm transfer, but note that diffusion LLMs lose standard KV caching, DDPO still suffers weak per-step credit assignment, and sim-to-sim agreement never guarantees real-world model fidelity.
