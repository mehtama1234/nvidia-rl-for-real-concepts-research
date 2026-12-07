# Course Code & Exploration Notebook Audit (`NVlabs/rl-for-real`)

- **Upstream Repository:** `NVlabs/rl-for-real` (branch `main`)
- **Local Pinned Extracts:**
  - `raw-material/exercises/code/ex1-ppo/` (`main.py`, `solutions.py`, `rl_utils.py`, `extensions/actor_critic.py`, `tester.py`, `visualize.py`)
  - `raw-material/exercises/code/ex2-llm-sentiment/` (`train.py`, `rewards.py`, `rewards_solution.py`, `reward_utils.py`, `sentiment.py`, `data.py`, `evaluate.py`, `prompt_engineering.py`)
  - `raw-material/exercises/code/ex3-llm-reasoning/` (`train_grpo.py`, `grpo/trainer.py`, `grpo/config.py`, `grpo/dataset.py`, `grpo/eval_callback.py`, `grpo/utils.py`, `config/syllogism_toy.yaml`, `config/multi_tasks.yaml`)
  - `raw-material/exercises/08-exploration-notebook.md` (converted from `docs/notebooks/08-exploration.ipynb`, 23 cells)
- **Audit Scope:** Complete source read of core algorithm, reward, trainer, and exploration files across all four artifacts.

---

## 1. Exercise 1: REINFORCE → Actor-Critic → PPO (`ex1-ppo/`)

### 1.1 Architecture & Hyperparameter Contract
- **Environments:** `CartPole-v1`, `LunarLander-v3` (`main.py:41`), wrapped with `gym.wrappers.RecordEpisodeStatistics` and seeded at `SEED = 42` (`rl_utils.py:18-32`).
- **Networks (`rl_utils.py:37-73`):** Two **separate** MLPs (no shared trunk):
  - `PolicyNetwork`: `Linear(obs_dim, 64) → Tanh → Linear(64, 64) → Tanh → Linear(64, act_dim)` outputting categorical logits (`torch.distributions.Categorical(logits=logits)`).
  - `ValueNetwork`: `Linear(obs_dim, 64) → Tanh → Linear(64, 64) → Tanh → Linear(64, 1).squeeze(-1)`.
- **Rollout & Optimization Budget (`main.py:43-52`):**
  - `NUM_ITERATIONS = 100`, `NUM_STEPS = 4096`, `GAMMA = 1.0`.
  - REINFORCE uses `LR = 1e-3` with 1 gradient step per 4,096-step rollout (`main.py:288-300`).
  - PPO uses `PPO_LR = LR / 10` (`1e-4`), `PPO_CLIP_EPS = 0.2`, `PPO_UPDATE_EPOCHS = 10`, `PPO_MINIBATCH_SIZE = 256`—yielding **16 minibatches × 10 epochs = 160 gradient updates per rollout** (`main.py:361-385`).

### 1.2 Exact PPO Ratio Clipping (`solutions.py:53-58`)
```python
ratio = (new_log_probs - old_log_probs).exp()
clipped_ratio = torch.clamp(ratio, 1.0 - clip_eps, 1.0 + clip_eps)
loss = -torch.min(ratio * advantages, clipped_ratio * advantages).mean()
```
- Computes the exact importance ratio $r_t(\theta) = \exp(\log \pi_\theta(a_t \mid s_t) - \log \pi_{\theta_{\text{old}}}(a_t \mid s_t))$ in log-space for numerical stability.
- Takes the pessimistic lower bound $\min(r_t \hat{A}_t, \text{clip}(r_t, 1 - \epsilon, 1 + \epsilon)\hat{A}_t)$ with $\epsilon = 0.2$, zeroing the gradient whenever an update pushes $r_t > 1.2$ for $\hat{A}_t > 0$ or $r_t < 0.8$ for $\hat{A}_t < 0$.

### 1.3 GAE & Advantage Normalization (`main.py:177-203, 349-354`)
- `compute_gae` implements backward TD-residual recursion:
  $$\delta_t = r_t + \gamma V(s_{t+1})(1 - d_t) - V(s_t), \qquad \hat{A}_t = \delta_t + \gamma \lambda (1 - d_t)\hat{A}_{t+1}$$
  with `next_value = last_value` at $t = T - 1$ so mid-episode rollout truncations bootstrap from $V(s_T)$ rather than zeroing out remaining return (`main.py:138-139, 192-196`).
