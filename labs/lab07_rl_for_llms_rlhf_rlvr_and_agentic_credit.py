#!/usr/bin/env python3
"""Lab 07: RL for LLMs — Reward Hacking vs KL, Cyclic Nash-MD, and Multi-Turn Credit Assignment."""
from __future__ import annotations

import json
import math
from typing import Dict, List


def _softmax(logits: List[float]) -> List[float]:
    m = max(logits)
    exps = [math.exp(x - m) for x in logits]
    s = sum(exps)
    return [e / s for e in exps]


def _sim_reward_hacking(beta: float, steps: int = 120, lr: float = 0.25) -> Dict[str, float]:
    """3 response modes: [0: fluent_neutral, 1: fluent_positive, 2: gibberish_praise]."""
    p_ref = [0.68, 0.30, 0.02]
    proxy_r = [0.20, 0.80, 0.99]  # Proxy reward hacked by repetitive praise words
    true_q = [0.45, 0.92, 0.05]   # True human quality

    logits = [math.log(p) for p in p_ref]
    for _ in range(steps):
        probs = _softmax(logits)
        # KL-regularized reward: r_proxy(a) - beta * log(pi(a)/p_ref(a))
        eff_r = [proxy_r[i] - beta * math.log(max(probs[i], 1e-12) / p_ref[i]) for i in range(3)]
        baseline = sum(probs[i] * eff_r[i] for i in range(3))
        for i in range(3):
            logits[i] += lr * (eff_r[i] - baseline)

    final_p = _softmax(logits)
    return {
        "gibberish_prob": round(final_p[2], 4),
        "fluent_positive_prob": round(final_p[1], 4),
        "expected_proxy_reward": round(sum(final_p[i] * proxy_r[i] for i in range(3)), 4),
        "expected_true_quality": round(sum(final_p[i] * true_q[i] for i in range(3)), 4),
    }


def _sim_cyclic_preferences(eps: float = 0.06) -> Dict[str, float]:
    """Verify Lecture 11-12 Page 26 cyclic population preferences (RLHF collapse vs Nash equilibrium)."""
    # Groups A, B, C with weights (1/3 - eps, 1/3 + eps/2, 1/3 + eps/2)
    w_a = 1.0 / 3.0 - eps
    w_b = 1.0 / 3.0 + eps / 2.0
    w_c = 1.0 / 3.0 + eps / 2.0

    # Pairwise preference matrix P[i][j] = P(action i > action j)
    # Group A: 2 > 1; Group B: 1 > 3; Group C: 3 > 2 (0-indexed: A: 1>0, B: 0>2, C: 2>1)
    P = [[0.5 for _ in range(3)] for _ in range(3)]
    # (0 vs 1): A prefers 1>0 (0.0 for 0), B and C indifferent (0.5)
    P[0][1] = w_a * 0.0 + (w_b + w_c) * 0.5
    P[1][0] = 1.0 - P[0][1]
    # (0 vs 2): B prefers 0>2 (1.0 for 0), A and C indifferent (0.5)
    P[0][2] = w_b * 1.0 + (w_a + w_c) * 0.5
    P[2][0] = 1.0 - P[0][2]
    # (1 vs 2): C prefers 2>1 (0.0 for 1), A and B indifferent (0.5)
    P[1][2] = w_c * 0.0 + (w_a + w_b) * 0.5
    P[2][1] = 1.0 - P[1][2]

    # Standard scalar RLHF maximizes average win-rate against uniform -> collapses to Action 0 (1-indexed Action 1)
    borda = [sum(P[i][j] for j in range(3)) / 3.0 for i in range(3)]
    rlhf_pi = [1.0 if i == borda.index(max(borda)) else 0.0 for i in range(3)]

    # Self-play Mirror Descent (Nash-MD) with tiny anchor alpha
    pi = [1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0]
    for step in range(1, 400):
        eta = 0.5 / math.sqrt(step)
        win_vs_pi = [sum(P[i][j] * pi[j] for j in range(3)) for i in range(3)]
        logits = [math.log(max(pi[i], 1e-12)) + eta * win_vs_pi[i] for i in range(3)]
        pi = _softmax(logits)

    # Worst-case exploitability: min_{j} P(policy > j)
    rlhf_min_win = min(sum(rlhf_pi[i] * P[i][j] for i in range(3)) for j in range(3))
    nash_min_win = min(sum(pi[i] * P[i][j] for i in range(3)) for j in range(3))
    nash_entropy = -sum(p * math.log(max(p, 1e-12)) for p in pi)
    return {
        "rlhf_min_win_rate": round(rlhf_min_win, 4),
        "nash_md_min_win_rate": round(nash_min_win, 4),
        "nash_md_entropy": round(nash_entropy, 4),
    }


