# How do you discover a rare winning path when real trials are too costly to guess blindly?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** map, practice, unknown, bonus, static

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can an agent reuse scarce real experience to plan ahead and aim its trials toward genuinely unknown paths instead of guessing blindly?

When real trials are scarce, guessing at random wastes almost every attempt before ever hitting a rare winning chain. Instead, you build a mental map to practice moves cheaply in imagination, and you add an optimism bonus that pulls you toward unknown places you have barely tested. The answer changes when your map has systematic errors or when endless random static tricks the bonus into staring at noise instead of real structure.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Combined learned world models and lookahead planning (MPC, MCTS, AlphaZero, MuZero, Dreamer) with uncertainty-directed exploration (UCB, Optimistic Q-Learning, and Random Network Distillation) across Lectures 06 and 07-08.
2. **Why it helps:** Imagining trajectories inside a world model multiplies policy updates per real environment step, while propagating count-based or prediction-error optimism bonuses backward through Bellman updates guides the agent straight to under-sampled states instead of suffering exponential random-walk odds.
3. **Why that matters:** Directly attacks the sample-support limit: in physical robotics or long-horizon sparse tasks, real-world interaction samples are too scarce to cover every state-action sequence by undirected trial and error.
4. **Simple picture:** An explorer in an unmapped canyon sketches a map from each hike, rehearses routes on paper before climbing, and prioritizes forks marked blank on the map—unless a waterfall of meaningless white noise keeps drawing their eyes.
5. **What would disprove it:** If undirected epsilon-greedy exploration solves deep combination locks (horizon H >= 10) in polynomial episodes, or if a model-based planner outperforms real-world rollouts even when its learned dynamics model systematically predicts the wrong sign of rewards, this explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A new restaurant critic trying ten diners with a fixed lunch budget gives extra benefit of the doubt to places tried only once, while mentally rehearsing travel routes between neighborhoods before leaving.
- **Where the analogy breaks:** A human critic easily ignores a flickering neon sign as meaningless clutter, whereas a prediction-error curiosity bonus treats unpredictable random static as permanent novelty and gets stuck watching it.
- **Boundary / counterexample:** Model-based RL pays in model bias and planning compute when assumptions mismatch reality, and RND-style prediction-error bonuses break completely in the presence of unpredictable exogenous distractors (the Noisy TV problem). Published MBRL evidence also ranges from physical robots (DayDreamer) down to theoretical and simulated case studies.
- **Transfer puzzle:** An autonomous indoor rover uses a prediction-error curiosity bonus to map an office building with a 10-step locked corridor leading to its charging dock. Halfway down the hall, a glass window overlooks a busy street with constantly changing traffic. *Predict where the rover will get stuck and explain why standard prediction-error curiosity fails there.*
  - *Strong answer:* Predicts the rover will park in front of the window staring at street traffic (the Noisy TV trap) because exogenous traffic stays unpredictable, keeping its prediction-error bonus permanently high instead of decaying with visits.
  - *Common misconception:* Assumes the rover will quickly learn to predict street traffic and move on, or assumes random epsilon-greedy wandering would reliably solve the 10-step locked corridor instead.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Model Predictive Control (MPC)** (practicing a sequence of moves on your map, executing only the first step, and replanning from the new reality), **Latent World Model (MuZero / Dreamer)** (a compressed mental map that predicts only what matters for scores and decisions instead of raw pixels), **Upper Confidence Bound (UCB)** (choosing the option with the highest score plus an unknown-path bonus that shrinks as you test it), **Random Network Distillation (RND)** (measuring how unknown a state is by how poorly a trained network mimics a fixed random target there)
- **Source:** `research/deep-surveys/04-model-based-rl-and-deep-exploration.md` (SHA-256: `29ca92db2e72b127…`)
- **What proof does not establish:** Neither deck provides a general solved algorithm for filtering exogenous Noisy-TV distractors in real-world high-dimensional tasks or open-ended LLM exploration.