- **Crucial implementation detail:** The default argument is `gae_lambda = 1.0` (`main.py:177`) with `GAMMA = 1.0`, and `run_ppo` calls `compute_gae(...)` without overriding `gae_lambda` (`main.py:349-352`). Thus the shipped PPO actually uses **$\lambda = 1.0$ Monte-Carlo advantages with rollout-boundary bootstrapping** (`returns = advantages + values.detach()`), rather than $\lambda = 0.95$.
- **Normalization scope:** Advantages are normalized **once over the entire 4,096-step rollout** (`advantages = (advantages - advantages.mean()) / (advantages.std() + 1e-8)`, `main.py:354`), not per 256-step minibatch.

### 1.4 Value Loss & KL / Entropy Handling (`main.py:374-384`, `solutions.py:47-50`)
- **Value loss:** Unclipped MSE `F.mse_loss(value_net(obs), returns)` weighted by `0.5` in the combined loss `loss = policy_loss + 0.5 * value_loss` (`main.py:377`), optimized jointly with `policy` by a single Adam optimizer (`main.py:338-340`) and global gradient-norm clipping at `0.5` (`main.py:381-383`).
- **KL & entropy handling:** There is **zero entropy bonus** ($c_2 = 0$) and **zero explicit KL penalty or target-KL early stopping** in `ex1-ppo/main.py`. Policy trust-region stability relies strictly on the clipped surrogate ratio `[0.8, 1.2]`, the 10× smaller `PPO_LR = 1e-4`, and gradient-norm clipping `0.5`. By contrast, `extensions/actor_critic.py` uses separate Adam optimizers at `LR = 1e-3`, unnormalized $A_t = G_t - V(s_t)$ without rollout-boundary bootstrapping, and only 1 gradient pass per rollout.

---

## 2. Exercise 2: LLM Sentiment Fine-Tuning & Reward Hacking (`ex2-llm-sentiment/`)

### 2.1 Reward Model / Sentiment Scorer (`sentiment.py:25-115`, `rewards_solution.py:19-55`)
- **Base Policy & Trainer:** Fine-tunes `gpt2` using TRL's `GRPOTrainer` (`train.py:6-7, 387`) with default preset `max_steps=200`, `num_generations=8`, `per_device_train_batch_size=2`, `gradient_accumulation_steps=4`, `max_completion_length=64`, `learning_rate=1e-4`, `temperature=1.5`, and TRL internal `beta=0.0` (`train.py:268-279, 396`).
- **Pretrained Sentiment Classifier:** `nlptown/bert-base-multilingual-uncased-sentiment` (`sentiment.py:26`), a frozen 5-class star-rating classifier returning `probs = softmax(logits, dim=-1)` of shape `(batch, 5)` (`sentiment.py:73`).
- **Three Reward Modes (`reward_utils.py:136-146`, `rewards_solution.py:19-55, 141-155`):**
  1. `five_stars` (binary sparse): $1.0$ if $P(\text{5 stars}) \ge \text{threshold}$ (`0.9` in `rewards.py:32`, `0.8` in `rewards_solution.py:19`), else $0.0$.
  2. `expectation` (dense continuous): $\frac{\mathbb{E}[\text{stars}] - 1}{4} = \frac{\sum_{k=1}^{5} k \cdot P(\text{star}_k) - 1}{4} \in [0, 1]$.
  3. `custom` (`shaped_reward` solution): multiplies continuous sentiment by a target-length factor centered at 55 characters:
     $$r_{\text{shaped}} = \text{score} \cdot \frac{1}{1 + \left|\frac{\text{len}(\text{completion})}{55} - 1\right|}$$
- **Pipeline Order (`reward_utils.py:136-170`):** Step 1 computes base/shaped reward → Step 2 optionally negates (`--negate_reward`) → Step 3 subtracts the custom KL penalty (so KL is never negated when optimizing negative sentiment).

### 2.2 Exact KL Penalty Mechanics (`reward_utils.py:17-90`, `rewards_solution.py:70-135`)
- TRL's built-in KL coefficient `beta` defaults to `0.0` (`train.py:396`) so students implement token-level KL directly in the reward wrapper (`kl_coef = 5.0` default in `train.py:394`, `0.1` default in function signature).
- `compute_log_probs` concatenates `prompt + completion`, runs `torch.no_grad()` forward passes through both current `policy_model` and frozen `ref_model`, and extracts completion-only token log-probabilities at positions `start_idx .. seq_len - 2` (`reward_utils.py:77-88`).
- **Forward KL (`kl_penalty_forward`, `rewards_solution.py:70-92`):** Since samples come from $\pi$, estimates $D_{\text{KL}}(\pi \| \pi_{\text{ref}}) = \mathbb{E}_\pi[\log \pi - \log \pi_{\text{ref}}]$ via per-token mean:
  $$\text{penalty}_{\text{fwd}}(x) = \frac{\text{kl\_coef}}{T} \sum_{t=1}^{T} \left(\log \pi(x_t \mid x_{<t}) - \log \pi_{\text{ref}}(x_t \mid x_{<t})\right)$$