def _sim_multiturn_credit() -> Dict[str, float]:
    """Compare episode-level GRPO vs intermediate-reset GRPO on 2-turn coding episodes."""
    # 4 rollouts for the same prompt:
    # Ep 0: Turn1=clean -> Done (reward=1.0)
    # Ep 1: Turn1=buggy -> User complains -> Turn2=fixed (reward=1.0)
    # Ep 2: Turn1=buggy -> User complains -> Turn2=still_buggy (reward=0.0)
    # Ep 3: Turn1=buggy -> User complains -> Turn2=still_buggy (reward=0.0)
    ep_rewards = [1.0, 1.0, 0.0, 0.0]
    mean_r = sum(ep_rewards) / len(ep_rewards)
    std_r = math.sqrt(sum((r - mean_r) ** 2 for r in ep_rewards) / len(ep_rewards))
    ep_adv = [(r - mean_r) / std_r for r in ep_rewards]

    # Episode-level GRPO assigns Ep 1's positive advantage (+1.0) to its buggy Turn 1!
    buggy_turn1_adv_episode_grpo = ep_adv[1]

    # Reset-based Turn-1 evaluation: judge Turn 1 directly (clean=1.0, buggy=0.0)
    turn1_values = [1.0, 0.0, 0.0, 0.0]
    m1 = sum(turn1_values) / len(turn1_values)
    s1 = math.sqrt(sum((v - m1) ** 2 for v in turn1_values) / len(turn1_values))
    reset_adv = [(v - m1) / s1 for v in turn1_values]
    buggy_turn1_adv_reset_grpo = reset_adv[1]

    return {
        "buggy_turn1_adv_episode_grpo": round(buggy_turn1_adv_episode_grpo, 4),
        "buggy_turn1_adv_reset_grpo": round(buggy_turn1_adv_reset_grpo, 4),
    }


def simulate() -> Dict:
    unreg = _sim_reward_hacking(beta=0.0)
    kl_reg = _sim_reward_hacking(beta=0.35)
    cyclic = _sim_cyclic_preferences(eps=0.06)
    credit = _sim_multiturn_credit()

    metrics = {
        "unreg_gibberish_prob": unreg["gibberish_prob"],
        "unreg_true_quality": unreg["expected_true_quality"],
        "kl_reg_gibberish_prob": kl_reg["gibberish_prob"],
        "kl_reg_true_quality": kl_reg["expected_true_quality"],
        "rlhf_cyclic_min_win_rate": cyclic["rlhf_min_win_rate"],
        "nash_md_cyclic_min_win_rate": cyclic["nash_md_min_win_rate"],
        "nash_md_entropy": cyclic["nash_md_entropy"],
        "buggy_turn1_adv_episode_grpo": credit["buggy_turn1_adv_episode_grpo"],
        "buggy_turn1_adv_reset_grpo": credit["buggy_turn1_adv_reset_grpo"],
    }

    return {
        "lab_id": "lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit",
        "topic": "RL for LLMs: Reward Hacking vs KL, Cyclic Nash-MD, and Multi-Turn Credit",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": metrics,
        "takeaway": (
            f"Without KL anchoring, gibberish probability hits {metrics['unreg_gibberish_prob']} "
            f"(true quality {metrics['unreg_true_quality']}), whereas KL=0.35 keeps gibberish at "
            f"{metrics['kl_reg_gibberish_prob']} (true quality {metrics['kl_reg_true_quality']}); "
            f"Nash-MD raises cyclic min win-rate from {metrics['rlhf_cyclic_min_win_rate']} to "
            f"{metrics['nash_md_cyclic_min_win_rate']}, and reset-GRPO flips buggy Turn-1 advantage "
            f"from {metrics['buggy_turn1_adv_episode_grpo']} to {metrics['buggy_turn1_adv_reset_grpo']}."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
