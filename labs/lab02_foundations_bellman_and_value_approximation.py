#!/usr/bin/env python3
"""Lab 02: Bellman Contraction (L02 4-State Cycle) & Policy Gradient Variance vs. GAE (L03)."""
from __future__ import annotations

import json
import math
import random


def simulate() -> dict:
    # Part A: Exact 4-state cycle from Lecture 02 (Pages 32-35):
    # States s0..s3, actions {-1, +1} mod 4, gamma = 0.5, R(s_i, a) = i, random policy (0.5/0.5).
    gamma = 0.5
    exact_v = [5.0 / 3.0, 7.0 / 3.0, 11.0 / 3.0, 13.0 / 3.0]
    v = [0.0, 0.0, 0.0, 0.0]
    max_contraction_ratio = 0.0
    prev_err = max(abs(v[i] - exact_v[i]) for i in range(4))

    for _ in range(30):
        v_new = [0.0] * 4
        for i in range(4):
            v_new[i] = float(i) + gamma * 0.5 * (v[(i + 1) % 4] + v[(i - 1) % 4])
        err = max(abs(v_new[i] - exact_v[i]) for i in range(4))
        if prev_err > 1e-12:
            max_contraction_ratio = max(max_contraction_ratio, err / prev_err)
        v = v_new
        prev_err = err

    q_s0_plus = 0.0 + gamma * v[1]
    q_s0_minus = 0.0 + gamma * v[3]

    # Part B: Policy Gradient Variance Reduction (L03 Pages 25-39).
    # 5-step trajectory where action at t=2 has true effect +1.0 on r_2, while past rewards
    # r_0, r_1 ~ N(4.0, 2.0^2) and future rewards r_3, r_4 ~ N(4.0, 2.0^2) add delayed noise.
    # Compare estimator variance of: full return R, reward-to-go G_2, baseline (G_2 - V(s_2)),
    # and GAE(lambda=0.5) with an imperfect critic having bias +0.35.
    rng = random.Random(123)
    n_samples = 4000
    disc = 0.9
    critic_bias = 0.35

    est_full, est_rtg, est_base, est_gae = [], [], [], []
    # True V(s_t) for remaining steps at t=2,3,4
    true_v = {2: 4.5 + disc * 4.0 + (disc**2) * 4.0, 3: 4.0 + disc * 4.0, 4: 4.0, 5: 0.0}
    hat_v = {k: (v_val + critic_bias if k < 5 else 0.0) for k, v_val in true_v.items()}

    for _ in range(n_samples):
        a2 = 1 if rng.random() < 0.5 else 0
        # Score function d/dtheta log pi(a2) for pi=0.5 is (+0.5 for a2=1, -0.5 for a2=0)
        score = 0.5 if a2 == 1 else -0.5
        r0 = rng.gauss(4.0, 2.0)
        r1 = rng.gauss(4.0, 2.0)
        r2 = (5.0 if a2 == 1 else 4.0) + rng.gauss(0.0, 0.5)
        r3 = rng.gauss(4.0, 2.0)
        r4 = rng.gauss(4.0, 2.0)

        full_ret = r0 + disc * r1 + (disc**2) * r2 + (disc**3) * r3 + (disc**4) * r4
        rtg_2 = r2 + disc * r3 + (disc**2) * r4
        base_2 = rtg_2 - true_v[2]

        # GAE at t=2 with lam=0.5
        lam = 0.5
        d2 = r2 + disc * hat_v[3] - hat_v[2]
        d3 = r3 + disc * hat_v[4] - hat_v[3]
        d4 = r4 + disc * hat_v[5] - hat_v[4]
        gae_2 = d2 + (disc * lam) * d3 + ((disc * lam) ** 2) * d4

        est_full.append(score * full_ret)
        est_rtg.append(score * rtg_2)
        est_base.append(score * base_2)
        est_gae.append(score * gae_2)

    def stats(xs: list[float]) -> tuple[float, float]:
        mean = sum(xs) / len(xs)
        var = sum((x - mean) ** 2 for x in xs) / len(xs)
        return mean, var

    m_full, v_full = stats(est_full)
    m_rtg, v_rtg = stats(est_rtg)
    m_base, v_base = stats(est_base)
    m_gae, v_gae = stats(est_gae)

    return {
        "lab_id": "lab02_foundations_bellman_and_value_approximation",
        "topic": "Bellman Contraction & Delayed-Feedback Policy Gradient Variance",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "bellman_l_inf_error_after_30_iters": round(prev_err, 10),
            "max_observed_contraction_ratio": round(max_contraction_ratio, 4),
            "q_s0_plus1_exact_7_over_6": round(q_s0_plus, 6),
            "q_s0_minus1_exact_13_over_6": round(q_s0_minus, 6),
            "pg_variance_full_return": round(v_full, 4),
            "pg_variance_reward_to_go": round(v_rtg, 4),
            "pg_variance_baseline_ac": round(v_base, 4),
            "pg_variance_gae_lam05": round(v_gae, 4),
            "variance_reduction_ratio_full_to_gae": round(v_full / v_gae, 2),
        },
        "takeaway": (
            f"Bellman backups contract at <= {max_contraction_ratio:.2f} (gamma=0.5) to exact V* within "
            f"{prev_err:.2e}; stripping past rewards, subtracting a baseline, and applying GAE(0.5) "
            f"cuts gradient variance by {v_full / v_gae:.1f}x on delayed noisy rewards."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