- **Backward / Reverse KL (`kl_penalty_backward`, `rewards_solution.py:95-134`):** Estimates $D_{\text{KL}}(\pi_{\text{ref}} \| \pi) = \mathbb{E}_{\pi_{\text{ref}}}[\log(\pi_{\text{ref}} / \pi)]$ from on-policy $\pi$ samples using a **per-token clipped importance-sampling approximation** (avoiding exploding/vanishing sequence-level products $\prod_t \frac{\pi_{\text{ref}}}{\pi}$):
  $$\text{penalty}_{\text{bwd}}(x) = \frac{\text{kl\_coef}}{T} \sum_{t=1}^{T} \min\!\left(\exp(\Delta_t),\, 100.0\right) \cdot \Delta_t, \qquad \Delta_t = \log \pi_{\text{ref}}(x_t \mid x_{<t}) - \log \pi(x_t \mid x_{<t})$$

### 2.3 How Reward Hacking Manifests & Is Diagnosed (`train.py:154-189`, `sentiment.py:121-227`)
- **Explicit Proxy-Gap Demonstration (`sentiment.py:122-167`):** `get_hackable_scores` computes `(positive word count) / (total word count)` against a 19-word positive lexicon—assigning `1.0` to degenerate nonsense like `"great great great"` while penalizing natural sentences like `"great movie"` (`0.5`).
- **Subtle Hacking Under the Real BERT Classifier (`train.py:154-189`):** Even with the real `nlptown` 5-star classifier and `kl_type="none"` (`beta=0.0`), GPT-2 shifts off the natural-language manifold—generating repetitive praise, overly short/long template phrases, or abrupt topic pivots that spike sentiment while degrading coherence.
- **Reference Perplexity Diagnostic (`train.py:164-189`):** `ValidationCallback` evaluates **both** `val/perplexity_mean` ($\exp(-\frac{1}{T}\sum_t \log \pi_{\text{ref}}(x_t))$ over the whole completion) AND `val/first_tokens_perplexity` (first 2 generated tokens only). As Question Q5 (`train.py:159-161`) highlights, a model can achieve **low full-sequence reference perplexity despite severe behavioral drift**: once the first 1–2 tokens abruptly pivot into a canned 5-star review template (causing high `first_tokens_perplexity`), the remaining tokens are self-consistent under GPT-2's prior, masking the distribution shift in average perplexity.

---

## 3. Exercise 3: LLM Reasoning with Verifiable Rewards (`ex3-llm-reasoning/`)

### 3.1 Exact Verifiable Reward & Grader Logic (`grpo/trainer.py:43-53, 112-204`)
`CustomGRPOTrainer` subclasses TRL's `GRPOTrainer` with two additive verifiable reward functions weighted `[1.0, 1.0]` (`config/syllogism_toy.yaml:72-74`, `config/multi_tasks.yaml:63-65`):
1. **Programmatic Accuracy Reward (`_accuracy_reward`, `grpo/trainer.py:112-126`):**
   - Extracts the candidate answer via `reasoning_gym.utils.extract_answer(completion)` (parsing the `<answer>...</answer>` span).
   - Evaluates deterministic correctness via `self.train_dataset.data.score_answer(answer, item)` against procedurally generated ground-truth metadata (`item`), eliminating any learned reward model.
2. **Regex Format Reward (`_format_reward`, `grpo/trainer.py:189-203`):**
   - Awards `+0.25` each for presence of `<think>`, `</think>`, `<answer>`, and `</answer>` (max `1.0`), using `re.search(r"\s*<tag>\s*", text)`.
   - **Notable verifier loophole / edge case:** Because `_format_reward` only checks independent regex presence (not tag ordering, non-empty content, or single occurrence), a completion containing empty or misordered tags still collects `1.0` format reward—demonstrating why format shaping must be kept subordinate to programmatic answer verification.

