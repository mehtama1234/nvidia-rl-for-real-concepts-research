#!/usr/bin/env python3
"""Lab 01: Interactive Recovery vs. Imitation Collapse & Proxy Reward Hacking (L01, L05)."""
from __future__ import annotations

import json
import random


def simulate() -> dict:
    # Part A: Compounding error on a 1D balance track (states -4..+4, fall at |s|>=4).
    # Expert demonstrations only cover s in {-1, 0, +1}. Under small execution noise,
    # pure imitation has no recovery policy for |s| >= 2, whereas interactive RL learns recovery.
    rng = random.Random(42)
    n_episodes = 400
    horizon = 25

    def eval_balance(mode: str) -> float:
        survived = 0
        for _ in range(n_episodes):
            s = 0
            fell = False
            for _ in range(horizon):
                if mode == "imitation_only":
                    # Trained only on expert states {-1, 0, +1}; outside that support, picks default 0.
                    action = -1 if s == 1 else (1 if s == -1 else 0)
                else:
                    # Interactive RL learned corrective recovery across all states.
                    action = -1 if s > 0 else (1 if s < 0 else 0)
                # Small disturbance (20% chance of +/-2 slip)
                r = rng.random()
                slip = 2 if r < 0.10 else (-2 if r < 0.20 else 0)
                s = s + action + slip
                if abs(s) >= 4:
                    fell = True
                    break
            if not fell:
                survived += 1
        return survived / n_episodes

    imitation_survival = eval_balance("imitation_only")
    interactive_rl_survival = eval_balance("interactive_rl")

    # Part B: Proxy Reward Hacking vs. Aligned Reward (L05 Pages 19-21).
    # A 4-step delivery task where state 0->1->2->3(goal).
    # Action 0: "tap/hover" (stays at state 1, pays +1 proxy score, 0 true goal).
    # Action 1: "advance" (moves toward goal 3, pays +5 true goal at state 3, -0.2 step cost).
    def train_q(use_proxy: bool) -> dict:
        q_rng = random.Random(7)
        q = {(s, a): 0.0 for s in range(3) for a in (0, 1)}
        alpha, gamma, eps = 0.2, 0.95, 0.2
        for _ in range(500):
            s = 0
            for _ in range(10):
                if q_rng.random() < eps:
                    a = q_rng.choice((0, 1))
                else:
                    a = 0 if q[(s, 0)] >= q[(s, 1)] else 1
                if a == 0:
                    s_next = min(1, s + 1) if s == 0 else s
                    true_r = -0.2
                    proxy_r = 1.0 if s_next == 1 else 0.0
                else:
                    s_next = s + 1
                    true_r = 5.0 if s_next == 3 else -0.2
                    proxy_r = 1.0 if s_next == 1 else (5.0 if s_next == 3 else 0.0)
                r_train = proxy_r if use_proxy else true_r
                done = s_next == 3
                best_next = 0.0 if done else max(q[(s_next, 0)], q[(s_next, 1)])
                q[(s, a)] += alpha * (r_train + gamma * best_next - q[(s, a)])
                s = s_next
                if done:
                    break
        # Greedy evaluation
        s = 0
        proxy_total = 0.0
        true_total = 0.0
        reached_goal = False
        for _ in range(10):
            a = 0 if q[(s, 0)] >= q[(s, 1)] else 1
            if a == 0:
                s_next = min(1, s + 1) if s == 0 else s
                true_total += -0.2
                proxy_total += 1.0 if s_next == 1 else 0.0
            else:
                s_next = s + 1
                true_total += 5.0 if s_next == 3 else -0.2
                proxy_total += 1.0 if s_next == 1 else (5.0 if s_next == 3 else 0.0)
            s = s_next
            if s == 3:
                reached_goal = True
                break
        return {
            "proxy_score": round(proxy_total, 3),
            "true_return": round(true_total, 3),
            "reached_goal": reached_goal,
        }

    proxy_agent = train_q(use_proxy=True)
    aligned_agent = train_q(use_proxy=False)

    return {
        "lab_id": "lab01_when_real_world_rl_and_problem_formulation",
        "topic": "Interactive Recovery vs. Imitation Collapse & Proxy Reward Hacking",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "imitation_only_survival_rate": round(imitation_survival, 4),
            "interactive_rl_survival_rate": round(interactive_rl_survival, 4),
            "proxy_agent_proxy_score": proxy_agent["proxy_score"],
            "proxy_agent_true_return": proxy_agent["true_return"],
            "proxy_agent_goal_reached": proxy_agent["reached_goal"],
            "aligned_agent_true_return": aligned_agent["true_return"],
            "aligned_agent_goal_reached": aligned_agent["reached_goal"],
        },
        "takeaway": (
            "Interactive RL raises slip-recovery survival from "
            f"{imitation_survival:.1%} to {interactive_rl_survival:.1%}, but optimizing a loose proxy "
            f"yields proxy score {proxy_agent['proxy_score']} while failing the true goal "
            f"(true return {proxy_agent['true_return']} vs. {aligned_agent['true_return']})."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
