# RL Post-Training for Diffusion and Flow Models: DDPO, DPOK, Continuous-Time Score RL, FDFO, and Few-Step RL (2023–2026)

- **Lenses Covered:** Academia, Industrial Lab, Industry Production Reality
- **Primary Verified Sources:**
  - Black et al., *Training Diffusion Models with Reinforcement Learning* (DDPO, ICLR 2024) & Fan et al., *DPOK: Reinforcement Learning for Fine-Tuning Text-to-Image Diffusion Models* (NeurIPS 2023)
  - Zhao et al., *Score as Action: Fine-Tuning Diffusion Generative Models by Continuous-Time Reinforcement Learning*, ICML 2025, arXiv:2502.01819 (`https://arxiv.org/abs/2502.01819`, updated Aug 2025)
  - Liu et al., *Flow-GRPO: Training Flow Matching Models via Online RL*, NeurIPS 2025, arXiv:2505.05470 (`https://arxiv.org/abs/2505.05470`, May 2025)
  - McAllister et al. (NVIDIA), *Finite Difference Flow Optimization for RL Post-Training of Text-to-Image Models* (FDFO), arXiv:2603.12893 (`https://arxiv.org/abs/2603.12893`, Mar 2026)
  - *Reinforcement Learning-driven Diffusion Models: Language, Vision, and Beyond* (TPAMI-accepted survey), arXiv:2610.21539 (`https://arxiv.org/abs/2610.21539`, Oct 2026)
  - *DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models*, arXiv:2612.03900 (`https://arxiv.org/abs/2612.03900`, Dec 2026)
- **Course Anchors:** `raw-material/auto-ingested/13.txt` (Aviv Rosenberg, Google Research, *Reinforcement Learning for Diffusion Models*, pp. 1–42)

---

## 1. Foundations & Discrete-Time RL for Diffusion (DDPO, DPOK, Flow-GRPO)

- **Denoising as a Finite-Horizon MDP (`raw-material/auto-ingested/13.txt`, pp. 18–28):** Treating each denoising step $p_\theta(x_{t-1} \mid x_t, c)$ as a policy action over state $s_t = (c, t, x_t)$ allows policy gradients (DDPO, DPOK) to optimize non-differentiable downstream objectives (compressibility, aesthetic score, VLM alignment, OCR text rendering) that supervised likelihood training cannot directly target.
- **Extreme Reward Sparsity & Reward Hacking:** The scalar reward $r(x_0, c)$ arrives only after ~20–50 sequential denoising steps. Without KL regularization to the pretrained reference $p_{\text{ref}}$ (as in DPOK), policies rapidly over-optimize the proxy reward into adversarial visual artifacts (`raw-material/auto-ingested/13.txt`, p. 28).
- **Flow-GRPO (arXiv:2505.05470):** Bridges online RL to deterministic flow-matching models (such as Stable Diffusion 3.5 Medium) via an **ODE-to-SDE conversion** that injects exploration noise while preserving marginal distributions at all timesteps, paired with Denoising Reduction during training. Empirically lifted SD3.5-M GenEval compositional accuracy from 63% to 95% and visual text rendering accuracy from 59% to 92%.

## 2. Academia Signal: Continuous-Time Score-Matching RL & Pretraining Alignment

- **Score as Action (ICML 2025, arXiv:2502.01819):** Discrete-time formulations like DDPO and DPOK accumulate discretization error and break when paired with higher-order or black-box ODE/SDE solvers. Treating the continuous-time **score function** directly as the control/action connects diffusion fine-tuning to continuous-time stochastic optimal control and KL-regularized policy optimization, enabling solver-agnostic updates and principled value-network parameterizations.
- **Aligning RL with Pretraining (arXiv:2509.25050):** Proves that DDPO implicitly performs score/flow matching with noisy targets, inflating gradient variance; reweighting the native score/flow-matching loss by sample advantage (Advantage Weighted Matching, AWM) restores objective alignment with pretraining and accelerates convergence substantially over Flow-GRPO on SD3.5-M and FLUX.
- **Comprehensive 2026 Panorama (arXiv:2610.21539):** Surveys RL-driven diffusion across language (discrete diffusion LLMs / masking-unmasking), multimodal vision, robotics (diffusion policies and VLA generative experts), and scientific generation (molecules, 3D structures, physics-constrained fields), isolating three persistent bottlenecks: **reward design fragility**, **high-dimensional exploration-exploitation**, and **sparse-reward training instability**.

## 3. Industrial Lab & Production Signal: Single-Action Flows (FDFO) & Few-Step Generators (DiffusionPOND)

- **Finite Difference Flow Optimization (NVIDIA, arXiv:2603.12893):** Instead of treating each of the 40–50 denoising steps as a separate policy action with noisy per-step credit assignment, FDFO treats the **entire sampling trajectory as a single action**, samples paired trajectories, and pulls the flow velocity toward the higher-reward sample using finite-difference updates—reducing variance and improving prompt alignment on SD3.5-M with VLM and PickScore rewards.
- **Online RL Directly on Few-Step Distilled Generators (DiffusionPOND, arXiv:2612.03900):** In production image and video serving, models are distilled to 1–4 steps for latency; running multi-step RL *before* distillation suffers severe reward degradation during distillation, while running multi-step RL at few steps amplifies drift. DiffusionPOND reframes online RL as **distribution transport**—ranking black-box-rewarded rollouts from an EMA policy into positive/negative sets and matching an online-negative mixture to the positive target without needing tractable per-step policy likelihoods or reward gradients. It scales from 4-step SD3.5-M-Turbo image generation (improving all 7 metrics over 4-step initialization) up to 33B joint audio-video and autoregressive video models.

## 4. Gap Diagnosis & Fundamental Limit

- **Fundamental Limit:** `boundary_constraint` (preserving proximity to the pretrained generative manifold via KL/distribution transport while avoiding mode collapse and reward hacking) coupled with `feedback_or_delay` (terminal-only sparse reward across multi-step trajectories).
- **Gap Diagnosis:** Academic discrete-time RL (DDPO) assumes slow 50-step stochastic samplers with tractable Gaussian step likelihoods. Production image/video/audio pipelines deploy 1–4 step distilled flow or deterministic ODE solvers—forcing the field toward continuous-time score controls, paired finite-difference flow updates (FDFO), and likelihood-free distribution-transport RL (DiffusionPOND).