### 3.2 Rollout Grouping & Exploration-Variance Diagnostics (`grpo/trainer.py:128-188`)
- **Tasks & Models:**
  - `syllogism_toy.yaml`: `unsloth/Llama-3.2-1B-Instruct`, `dataset_size=10000`, `syllogism` (`invalid_ratio=0.3`), `max_steps=200`, `lr=1e-6`, `num_generations=4`, `max_completion_length=512`, `temperature=0.6`, `per_device_train_batch_size=8`, `gradient_accumulation_steps=1`.
  - `multi_tasks.yaml`: `Qwen/Qwen2.5-3B-Instruct`, `dataset_size=20000`, 4 training tasks (`number_filtering`, `string_insertion`, `family_relationships`, `maze`) + 1 held-out OOD transfer task (`base_conversion`) in `eval_datasets` (`multi_tasks.yaml:24, 28`), `lr=3e-6`, `num_generations=4`, `max_completion_length=384`, `gradient_accumulation_steps=2`.
- **Group-Relative Variance Diagnostic (`_log_variance`, `grpo/trainer.py:128-188`):**
  - Reshapes flat batch rewards into `num_prompts = len(rewards) // num_gens` groups of size `G = num_generations` (`4`).
  - Tracks `train/reward_variance_pct` (`len(set(group_rewards)) > 1`) and `train/answer_variance_pct` (`len(set(group_answers)) > 1`).
  - **Why this metric is decisive in GRPO:** Because GRPO computes group-relative advantages $\hat{A}_{i} = (r_i - \bar{r}_{\text{group}}) / (\sigma_{\text{group}} + \varepsilon)$, any prompt whose $G=4$ rollouts all receive identical rewards (`0%` variance—either all fail on a too-hard task or all succeed on an already-solved task) produces **identically zero advantage and zero policy gradient**. Tracking `reward_variance_pct` vs. `answer_variance_pct` immediately distinguishes *exploration collapse* (zero answer variance) from *difficulty mismatch* (varied answers that all score 0).

### 3.3 Credit Assignment Structure
- Inherits TRL `GRPOTrainer`'s critic-free sequence-level credit assignment: each completion's scalar sum $R_i = w_{\text{acc}} R_{\text{acc}, i} + w_{\text{fmt}} R_{\text{fmt}, i}$ is standardized within its $G=4$ rollout group and broadcast **uniformly across every token** in the up-to-512-token `<think>...</think><answer>...</answer>` trace.
- Consequently, there is no learned value critic and no per-step process reward model (PRM)—making the setup directly vulnerable to the uniform token credit-assignment bottleneck analyzed in `raw-material/frontier-sources/rlvr-credit-assignment-and-verifier-gaming.md`.

---

## 4. Exploration Notebook: Diabolical Combination Lock (`08-exploration-notebook.md`)

### 4.1 Environment Construction (`DiabolicalCombinationLock`, Cells 4–6)
- Adapted from Misra et al. (2020, `microsoft/Intrepid`) with a single good chain of length $H \in \{5, 10, 15\}$ and $|\mathcal{A}| = 3$ actions:
  - **Transitions:** In `GOOD` state at step $h$, only the secret action $u_h$ advances to `(GOOD, h+1)`; any wrong action transitions irreversibly to the absorbing `BAD` chain for the rest of the episode.
  - **Anti-shaped reward trap:** Opening the lock at $h = H - 1$ yields `final_reward = 5.0`, whereas falling into the `BAD` chain gives an immediate misleading reward `0.1 * Bernoulli(0.5)` (expected `0.05`).
  - **Rich noisy observations:** Encodes `[one-hot state (3); one-hot step (H+1)] + N(0, 0.1^2 I)` and projects through a Sylvester Hadamard matrix $R$ (`hadamard(3 + H + 1)`, mixing all coordinates so tabular counting cannot read raw state indices directly).
  - **Random-walk odds:** Uniform random actions open the lock with probability $3^{-H}$ ($1/243$ at $H=5$, $1/59{,}049$ at $H=10$, $1/14{,}348{,}907$ at $H=15$).

