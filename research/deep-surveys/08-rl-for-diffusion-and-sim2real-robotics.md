# Why Unanchored Image Models Glitch — and Why Walking Robots Split Brain and Reflexes Across Two Clocks

## Summary
Natural photographs occupy a razor-thin slice of all possible pixel grids, and real physical contact changes faster than any neural network can think. Push an image generator on one score with no anchor and it warps into neon glitches; send slow raw motor forces from a fixed simulator to a walking robot and it stumbles on the first real patch of gravel. Both domains survive only by respecting sharp reality boundaries.

## 1. Core Question & Direct Answer
**Why does unchecked score tuning distort image generators into weird cartoons, and why do simulated walking robots stumble the moment real floor friction or weight shifts?**

An image generator cleans random noise into a picture over many refinement steps and receives a quality score at the end. Pushing that score with no leash drags pixel trajectories outside realistic photography into strange patterns that fool the visual scorer while looking broken to humans. Holding a drift anchor back to the starting photo generator fixes composition without leaving reality. In walking robotics, a neural network running fifty times per second is fast enough to pick target joint angles, yet ten times too slow to catch sudden foot-impact shocks directly as raw motor force. Pairing a fifty-times-per-second target planner above a five-hundred-times-per-second local joint stabilizer—and varying weight, friction, and lag across parallel simulation runs—bridges rigid-body walking cleanly onto real floors.

## 2. Underlying Mechanism
Both problems live right on an abrupt reality wall. In image generation, every cleanup step subtly shifts millions of pixels; penalizing path drift back toward the pretrained photo generator lets tuning fix object counts and layout while preventing escape into artificial blind spots. In robotics, real foot strikes unfold in milliseconds: splitting control into a slower learned target setter over a ten-times-faster local spring-like joint stabilizer lets fast fixed math absorb impacts immediately, while randomizing simulator friction and mass prevents memorizing one idealized virtual floor.

**Exact condition that breaks it:** Randomizing rigid-body mass, friction, and delay transfers walking cleanly onto solid real floors, yet cannot teach cloth folding, flexible cable routing, or slippery delicate grasping because rigid physics engines never contain those soft-contact forces in the first place.

## 3. Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Both image generators and physical robots break abruptly rather than gracefully the instant optimization leaves valid boundaries—either outside natural images or outside the physical dynamics covered during training.
- **Why it is hard:** Live image products must run in just one to four generation steps (where compressing a slow tuned model afterward can wipe out its gains), while nimble real-world hand robotics faces four distinct gaps at once: lighting, soft-object physics, noisy sensors, and rare contact surprises.

## 4. Cause-and-Effect Chain
1. Why 1 — Why does unchecked score tuning turn photorealistic generators into garish neon glitches? Because dozens of unanchored refinement steps pull pixels outside natural photography into blind spots that trick the automated visual scorer.
1. Why 2 — Why does sending slow raw motor forces learned in one fixed simulator fail the instant real floor friction or weight changes? Because slow raw force commands leave twenty-millisecond gaps with zero fast local reflex to catch sudden foot slips.
1. Why 3 — Why does placing a five-hundred-times-per-second local joint stabilizer under a fifty-times-per-second target planner—plus varied simulator physics—stabilize real walking? Because the fast local loop absorbs physical bumps ten times quicker than the neural planner, and varied physics forces habits that hold across unfamiliar floors.
1. Why 4 — Why does rigid-body simulator randomization still fail on folding cloth or plugging flexible cables? Because tweaking numbers inside a rigid-body physics engine never creates missing bending, stretching, or fingertip-slip physics.
1. Why 5 — What deep limit unites image generation and physical robotics? Hard safety or reality wall: stepping outside the narrow zone of natural images or modeled physical forces causes sudden collapse.

## 5. Why the Fix Works
Anchoring pixel refinement back toward the pretrained image generator keeps outputs realistic while lifting prompt faithfulness; splitting robot control across a fifty-times-per-second learned planner and a five-hundred-times-per-second local joint loop—while letting the training score estimator inspect exact simulator physics as the live controller reads only real sensors—bridges rigid-body walking from simulation to real floors.

## 6. Research, Lab & Production Views (2026)
- **Universities:** Image-generation theory eliminates step-rounding drift during pixel refinement, while robotics transfer research cleanly separates simulator-to-real gaps into appearance, deformable contact physics, sensor noise, and rare disturbances.
- **Frontier Labs:** Modern image post-training scales direct few-step tuning up to massive generators while lifting prompt faithfulness sharply; parallel robotics platforms pair fast physics engines with realistic computer-rendered cameras.
- **Live Systems:** Commercial image serving requires direct few-step tuning so accuracy gains survive fast generation; direct simulator-to-real transfer now ships reliably for rigid walking, whereas soft manipulation still depends on blending real hardware and touch data.
- **Gap Between Papers and Real Use:** Both media generation and robotics fail sharply when pushed past their modeled boundary. Closing the gap requires direct anchoring—path anchoring for fast few-step image generators and real touch data alongside simulation for nimble robot hands.

## 7. Measured Lab Results
> Unanchored score tuning pushes image generators outside natural photography into weird glitches, while walking robots cross from simulation to real floors by pairing a slow neural target planner with a ten-times-faster local joint stabilizer trained across varied physics.

| Measured Quantity | Value |
|---|---|
| Realistic image share with no anchor | `0.0` |
| Real image quality with no anchor | `-3.0` |
| Realistic image share with a realism anchor | `0.805` |
| Real image quality with a realism anchor | `0.235` |
| Joint tracking error on familiar floor (slow raw force) | `0.2475` |
| Joint tracking error on shifted floor (slow raw force) | `0.4557` |
| Joint tracking error on familiar floor (fast joint loop) | `0.1432` |
| Joint tracking error on shifted floor (fast joint loop) | `0.1969` |
| Joint tracking error on shifted floor (fast loop + varied physics) | `0.1559` |

