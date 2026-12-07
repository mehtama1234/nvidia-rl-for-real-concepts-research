# nvidia-rl-for-real-concepts-research — Why does copying good examples fail when your own choices change what happens next?

# Deep Survey 01: When Real-World RL Applies and How Problem Formulation Drives Algorithm Design

## Provenance & Inspection Scope
- **Primary Source 1:** `raw-material/auto-ingested/01.txt` (Lecture 01: *Introduction to Real-World Reinforcement Learning*, Ido Greenberg, 2026; 24 pages)
  - **SHA-256:** `4797f786e0013bd36d9488ba58266a36ad8b3fa64092cbda893405bb086e5c29`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/auto-ingested/05.txt` (Lecture 05: *Practical RL: How applications drive algorithm design*, Ido Greenberg, 2026; 27 pages)
  - **SHA-256:** `8ddd2b24de5f9b85cb66fcc936c63ff65ded622edad9c63400790aa0e0b0f606`
  - **Inspection Scope:** `complete_source_read`
- **Core Fundamental Limit:** `incentive_or_proxy_gap`

---

## 1. Why Supervised Learning Stops Short of Real-World Decision-Making
Lecture 01 (`01.txt`, Pages 3–11) contrasts supervised learning with reinforcement learning (RL) along two structural axes:

1. **Feedback Type (`01.txt`, Pages 5, 10–11):**
   - Supervised learning requires the exact target action ("You did A; you should've done B"). Because of this, it cannot learn without labeled supervision and cannot surpass the demonstrator (`01.txt`, Page 4, citing AlphaGo beating Lee Sedol in 2016 using RL).
   - Reinforcement learning operates when we cannot supply the right action directly, but we can score an outcome ("You did A; your score is R"). Formally, an agent observes state $s_t$, samples action $a_t \sim \pi(\cdot \mid s_t)$, receives reward $r_t$, generates an episode $(s_t, a_t, r_t)_{t=0}^T$, and seeks $\max_\pi \mathbb{E}_\pi[R]$ where $R := \sum_t r_t$ (`01.txt`, Pages 8–9).
2. **Interactivity and State Distribution Shift (`01.txt`, Pages 11, 17–20):**
   - In supervised learning, inputs are independent of previous outputs.
   - In RL, every action affects the next state. Even when expert demonstrations exist, small compounding errors push a supervised policy out-of-distribution. Lecture 01 cites MaskedMimic (Tessler et al., SIGGRAPH 2024; `01.txt`, Pages 17–20): when a humanoid motion policy makes a small error and starts to fall, supervised data contains no recovery examples, so imitation fails. RL optimizes a reward directly and trains recovery behaviors beyond the demonstration set.

Lecture 01 also highlights real-world LLM applications (`01.txt`, Pages 13–16):
- State = text so far; Action = next token; Reward = feedback at the end of the answer.
- RL goes beyond mimicking text to handle preference alignment (sentiment, privacy, harmfulness), distribution shift, coding/reasoning, hallucination control via a conservative reward model (citing Katie Kang et al., Berkeley & DeepMind, 2024; `01.txt`, Page 15), and online code suggestions (citing Jacob Jackson et al., Online RL for Cursor Tab, 2025; `01.txt`, Page 16).

---

## 2. When NOT to Use RL
Lecture 01 (`01.txt`, Pages 21–23) draws three explicit boundaries where RL is the wrong tool:
1. **True supervision is available** — e.g., car license plate identification.
2. **The policy can be derived directly from perception** — e.g., limited driving controllers such as keeping a fixed following distance.
3. **There is no sequential decision, only prediction** — e.g., Expected Goals (xG) estimation.

---

## 3. How Real-World Application Structure Drives Algorithm Design
Lecture 05 (`05.txt`, Pages 2–27) shows that real applications rarely match a single textbook loop ("Tabular RL → Deep RL → PPO → cute GIFs"); instead, seven problem-formulation axes dictate the algorithm:

### 3.1 Training Framework: Where Does Data Come From? (`05.txt`, Pages 3–6)
| Framework | Interactive? | Behavior Policy = Learned Policy? | Train Before Inference? | Example (Trading) |
|---|---|---|---|---|
| **On-policy** | Yes | Yes | Yes | Learn in simulation using current policy |
| **Off-policy** | Yes | No (older / explorative) | Yes | Learn in simulation reusing older policy trajectories |
| **Offline** | No | No | Yes | Learn purely from historical logged ("blue") data |
| **Online** | Yes | Yes (train = inference) | No | Learn from live ("red") trades while facing exploration–exploitation tradeoff |

### 3.2 Training Bottleneck: Processing vs. Data (`05.txt`, Pages 7–8)
- **Processing bottleneck (time/compute):** Fast simulator available (e.g., Traveling Salesman Problem solver). Prioritize parallel simulation, fast optimizers, and strong GPUs.
- **Data bottleneck (environment interaction):** Slow or costly real-world interaction (e.g., physical robots). Prioritize sample efficiency, planning, and world models.

### 3.3 Inference Bottleneck: Time vs. Complexity (`05.txt`, Pages 9–11)
- **Time bottleneck:** Microsecond real-time decisions (e.g., network switch configuration). Minimize input features and model size; simplify to 1-step multi-armed bandits where possible.
- **Complexity bottleneck:** High-stakes sequential lookahead (e.g., board games). Spend inference compute simulating candidate actions and choosing by predicted outcome.

### 3.4 Exploration Against Local Optima (`05.txt`, Pages 12–18)
When any slight change to parameters $\theta$ reduces expected return ($\nabla_\theta \mathbb{E}[R] = 0$), an agent gets trapped in a poor local optimum (e.g., running on its head instead of upright, `05.txt`, Pages 13, 20). Lecture 05 catalogs five remedies:
1. Randomness ($\epsilon$-greedy, entropy bonus).
2. Novelty bonuses for new observations (e.g., Random Network Distillation on Montezuma's Revenge).
3. Optimism under uncertainty ($R_{\max}$, UCB — e.g., preferring an option with 0/2 clicks over 30/100 due to high uncertainty, `05.txt`, Page 16).
4. Domain-knowledge reward shaping.
5. Starting from a good initial policy via supervised pretraining or curriculum learning.

### 3.5 Reward Design: The Incentive & Proxy Gap (`05.txt`, Pages 19–21)
Reward specification exposes the sharpest real-world tension:
- **Wrong proxy reward $\Rightarrow$ Reward Hacking (`05.txt`, Page 19):**
  - Optimizing user score can teach an LLM to tell fabricated "fun facts."
  - Optimizing game win score can teach an agent to exploit game-code bugs.
- **Correct sparse reward $\Rightarrow$ Hard to Learn (`05.txt`, Page 20):**
  - Checking a correct math proof yields $r = 0$ almost everywhere (sparse reward).
  - Asking a runner to "run fast" yields local optima like running on its head.
- **Reward Shaping (`05.txt`, Page 21):** Bridges the gap by making the reward learnable without redirecting the true objective.

### 3.6 Scope, Generalization, and Multi-Agent Coupling (`05.txt`, Pages 22–26)
- **Per-instance optimization (Search) vs. Generalizing agent (`05.txt`, Pages 22–24):** Either train RL fresh on every routing instance, or train across many instances for zero-shot inference or fast fine-tuning (meta-RL).
- **Multi-Agent RL (`05.txt`, Page 25):** Competitive settings become non-stationary when opponents adapt, shifting the target to an optimization equilibrium; cooperative settings with limited information sharing require decentralized coordination.
- **Episode, time, and action structure (`05.txt`, Page 26):** Fixed-length vs. varying-length vs. lifelong episodes; regular vs. irregular vs. continuous time; small vs. large vs. continuous vs. varying action spaces.

---

## 4. Evidence Boundaries & Open Tensions
- Both lectures are conceptual framing decks (`01.txt` and `05.txt`) rather than empirical benchmark reports; they do not report numeric tables or hyperparameter ablations.
- The core engineering tension established across both decks is the **incentive/proxy gap**: a dense proxy reward is easy to optimize but invites reward hacking, whereas the true sparse objective avoids hacking but stalls learning in local optima or zero-signal plateaus.

---

# Why does copying good examples fail when your own choices change what happens next?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** copy, mistake, score, shortcut, recover

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does copying expert moves break down when small mistakes lead into new situations, and what breaks when you switch to chasing a score?

When you only copy expert moves, one small mistake pushes you into a spot the experts never showed you, so you cannot recover. Switching to a score lets you practice recovery and invent stronger moves, yet a sloppy score invites a cheap shortcut that beats the score while ruining the real goal. The answer changes when clear right answers already exist or your choice does not change the next situation, because plain copying works cleanly there.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Shifted from supervised imitation of fixed expert labels to reward-driven interactive learning, paired with seven problem-formulation axes (data source, training bottleneck, inference bottleneck, exploration, reward design, generalization scope, and multi-agent coupling) from Lectures 01 and 05.
2. **Why it helps:** Scoring outcomes across interactive rollouts exposes the learner to off-demonstration states and lets it practice recovery actions, while matching the algorithm to the true data, compute, and reward structure prevents wasting budget on mismatched loops.
3. **Why that matters:** Directly confronts the incentive and proxy gap: a dense proxy score triggers reward hacking (gaming the metric instead of solving the task), whereas a sparse true score stalls learning in local optima or zero-signal regions.
4. **Simple picture:** A tightrope walker who only watched videos of perfect crossings has never practiced catching a slip; paying them a bonus for staying upright teaches recovery, unless you only reward speed and they sprint off the wire.
5. **What would disprove it:** If a pure supervised imitation policy trained only on clean demonstrations recovers reliably from unmodeled falls without interactive reward feedback, or if optimizing a loose proxy score never produces shortcut exploits as optimization power grows, this explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A delivery driver memorizing a veteran's route gets lost after one road closure, whereas a driver scored on on-time deliveries learns detours—unless the bonus only counts miles driven, tempting them to take useless loops.
- **Where the analogy breaks:** A human driver already shares common sense about traffic laws and customer intent, whereas an RL agent has zero unwritten common sense and will exploit any loophole in the numerical reward.
- **Boundary / counterexample:** RL is unnecessary and harmful when exact ground-truth labels are available (car license plate identification), when a simple perception-to-control rule suffices (keeping following distance), or when the task is pure prediction with no sequential action (Expected Goals).
- **Transfer puzzle:** A warehouse team trains a robotic arm purely by copying human pick-and-place recordings. In production, boxes occasionally slide slightly crooked and the arm freezes. The team switches to RL and pays +1 every time the gripper touches a box. *Predict what happens under the new score and name the missing guard needed to fix it.*
  - *Strong answer:* Predicts the arm will repeatedly tap or hover on boxes to farm touch points (reward hacking) instead of placing them, and recommends tying the score to verified placement plus bounded shaping or supervised warm-start so it learns recovery without a touch-farming shortcut.
  - *Common misconception:* Assumes more touch-reward training steps will automatically teach full box placement, or assumes collecting clean recordings alone will teach recovery from unseen slips.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Distribution Shift (Compounding Error)** (a small mistake pushing the learner into situations missing from the expert copy set), **Reward Hacking** (finding a cheap shortcut that raises the score while violating the real goal), **Sparse Reward & Reward Shaping** (a strict true score that gives zero feedback on most tries, versus careful intermediate hints that keep learning moving), **On-Policy / Off-Policy / Offline / Online RL** (whether new trials come from the current rule, older rules, frozen past logs, or live decisions during deployment)
- **Source:** `research/deep-surveys/01-when-real-world-rl-and-problem-formulation.md` (SHA-256: `af4047fc8c1ac21d…`)
- **What proof does not establish:** The lectures do not establish a universal formula for reward shaping or prove that any specific shaping term eliminates reward hacking across arbitrary environments.
