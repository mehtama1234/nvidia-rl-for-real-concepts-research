#!/usr/bin/env python3
"""Lab 06: Datacenter Networking RL — Sub-RTT Tree Control (RLCC/GBRL) & LinkRL Symmetry."""
from __future__ import annotations

import json
import random
from typing import Dict, List, Tuple


def _sim_congestion_control(inference_delay_rtts: int, n_flows: int = 16, steps: int = 80) -> Dict[str, float]:
    """Simulate shared bottleneck link with 1-RTT feedback + controller inference lag."""
    link_capacity = 100.0  # Gbps
    queue_limit = 40.0
    target_rtt = 10.0  # us

    # Asymmetric starting rates to test fairness convergence
    rates = [1.5 + 1.2 * (i % 5) for i in range(n_flows)]
    queue = 0.0
    rtt_history: List[float] = [target_rtt] * (inference_delay_rtts + 2)
    drops = 0.0
    delivered = 0.0

    for _ in range(steps):
        total_send = sum(rates)
        queue = max(0.0, queue + (total_send - link_capacity))
        if queue > queue_limit:
            drops += queue - queue_limit
            queue = queue_limit
        delivered += min(link_capacity, total_send)
        cur_rtt = target_rtt + 0.6 * queue
        rtt_history.append(cur_rtt)

        # Controller observes RTT delayed by 1 RTT + inference lag
        obs_rtt = rtt_history[-(1 + inference_delay_rtts)]
        rtt_inflation = (obs_rtt - target_rtt) / target_rtt

        # Fair-fixed-point multiplicative update (local rate + shared RTT inflation)
        new_rates = []
        for r in rates:
            if rtt_inflation > 0.15:
                # Cut gently proportional to local rate so high-rate flows yield more -> fair fixed point
                mult = max(0.55, 1.0 - 0.18 * rtt_inflation * (r / (link_capacity / n_flows)))
            else:
                mult = 1.0 + 0.12 * (1.0 / (1.0 + r / (link_capacity / n_flows)))
            new_rates.append(max(0.5, min(25.0, r * mult)))
        rates = new_rates

    # Jain's fairness index
    sum_r = sum(rates)
    sum_r2 = sum(r * r for r in rates)
    jain = (sum_r * sum_r) / (n_flows * sum_r2) if sum_r2 > 0 else 0.0
    utilization = delivered / (steps * link_capacity)
    return {
        "utilization": round(utilization, 4),
        "packet_drops": round(drops, 2),
        "jain_fairness": round(jain, 4),
    }


def _sim_linkrl(symmetric_inputs: bool, seed: int = 42) -> Dict[str, float]:
    """Simulate two-ended datacenter link power control over LLM compute/comm bursts."""
    rng = random.Random(seed)
    # Generate 200 gaps in microseconds: alternating long compute gaps (1500-3500 us) & short bursts (200-500 us)
    gaps: List[float] = []
    for i in range(200):
        if i % 3 != 0:
            gaps.append(rng.uniform(1600.0, 3200.0))
        else:
            gaps.append(rng.uniform(220.0, 480.0))

    wake_penalty_us = 120.0  # >100 us hardware sleep/wake transition
    total_time = sum(gaps)
    sleep_time = 0.0
    stall_time = 0.0
    agreements = 0

    for idx, gap in enumerate(gaps):
        # Predict whether this gap is long enough to sleep (> 900 us) using shared history
        prev_gap = gaps[idx - 1] if idx > 0 else 2000.0
        shared_signal = 1.0 if (idx % 3 != 0 or prev_gap < 600.0) else 0.0

        # End A and End B run the same deterministic threshold rule
        obs_a = shared_signal + (0.0 if symmetric_inputs else rng.gauss(0.0, 0.65))
        obs_b = shared_signal + (0.0 if symmetric_inputs else rng.gauss(0.0, 0.65))
        act_a = 1 if obs_a > 0.5 else 0
        act_b = 1 if obs_b > 0.5 else 0

        if act_a == act_b:
            agreements += 1
            if act_a == 1:
                if gap > wake_penalty_us:
                    sleep_time += gap - wake_penalty_us
                    # Small wake jitter overhead
                    stall_time += 12.0
                else:
                    stall_time += wake_penalty_us
        else:
            # Desynchronized link ends: no power saved and forced resync stall
            stall_time += wake_penalty_us * 1.5

    power_saved_pct = 100.0 * (sleep_time / total_time) * 0.20  # networking = 20% of DC power
    jto_pct = 100.0 * (stall_time / total_time)
    # Net GPU throughput gain from reallocating saved power minus job-time overhead
    net_gpu_gain_pct = power_saved_pct * 0.95 - jto_pct
    return {
        "agreement_rate": round(agreements / len(gaps), 4),
        "dc_power_saved_pct": round(power_saved_pct, 2),
        "job_time_overhead_pct": round(jto_pct, 2),
        "net_gpu_gain_pct": round(net_gpu_gain_pct, 2),
    }


def simulate() -> Dict:
    fast_tree = _sim_congestion_control(inference_delay_rtts=0)
    slow_mlp = _sim_congestion_control(inference_delay_rtts=3)

    link_sym = _sim_linkrl(symmetric_inputs=True, seed=42)
    link_asym = _sim_linkrl(symmetric_inputs=False, seed=42)

    metrics = {
        "tree_cc_packet_drops": fast_tree["packet_drops"],
        "slow_mlp_cc_packet_drops": slow_mlp["packet_drops"],
        "tree_cc_jain_fairness": fast_tree["jain_fairness"],
        "tree_cc_utilization": fast_tree["utilization"],
        "linkrl_symmetric_agreement": link_sym["agreement_rate"],
        "linkrl_asymmetric_agreement": link_asym["agreement_rate"],
        "linkrl_symmetric_net_gpu_gain_pct": link_sym["net_gpu_gain_pct"],
        "linkrl_asymmetric_net_gpu_gain_pct": link_asym["net_gpu_gain_pct"],
    }

    return {
        "lab_id": "lab06_rl_beyond_the_lab_datacenter_networking",
        "topic": "Real-Time Datacenter Networking RL (Sub-RTT Trees & LinkRL Symmetry)",
        "fundamental_limit": "feedback_or_delay",
        "metrics": metrics,
        "takeaway": (
            f"Sub-RTT tree control cuts queue drops from {metrics['slow_mlp_cc_packet_drops']} to "
            f"{metrics['tree_cc_packet_drops']} while reaching {metrics['tree_cc_jain_fairness']} fairness; "
            f"symmetric LinkRL preserves {metrics['linkrl_symmetric_agreement']*100:.0f}% zero-message agreement "
            f"and {metrics['linkrl_symmetric_net_gpu_gain_pct']}% net gain vs {metrics['linkrl_asymmetric_net_gpu_gain_pct']}% when symmetry breaks."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