### 4.2 Agents & RND Implementation (`RND`, `DQNAgent`, Cells 8–11)
- **DQN Backbone:** 2-hidden-layer 128-unit ReLU MLP (`q`, `q_target` synced every `target_every = 50` updates), `epsilon = 0.01`, `gamma = 0.99`, `lr = 1e-3`, `batch_size = 64`, `buffer_size = 10_000`.
- **Multi-Head RND (`RND`, Cell 9):** Maintains `n_heads = H` frozen random target MLPs $f^*_k$ and trainable predictor MLPs $\hat{f}_{\theta, k}$ (`out_dim = 64`, `lr = 5e-4`, grad-norm clip `1.0`).
  - Input observations are whitened via `RunningStats` and clamped to `[-5, 5]`.
  - Raw intrinsic error $r_{\text{int}}(s) = \frac{1}{K}\sum_{k=1}^{K} \|\hat{f}_{\theta, k}(x) - f^*_k(x)\|_2^2$.
  - Normalized bonus divides by running error std and clamps to `[0, 5]`: `error / sqrt(err_stats.var + 1e-8)`.
  - In `DQNAgent.train()`, the bonus is **recomputed dynamically from the current predictor** on `next_obs` (`rewards + beta * rnd.bonus(next_obs)` with $\beta = 0.1$ normalized, $\beta = 0.2$ raw), then `rnd.train_step(obs)` fits predictors on visited states.

### 4.3 Empirical Results Across $H \in \{5, 10, 15\}$ (5 Seeds, Cells 14 & 20)
Budget = `400 * H` episodes (`2,000` at $H=5$, `4,000` at $H=10$, `6,000` at $H=15$):

| Horizon $H$ | Agent | First-Success Episode (5 Seeds) | Mean First Success | $\beta \cdot \text{bonus}$ / step (First 100 → Last 100 eps) |
| :--- | :--- | :--- | :---: | :---: |
| $H = 5$ | `ε-greedy only` | `[1099, 89, 321, 232, 98]` | **367.8** | — |
| $H = 5$ | `ε-greedy + RND` (norm, $\beta=0.1$) | `[57, 135, 39, 122, 138]` | **98.2** (3.7× faster) | `0.079 → 0.025` |
| $H = 5$ | `ε-greedy + RND (raw)` ($\beta=0.2$) | `[53, 695, 41, 249, 333]` | **274.2** | `0.069 → 0.008` |
| $H = 10$ | `ε-greedy only` | `[2614, 965, 901, 1209, 953]` | **1328.4** | — |
| $H = 10$ | `ε-greedy + RND` (norm, $\beta=0.1$) | `[1222, 1108, 797, 486, 758]` | **874.2** (1.5× faster) | `0.043 → 0.020` |
| $H = 10$ | `ε-greedy + RND (raw)` ($\beta=0.2$) | `[1154, 846, 846, 2135, 560]` | **1108.2** | `0.038 → 0.003` |
| $H = 15$ | `ε-greedy only` | `[1101, 3298, 1322, 1279, 749]` | **1549.8** | — |
| $H = 15$ | `ε-greedy + RND` (norm, $\beta=0.1$) | `[962, 482, 1074, 509, 769]` | **759.2** (2.0× faster) | `0.035 → 0.026` |
| $H = 15$ | `ε-greedy + RND (raw)` ($\beta=0.2$) | `[678, 3546, 2187, 1373, 720]` | **1700.8** | `0.029 → 0.003` |

### 4.4 Why $\epsilon$-Greedy Fails vs. Deliberate Optimism (Cell 23)
1. **Dithering + Anti-Shaped Trap:** Pure $\epsilon$-greedy ($\epsilon = 0.01$) suffers two compounding failures: (a) unguided random actions must hit $H$ consecutive right choices ($|\mathcal{A}|^{-H}$ odds), and (b) the misleading `0.05` mean reward for falling into the bad chain actively trains greedy Q-values to **prefer** exiting the good chain early.
2. **Accidental vs. Deliberate Optimism:** $\epsilon$-greedy only solves the lock at all because random neural-network initialization assigns arbitrary high Q-values to unvisited states, creating fragile "accidental optimism." RND makes optimism deliberate by tying the intrinsic bonus to prediction error (an inverse-visit-count surrogate analogous to UCB's $\sqrt{\log t / N(s,a)}$).
3. **Why Running-Std Normalization Is Essential:** As $H$ grows, raw RND error shrinks (`0.069 → 0.029` early; `0.008 → 0.003` late), falling well below the `0.05` misleading bad-chain reward so `RND (raw)` degrades to *worse* than $\epsilon$-greedy at $H=15$ (`1700.8` vs. `1549.8`). Normalizing by running error standard deviation preserves scale across horizons—while introducing a known caveat (late-training bonus drift if error std shrinks faster than error mean) and remaining vulnerable to irreducible observation noise ("Noisy TV" trap).
