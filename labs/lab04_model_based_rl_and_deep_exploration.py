#!/usr/bin/env python3
"""Lab 04: UCB1 Regret, Combination-Lock Deep Exploration, Noisy TV, & Model-Based Tradeoff (L06, L07-08)."""
from __future__ import annotations

import json
import math
import random


def _run_bandit(algo: str, horizon: int = 4000) -> float:
    rng = random.Random(99)
    means = [0.30, 0.45, 0.55, 0.78, 0.60]
    best = max(means)
    k = len(means)
    counts = [0] * k
    sums = [0.0] * k
    regret = 0.0

    for t in range(1, horizon + 1):
        if algo == "ucb1":
            if t <= k:
                a = t - 1
            else:
                # Hoeffding confidence radius for [0, 1] rewards: sqrt(ln(t) / (2 * n_i))
                scores = [
                    (sums[i] / counts[i]) + math.sqrt(math.log(t) / (2.0 * counts[i]))
                    for i in range(k)
                ]
                a = max(range(k), key=lambda i: scores[i])
        elif algo == "eps_greedy":
            if t <= k:
                a = t - 1
            elif rng.random() < 0.15:
                a = rng.randrange(k)
            else:
                a = max(range(k), key=lambda i: sums[i] / counts[i])
        else:
            a = rng.randrange(k)

        r = 1.0 if rng.random() < means[a] else 0.0
        counts[a] += 1
        sums[a] += r
        regret += best - means[a]
    return regret


def _run_combo_lock(mode: str, horizon_h: int = 8, n_actions: int = 3, episodes: int = 400) -> dict:
    # Combination Lock (L07-08 Pages 34-35 & 44):
    # Good chain states (h, 1) for h=0..H-1; one right action a_star=1 advances to (h+1, 1).
    # Wrong action drops into bad chain (h+1, 0) forever with r=0.
    # Reaching (H, 1) pays r=5.0.
    # Optimistic Q-learning initializes Q to optimistic upper bound (H + 5.0) and adds 1/sqrt(n) bonus.
    # In noisy_tv mode, action 2 at h=0 leads to a static-TV state (s=2) with permanent bonus +2.5/step.
    rng = random.Random(17)
    init_val = float(horizon_h + 5.0) if mode != "eps_greedy" else 0.0
    q = {}
    counts = {}

    def get_q(h: int, s: int, a: int) -> float:
        return q.get((h, s, a), init_val)

    solved_episodes = 0
    tv_visits = 0

    for _ in range(episodes):
        s = 1  # good chain start
        for h in range(horizon_h):
            if mode == "eps_greedy":
                if rng.random() < 0.2:
                    a = rng.randrange(n_actions)
                else:
                    a = max(range(n_actions), key=lambda act: get_q(h, s, act))
            else:
                a = max(range(n_actions), key=lambda act: get_q(h, s, act))

            if mode == "noisy_tv" and s == 2:
                s_next = 2
                tv_visits += 1
                ext_r = 0.0
            elif mode == "noisy_tv" and h == 0 and s == 1 and a == 2:
                s_next = 2
                tv_visits += 1
                ext_r = 0.0
            elif s == 1 and a == 1:
                s_next = 1
                ext_r = 5.0 if (h == horizon_h - 1) else 0.0
            else:
                s_next = 0
                ext_r = 0.0

            if ext_r > 0.0:
                solved_episodes += 1

            c = counts.get((h, s, a), 0) + 1
            counts[(h, s, a)] = c
            lr = 1.0 / math.sqrt(c) if mode != "eps_greedy" else 0.3

            if mode == "optimistic_q":
                bonus = 1.0 / math.sqrt(c)
            elif mode == "noisy_tv":
                bonus = 2.5 if s_next == 2 else (1.0 / math.sqrt(c))
            else:
                bonus = 0.0

            next_val = 0.0 if h == horizon_h - 1 else max(get_q(h + 1, s_next, act) for act in range(n_actions))
            target = ext_r + bonus + next_val
            q[(h, s, a)] = (1.0 - lr) * get_q(h, s, a) + lr * target
            s = s_next

    return {"solved_episodes": solved_episodes, "tv_visits": tv_visits}


def simulate() -> dict:
    ucb_regret = _run_bandit("ucb1")
    eps_regret = _run_bandit("eps_greedy")
    rand_regret = _run_bandit("random")

    eps_lock = _run_combo_lock("eps_greedy")
    opt_lock = _run_combo_lock("optimistic_q")
    tv_lock = _run_combo_lock("noisy_tv")

    # Part C: Model-Based Imagination vs. Model Bias (L06 Page 15).
    def eval_mbrl(model_bias: float) -> float:
        est_r = [0.4, 1.0 + model_bias]
        chosen = 1 if est_r[1] >= est_r[0] else 0
        true_r = [0.4, 1.0]
        return true_r[chosen]

    accurate_model_return = eval_mbrl(0.0)
    biased_model_return = eval_mbrl(-0.8)

    return {
        "lab_id": "lab04_model_based_rl_and_deep_exploration",
        "topic": "UCB1 Regret, Deep Exploration on Combination Lock, Noisy TV Trap, & Model Bias",
        "fundamental_limit": "sample_support",
        "metrics": {
            "bandit_ucb1_regret": round(ucb_regret, 2),
            "bandit_eps_greedy_regret": round(eps_regret, 2),
            "bandit_random_regret": round(rand_regret, 2),
            "combolock_h8_eps_greedy_solves": eps_lock["solved_episodes"],
            "combolock_h8_optimistic_q_solves": opt_lock["solved_episodes"],
            "combolock_h8_noisy_tv_solves": tv_lock["solved_episodes"],
            "combolock_h8_noisy_tv_stare_steps": tv_lock["tv_visits"],
            "mbrl_accurate_model_return": accurate_model_return,
            "mbrl_biased_model_return": biased_model_return,
        },
        "takeaway": (
            f"UCB1 cuts bandit regret to {ucb_regret:.1f} vs. {eps_regret:.1f} (eps-greedy); on an H=8 "
            f"Combination Lock, optimistic Q solves {opt_lock['solved_episodes']}/400 episodes vs. "
            f"{eps_lock['solved_episodes']}/400 for eps-greedy, but a Noisy TV hijacks curiosity for "
            f"{tv_lock['tv_visits']} steps (solves={tv_lock['solved_episodes']})."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
