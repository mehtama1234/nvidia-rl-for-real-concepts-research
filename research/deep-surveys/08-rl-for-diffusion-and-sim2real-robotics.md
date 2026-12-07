# Deep Survey 08: RL for Diffusion Models and Sim-to-Real Robotics

## Evidence Pinning
- **Primary local sources:**
  - `raw-material/auto-ingested/13.txt` (SHA-256: `8dc0631a75890e36513a37822d19bfc44883ca413961a89ba01f5beb37a05d80`, `complete_source_read`, 42 pages, Lecture 13: *Reinforcement Learning for Diffusion Models*, Aviv Rosenberg, Google Research).
  - `raw-material/auto-ingested/14.txt` (SHA-256: `cf83937602e36ec0ed1e1cb817b468b0ecc56a87ed8bc4e5b1a5212199c7b3b4`, `complete_source_read`, 49 pages, Lecture 14: *From RL to robotics*).
- **Fundamental Limit:** `boundary_constraint` — both generative denoising and physical robot control must operate inside strict physical, contact, actuator, and likelihood boundaries: pushing past a reward boundary causes visual/safety collapse in diffusion, while crossing joint, contact, latency, or dynamics boundaries causes immediate falls and sim-to-real failure in robots.

---

## 1. RL for Diffusion Models: From Density Mimicry to Reward Alignment (Lecture 13)
Standard diffusion models learn a reverse Gaussian denoising chain $p_\theta(x_{t-1} \mid x_t)$ by minimizing a simplified ELBO (MSE noise prediction $\|\varepsilon - \varepsilon_\theta(x_t, t)\|^2$) (`13.txt`, Pages 10–15/42). Because maximum likelihood only mimics $P(\text{data})$, it cannot directly optimize external or non-differentiable objectives such as aesthetics, safety constraints, OCR accuracy, VLM judges, or collision-free robot trajectories (`13.txt`, Pages 5–7, 16/42).

### The Denoising MDP Trick (`13.txt`, Pages 18–21/42)
Although prompt-to-image generation is fundamentally a contextual bandit, casting the $T$-step denoising chain as an MDP yields tractable per-step Gaussian log-likelihoods (`13.txt`, Pages 18–19/42):
- **State:** $s_t = (c, t, x_t)$; **Action:** $a_t = x_{t-1}$; **Policy:** $\pi_\theta(a_t \mid s_t) = \mathcal{N}(\mu_\theta(x_t, t, c), \sigma_t^2 I)$.
- **Transition:** Deterministic $s_{t-1} = (c, t-1, a_t)$; **Reward:** $r(x_0, c)$ only at the terminal step $t=0$.
- **Two massive RL challenges:** (1) extreme reward sparsity across ~50 denoising steps (every step receives the same advantage), and (2) huge continuous action dimension (e.g., Stable Diffusion 1.4 latent $4 \times 64 \times 64 = 16{,}384$ dims), making per-step likelihood ratios fragile (`13.txt`, Page 21/42).

### Unified KL-Tilted Objective and Four Algorithm Families (`13.txt`, Pages 8, 20, 23–30/42)
All methods target the KL-tilted distribution $p^* \propto p_{\text{ref}} e^{r/\beta}$; as $\beta \to 0$, $p^*$ collapses onto $\arg\max r$, causing reward hacking (e.g., incompressible noise or gibberish text fooling a counting judge) (`13.txt`, Pages 8, 28/42):
1. **Weighted likelihood (RWR / filtered fine-tuning):** Reweights samples by $e^{r/\beta}$ through the ELBO; off-policy and stable, but approximate via ELBO (top-10% discards 90% of samples) (`13.txt`, Page 24/42).
2. **Policy gradient (DDPO, Flow-GRPO):** DDPO (Black et al., ICLR 2024) standardizes reward per prompt $A = (r - \mu_c)/\sigma_c$ with no critic and $\beta = 0$ (relying on early stopping). `DDPO-IS` reuses each 256×50 rollout batch for 4 minibatch PPO-clipped updates, requiring a tiny clip range $\varepsilon = 10^{-4}$ because small $\sigma_t$ amplifies $\log \rho_t$ with std $\|\Delta\mu\|/\sigma_t$ (`13.txt`, Pages 25–27/42). Flow-GRPO restores $\beta > 0$ KL anchoring (`13.txt`, Page 28/42).
3. **Offline preference optimization (Diffusion-DPO, Wallace et al., 2023):** Replaces intractable $\log p_\theta$ with the ELBO inside Bradley-Terry on preference pairs $(x_w, x_l)$—no rollouts or reward model, but cannot explore beyond the offline dataset (`13.txt`, Pages 29–30/42).
4. **Pathwise gradient (DRaFT, AlignProp, ReFL):** Backpropagates differentiable rewards through the sampling chain (`13.txt`, Pages 20, 23/42).