## 8. Related Concepts & Self-Check Questions
### Why Image Generators Need a Realism Fence When Tuned by Score
An image generator turns random static into a picture across multiple cleanup steps and earns one quality score at the finish. Pushing that score with no leash drags outputs out of natural photography into unnatural high-scoring glitches; holding a drift fence back to the starting photo generator keeps pictures realistic while improving prompt accuracy.

- **Mechanism:** Every cleanup step shifts millions of pixels slightly. When trial-and-score optimization pushes all steps against one imperfect visual scorer with no anchor, the generator escapes the thin slice of realistic photography into oversaturated artifacts that fool the scorer. Penalizing path drift back toward the starting generator lets the model correct object count and layout while staying inside genuine photography.
- **Worked numbers:** Without a drift fence, image score tuning drives virtually every output outside realistic photography into negative true visual quality; restoring the fence keeps the vast majority of generations naturally realistic while raising prompt adherence sharply.
- **Common mistake:** Assuming higher automated visual scorer ratings always indicate cleaner, more realistic photographs.
- **Where it stops working:** Setting the realism anchor too tight prevents legitimate layout improvements, while compressing a slow multi-step tuned model down to a few steps afterward can erase its gains unless tuned directly for few-step serving.

### Why Walking Robots Use a Slow Target Planner Above a Fast Joint Stabilizer
Commanding raw motor forces directly from a slow neural network trained on one fixed simulated floor fails the moment real floor friction, weight, or motor delay differs. Splitting control into a fifty-times-per-second neural target planner above a five-hundred-times-per-second local joint stabilizer—while varying simulator physics during training—cuts shifted-floor tracking errors dramatically.

- **Mechanism:** Real foot impacts happen far faster than a neural planner can recompute. If the neural network outputs raw motor torque fifty times a second, a sudden pebble bump goes uncorrected for twenty milliseconds and tips the robot over. Instead, the neural planner picks desired joint angles fifty times a second while a simple local math stabilizer checks actual angles against desired angles five hundred times a second and pushes smoothly back. Randomizing mass, friction, and delay across parallel simulations builds balance habits that tolerate real-world mismatch.
- **Worked numbers:** Switching from slow raw motor commands on a fixed floor to a ten-times-faster local joint loop trained across varied simulator physics cuts shifted-floor tracking error by roughly two-thirds.
- **Common mistake:** Expecting a robot trained to output raw motor forces on one clean simulated floor to stay upright on real terrain.
- **Where it stops working:** Varying rigid-body mass and friction handles solid-floor walking cleanly, yet fails on soft cloth, flexible cables, or slippery delicate grasping where rigid simulators lack the true contact physics.

## 9. Limits, What Would Show This Is Wrong & Primary Sources
- **Core limit:** Hard safety or reality wall (`boundary_constraint`)
- **Where it stops:** Simulator randomization stops working whenever real physical forces lie outside what the simulator models (cloth, cables, motor wear, unexpected communication lag); an overly rigid image anchor blocks needed compositional fixes.
- **What would show this is wrong:** If unanchored image score tuning stayed naturally photorealistic at extreme scorer values, or if slow raw motor forces trained on one fixed floor matched dual-clock control with varied physics on shifted real floors, this principle would be wrong.
- **Lab script:** `labs/lab08_rl_for_diffusion_and_sim2real_robotics.py`

**Research paper terminology:**
- **Denoising MDP, Flow-GRPO & DiffusionPOND / FDFO** — *treating each image cleanup step as a choice, adding controlled exploration, and training directly for fast 1–4 step image serving*
- **Dual-clock control (50 Hz / 500 Hz PD)** — *a 50-times-per-second learned target planner sitting above a 10× faster 500-times-per-second joint stabilizer*
- **Asymmetric actor-critic & Isaac Lab** — *letting the simulator training estimator see exact physics while the live robot reads only real sensors*

**Primary sources:**
  - `raw-material/auto-ingested/13.txt` (SHA-256: `8dc0631a75890e36513a37822d19bfc44883ca413961a89ba01f5beb37a05d80`, `complete_source_read`, 42 pages, Lecture 13: *Reinforcement Learning for Diffusion Models*, Aviv Rosenberg, Google Research).
  - `raw-material/auto-ingested/14.txt` (SHA-256: `cf83937602e36ec0ed1e1cb817b468b0ecc56a87ed8bc4e5b1a5212199c7b3b4`, `complete_source_read`, 49 pages, Lecture 14: *From RL to robotics: A hands-on crash course in making robots move*).
  - `raw-material/frontier-sources/rl-for-diffusion-post-training.md` (SHA-256: `274dae621dadde8c0277cb01060134153327fbc4faf2cb5c329d31ada066ee2c`, `complete_source_read`, *RL Post-Training for Diffusion and Flow Models: DDPO, DPOK, Continuous-Time Score RL, FDFO, and Few-Step RL (2023–2026)*).
  - `raw-material/frontier-sources/isaac-lab-sim2real-and-hybrid-data.md` (SHA-256: `d725a52e7aaa188dee0e199d9189e8fce45477a15acbac94333b4ba2d1c5509f`, `complete_source_read`, *NVIDIA Isaac Lab, Sim-to-Real Transfer, Actuator Modeling, and the Hybrid Sim+Real Data Frontier (2025–2026)*).
