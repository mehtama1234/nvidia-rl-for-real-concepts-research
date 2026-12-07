#!/usr/bin/env python3
"""Lab 03: Policy Collapse, PPO Ratio Clipping Drift, and KL Early Stopping (L04, ex1-ppo)."""
from __future__ import annotations

import json
import math
import random


def _softmax(logits: list[float]) -> list[float]:
    m = max(logits)
    exps = [math.exp(x - m) for x in logits]
    s = sum(exps)
    return [e / s for e in exps]


def _kl(p_old: list[float], p_new: list[float]) -> float:
    return sum(
        p_old[i] * math.log(max(p_old[i], 1e-12) / max(p_new[i], 1e-12))
        for i in range(len(p_old))
    )


def _run_regime(mode: str, n_iters: int = 40) -> dict:
    # Steep policy-data coupling environment:
    # Action 2 is optimal (+1.0), action 1 is a noisy decoy (+0.2, high variance 2.5),
    # action 0 is a cliff (-2.0). Starts with logits [0.0, 0.2, -0.8].
    # With multi-epoch reuse (K=10) and aggressive LR, unconstrained PG locks onto the decoy
    # after one lucky batch (poisoning future rollouts), PPO clip-only still drifts in KL
    # because zero gradient outside the clip does not pull ratios back, and PPO + KL early stop
    # keeps updates within the trust boundary.
    rng = random.Random(2026)
    true_means = [-2.0, 0.2, 1.0]
    logits = [0.0, 0.2, -0.8]
    lr = 1.6 if mode == "unconstrained_pg" else 0.45
    clip_eps = 0.2
    kl_target = 0.02
    epochs = 10
    batch_size = 48

    max_kl_seen = 0.0
    final_return = 0.0
    early_stops = 0

    for _ in range(n_iters):
        probs_old = _softmax(logits)
        actions = []
        rewards = []
        for _ in range(batch_size):
            u = rng.random()
            cum = 0.0
            a = 2
            for idx, p in enumerate(probs_old):
                cum += p
                if u <= cum:
                    a = idx
                    break
            noise = rng.gauss(0.0, 2.5 if a == 1 else 0.3)
            actions.append(a)
            rewards.append(true_means[a] + noise)

        mean_r = sum(rewards) / batch_size
        std_r = math.sqrt(sum((r - mean_r) ** 2 for r in rewards) / batch_size) + 1e-8
        advs = [(r - mean_r) / std_r for r in rewards]

        for _ep in range(epochs):
            probs = _softmax(logits)
            kl_val = _kl(probs_old, probs)
            if kl_val > max_kl_seen:
                max_kl_seen = kl_val
            if mode == "ppo_kl_stop" and kl_val > kl_target:
                early_stops += 1
                break

            grad = [0.0, 0.0, 0.0]
            for a, adv in zip(actions, advs):
                ratio = probs[a] / max(probs_old[a], 1e-12)
                if mode == "unconstrained_pg":
                    active = True
                else:
                    if (adv > 0 and ratio > 1.0 + clip_eps) or (adv < 0 and ratio < 1.0 - clip_eps):
                        active = False
                    else:
                        active = True
                if active:
                    w = ratio * adv
                    for j in range(3):
                        grad[j] += w * ((1.0 if j == a else 0.0) - probs[j]) / batch_size

            logits = [logits[j] + lr * grad[j] for j in range(3)]

        probs_after = _softmax(logits)
        kl_end = _kl(probs_old, probs_after)
        if kl_end > max_kl_seen:
            max_kl_seen = kl_end
        final_return = sum(probs_after[i] * true_means[i] for i in range(3))

    return {
        "final_expected_return": round(final_return, 4),
        "max_kl_seen": round(max_kl_seen, 4),
        "early_stops": early_stops,
    }


def simulate() -> dict:
    unconstrained = _run_regime("unconstrained_pg")
    ppo_clip_only = _run_regime("ppo_clip_only")
    ppo_kl_stop = _run_regime("ppo_kl_stop")

    return {
        "lab_id": "lab03_trust_regions_ppo_and_policy_stability",
        "topic": "Trust Regions, PPO Clipped Surrogate Drift, and KL Early Stopping",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "unconstrained_final_return": unconstrained["final_expected_return"],
            "unconstrained_max_kl": unconstrained["max_kl_seen"],
            "ppo_clip_only_final_return": ppo_clip_only["final_expected_return"],
            "ppo_clip_only_max_kl": ppo_clip_only["max_kl_seen"],
            "ppo_kl_stop_final_return": ppo_kl_stop["final_expected_return"],
            "ppo_kl_stop_max_kl": ppo_kl_stop["max_kl_seen"],
            "ppo_kl_stop_triggers": ppo_kl_stop["early_stops"],
        },
        "takeaway": (
            f"Unconstrained multi-epoch PG spikes to KL={unconstrained['max_kl_seen']} and collapses to "
            f"return {unconstrained['final_expected_return']}; PPO clip-only recovers to "
            f"{ppo_clip_only['final_expected_return']} but still drifts to KL={ppo_clip_only['max_kl_seen']}, "
            f"while KL early stopping holds max KL={ppo_kl_stop['max_kl_seen']} at return "
            f"{ppo_kl_stop['final_expected_return']}."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