### Discrete Diffusion and Diffusion Policies for RL (`13.txt`, Pages 32–40/42)
For discrete tokens, graphs, or combinatorial action tuples $a = (a_1, \dots, a_K) \in \mathcal{A}^K$ (where $|\mathcal{A}|^K$ breaks softmax heads), **D3PM / masked absorbing diffusion** replaces Gaussian noise with transition matrices $Q_t$ and weighted cross-entropy on `[MASK]` tokens (`13.txt`, Pages 32–35/42). **RL-D²** (Ma, Nabati, Rosenberg et al., 2025) uses masked discrete diffusion as the RL policy itself via Policy Mirror Descent ($\pi_{\text{MD}}^k \propto \pi_k e^{A/\lambda}$), contrasting **Forward KL (FKL)** (mass-covering, weighted ELBO, off-policy reusable) with **Reverse KL (RKL)** (mode-seeking, augmented denoising MDP with PPO clipping, no ELBO approximation) (`13.txt`, Pages 36–39/42).

---

## 2. From RL to Physical Robotics and Sim-to-Real Transfer (Lecture 14)
Lecture 14 frames robotic RL around three boundary questions: what the policy controls, how it learns motion, and why it fails outside training (`14.txt`, Page 10/49).

### The Physical Control Interface (`14.txt`, Pages 11–18/49)
- **Floating-base contact dynamics:** Unlike bolted fixed-base arms, legged robots have a 6-DOF unactuated floating base (pelvis) that can only accelerate or balance through changing ground contact forces (`14.txt`, Pages 12–13/49).
- **Asymmetric actor-critic:** The deployed actor sees only onboard proprioception (joint encoders, IMU rates/accelerations, history, reference goals), while the training-only critic uses privileged simulator state (exact body velocity, contact forces, ground friction) (`14.txt`, Pages 14, 27/49).
- **Action interface & multi-rate loops:** Outputting **PD position targets** ($\tau = K_p(q_{\text{target}} - q) - K_d \dot{q}$) instead of raw torques embeds a virtual spring-damper at **500 Hz** (every 2 ms) underneath a **50 Hz** (every 20 ms) RL policy (10 PD + physics steps per policy update, as in Unitree G1 / HUSKY) (`14.txt`, Pages 15–18/49). In Peng & van de Panne (SCA 2017) planar imitation benchmarks, PD position targets achieved **0.84** normalized learning AUC versus **0.70** (velocity targets) and **0.38** (raw torque) (`14.txt`, Page 17/49).

### Motion Tracking, Imitation Drift, and Sim-to-Real (`14.txt`, Pages 20–36/49)
- **Kinematic reference ≠ feasible control:** Human motion capture must be retargeted and realized through physics via pose-tracking rewards $\exp(-k \|p - p^*\|^2)$ regularized for smooth actions and joint-limit safety (`14.txt`, Pages 23–25/49). Reference-state resets determine whether the robot ever experiences and learns recovery states (`14.txt`, Page 26/49).
- **Compounding imitation error:** Naive behavior cloning drifts into unseen states; **DAgger** (student rollouts queried on expert) and **noisy expert collection** teach recovery (`14.txt`, Pages 29–31/49).
- **Sim-to-real discipline:** Domain randomization varies friction, body dynamics, sensor/action noise, delays, and external pushes (`14.txt`, Pages 33–34/49). Sim-to-sim checks (e.g., IsaacLab → MuJoCo) expose simulator-specific exploits, but two simulators can still share an inaccurate robot model (`14.txt`, Pages 9, 35/49). Debugging proceeds from the interface inward: bad at reset → assets/frames; immediately unstable → actions/gains/timing; fails after push → state coverage/terminations; fails after transfer → conventions then dynamics (`14.txt`, Page 36/49).

### Verified Case Studies (`14.txt`, Pages 38–48/49)
- **AlphaNIST (Zhang et al., 2026):** 10-part robotic assembly in Isaac Lab with no demonstrations or scripted stages; solves sparse completion reward by prioritizing varied start states near **~50% recent success rate** plus control-effort penalties (`14.txt`, Pages 38–39/49).
- **ADEPT (Lee et al., CoRL 2026):** Pretrain repositioning RL → task adaptation → distill to robot sensors; real Flexiv-Sharpa insertion achieves **8/10** with vision + touch versus **3/10** with vision alone (`14.txt`, Pages 40–41/49).
- **RoboGPC & Metatron:** Turn motion-tracking RL into reusable humanoid priors—RoboGPC quantizes tracker skills via FSQ codes and adapts with lightweight task adapters (including fall recovery), while Metatron distills dense trackers with masked goals into a single frozen controller prompted at runtime by partial skill goals on real Unitree G1 (`14.txt`, Pages 42–48/49).
