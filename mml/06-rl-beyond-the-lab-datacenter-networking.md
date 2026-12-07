# How can network cards avoid traffic jams and save power without talking to each other?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** delay, lane, rule, nap, mirror

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can thousands of fast senders share one cable and nap during quiet gaps without sending extra coordination messages?

Each sender feels the same line delay when a shared lane fills up, so a well-shaped goal makes every sender settle on a fair speed alone. Simple decision trees run inside tiny chip budgets, letting cards keep learning live instead of freezing old rules. Two ends of a cable can also take a power nap together by reading mirror-image quiet gaps with the exact same fixed rule. If the two ends read mismatched clocks or wake too late, messages stall and power savings vanish.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** RLCC, GBRL, and LinkRL match the model class to NIC/switch silicon (integer boosted trees at 0.9 us and 9.3K-param INT8 nets at 175 ns), encode fair-equilibrium rewards and symmetric link-end observations for zero-message coordination, and train trees directly on live hardware.
2. **Why it helps:** Integer trees execute in 0.9 us instead of 450 us for an LSTM so rate cuts happen inside one RTT, training directly in tree space removes iterative distillation drift, and feeding identical symmetric features to a shared deterministic policy forces both link ends to choose sleep or wake together without messaging.
3. **Why that matters:** It directly mitigates the feedback_or_delay limit: delayed RTT congestion signals and >100 us link wake-up penalties no longer cause incast packet drops, slow-inference oscillations, or desynchronized sleep stalls.
4. **Simple picture:** Imagine two drawbridge operators on opposite riverbanks with broken radios: if both follow the exact same printed checklist using only the shared boat-gap schedule they both see, they lower and raise the bridge in lockstep without a single phone call.
5. **What would disprove it:** If removing symmetric features from LinkRL does not collapse net GPU throughput gain (reported drop: 8.9% to 1.6%), or if running a 17 us MLP on live NICs matches the 0.9 us tree's goodput (reported: 0.33 vs 0.86), the hardware-and-symmetry causal claim is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Drivers merging onto a single highway ramp cannot phone each other, yet everyone reacts to the same brake-light delay ahead and settles into a steady pace when they share the same courteous rule.
- **Where the analogy breaks:** Human drivers react in seconds with visual sightlines; datacenter NICs make multiplicative rate decisions every few microseconds on RISC-V cores with no floating-point hardware, and link sleep incurs a >100 microsecond hardware wake-up latency.
- **Boundary / counterexample:** Live online RL still faces open risks around safe exploration on production traffic, continual learning without forgetting, and bounding tree ensemble size as updates accumulate.
- **Transfer puzzle:** Two battery-powered weather buoys connected by a slow radio link want to turn off their radios between storm bursts to save power, but turning a radio on takes 10 seconds and they cannot send wake-up handshakes while asleep. *How should the buoys decide when to sleep and wake without handshakes, and what happens if one buoy uses its own local wave sensor that the other buoy cannot see?*
  - *Strong answer:* Run one shared deterministic policy on strictly symmetric history visible to both buoys (past transmission gaps and time in state); adding a private local wave sensor breaks input symmetry, causing desynchronized wake-ups and dropped bursts.
  - *Common misconception:* Assumes giving each buoy more local sensor features will always make its sleep decisions better, ignoring that asymmetric inputs destroy zero-message coordination.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **RLCC & ADPG (Analytic Deterministic Policy Gradient)** (critic-free congestion control that uses a fair-equilibrium reward so flows balance a shared lane from local delay alone), **GBRL (Gradient Boosting Reinforcement Learning)** (updating tiny if-else decision trees directly via functional policy gradients so the network card runs the exact rule being trained), **Split-RL** (using training-only guidance labels to separate conflicting tree updates into different leaves), **LinkRL (Agreement by Construction)** (feeding mirror-image idle-gap history into one shared fixed rule so both cable ends nap and wake together without messages)
- **Source:** `research/deep-surveys/06-rl-beyond-the-lab-datacenter-networking.md` (SHA-256: `8dc95728535f2fd1…`)
- **What proof does not establish:** Lecture 10 reports live ConnectX-6Dx/ConnectX-8 and validated-simulator LinkRL gains, but notes that safe production exploration, continual learning without forgetting, and bounded tree compression remain open research problems.
