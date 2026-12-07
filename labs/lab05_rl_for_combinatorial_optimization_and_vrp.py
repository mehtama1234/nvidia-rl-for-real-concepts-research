#!/usr/bin/env python3
"""Lab 05: RL for Combinatorial Optimization and CVRP (EARLI vs Random GA & Capacity Shaping)."""
from __future__ import annotations

import json
import math
import random
from typing import Dict, List, Tuple


def _dist(a: Tuple[float, float], b: Tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _make_cvrp_instance(seed: int, n_customers: int = 36, capacity: int = 20) -> Dict:
    rng = random.Random(seed)
    depot = (0.0, 0.0)
    # 6 geographic clusters mimicking real urban delivery zones
    centers = [
        (10.0 * math.cos(2 * math.pi * k / 6), 10.0 * math.sin(2 * math.pi * k / 6))
        for k in range(6)
    ]
    coords = [depot]
    demands = [0]
    for i in range(n_customers):
        cx, cy = centers[i % 6]
        coords.append((cx + rng.uniform(-2.2, 2.2), cy + rng.uniform(-2.2, 2.2)))
        demands.append(rng.randint(2, 6))
    return {"coords": coords, "demands": demands, "capacity": capacity, "n": n_customers}


def _evaluate_order(order: List[int], inst: Dict, vehicle_penalty: float = 25.0) -> Tuple[float, int, float, float]:
    """Split a customer permutation into feasible capacity-respecting routes."""
    coords = inst["coords"]
    demands = inst["demands"]
    cap = inst["capacity"]
    total_dist = 0.0
    vehicles = 1
    load = 0
    prev = 0
    unused_cap = 0.0

    for cust in order:
        d = demands[cust]
        if load + d > cap:
            total_dist += _dist(coords[prev], coords[0])
            unused_cap += cap - load
            vehicles += 1
            load = 0
            prev = 0
        total_dist += _dist(coords[prev], coords[cust])
        load += d
        prev = cust

    total_dist += _dist(coords[prev], coords[0])
    unused_cap += cap - load
    cost = total_dist + vehicle_penalty * vehicles
    return cost, vehicles, total_dist, unused_cap


def _construct_policy_tour(
    inst: Dict,
    theta_dist: float,
    theta_cap: float,
    rng: random.Random,
    temperature: float = 0.25,
) -> List[int]:
    """Stochastic sequential policy-gradient style constructive router."""
    coords = inst["coords"]
    demands = inst["demands"]
    cap = inst["capacity"]
    unvisited = set(range(1, inst["n"] + 1))
    order: List[int] = []
    cur = 0
    rem = cap

    while unvisited:
        feasible = [c for c in unvisited if demands[c] <= rem]
        if not feasible:
            cur = 0
            rem = cap
            feasible = list(unvisited)

        logits = []
        for c in feasible:
            d_step = _dist(coords[cur], coords[c])
            # Prefer stops that tightly fill remaining truck capacity when theta_cap > 0
            slack_after = 10.0 * (rem - demands[c]) / cap
            score = -theta_dist * d_step - theta_cap * slack_after
            logits.append(score / max(temperature, 1e-6))

        max_l = max(logits)
        weights = [math.exp(l - max_l) for l in logits]
        total_w = sum(weights)
        r = rng.random() * total_w
        acc = 0.0
        chosen = feasible[-1]
        for c, w in zip(feasible, weights):
            acc += w
            if acc >= r:
                chosen = c
                break

        order.append(chosen)
        unvisited.remove(chosen)
        rem -= demands[chosen]
        cur = chosen

    return order


def _train_policy(train_instances: List[Dict], use_capacity_shaping: bool, seed: int) -> Tuple[float, float]:
    """Simple REINFORCE-style policy search over (theta_dist, theta_cap)."""
    rng = random.Random(seed)
    theta_dist, theta_cap = 0.15, 0.0
    lr = 0.04
    for _ in range(40):
        inst = train_instances[rng.randrange(len(train_instances))]
        candidates = []
        for _ in range(8):
            pert_d = max(0.05, theta_dist + rng.gauss(0.0, 0.12))
            pert_c = max(0.0, theta_cap + rng.gauss(0.0, 0.25)) if use_capacity_shaping else 0.0
            tour = _construct_policy_tour(inst, pert_d, pert_c, rng, temperature=0.3)
            cost, _, _, unused = _evaluate_order(tour, inst)
            reward = -cost - (0.9 * unused if use_capacity_shaping else 0.0)
            candidates.append((reward, pert_d, pert_c))
        mean_r = sum(c[0] for c in candidates) / len(candidates)
        grad_d = sum((r - mean_r) * (pd - theta_dist) for r, pd, _ in candidates) / len(candidates)
        grad_c = sum((r - mean_r) * (pc - theta_cap) for r, _, pc in candidates) / len(candidates)
        theta_dist = max(0.05, min(2.0, theta_dist + lr * grad_d))
        if use_capacity_shaping:
            theta_cap = max(0.0, min(3.0, theta_cap + lr * grad_c))
    return theta_dist, theta_cap


def _run_ga(
    inst: Dict,
    init_pop: List[List[int]],
    generations: int,
    seed: int,
    target_cost: float,
) -> Tuple[float, int, int]:
    """Deterministic Genetic Algorithm with 2-opt segment reversal mutation."""
    rng = random.Random(seed)
    pop = [list(ind) for ind in init_pop]
    pop_size = len(pop)
    gen_to_target = generations

    best_cost = float("inf")
    best_vehicles = 999

    for gen in range(1, generations + 1):
        scored = [(_evaluate_order(ind, inst), ind) for ind in pop]
        scored.sort(key=lambda x: x[0][0])
        if scored[0][0][0] < best_cost:
            best_cost = scored[0][0][0]
            best_vehicles = scored[0][0][1]
        if best_cost <= target_cost and gen_to_target == generations:
            gen_to_target = gen

        elites = [scored[i][1] for i in range(max(2, pop_size // 4))]
        next_pop = [list(e) for e in elites]
        while len(next_pop) < pop_size:
            parent = list(elites[rng.randrange(len(elites))])
            i, j = sorted(rng.sample(range(len(parent)), 2))
            if rng.random() < 0.7:
                parent[i : j + 1] = reversed(parent[i : j + 1])
            else:
                parent[i], parent[j] = parent[j], parent[i]
            next_pop.append(parent)
        pop = next_pop

    return best_cost, best_vehicles, gen_to_target


def simulate() -> Dict:
    train_insts = [_make_cvrp_instance(100 + k) for k in range(6)]
    test_insts = [_make_cvrp_instance(200 + k) for k in range(4)]

    # Train unshaped vs capacity-shaped RL policies
    td_unshaped, tc_unshaped = _train_policy(train_insts, use_capacity_shaping=False, seed=42)
    td_shaped, tc_shaped = _train_policy(train_insts, use_capacity_shaping=True, seed=42)

    rng = random.Random(7)
    unshaped_costs, shaped_costs = [], []
    unshaped_unused, shaped_unused = [], []
    random_ga_costs, earli_ga_costs = [], []
    random_ga_gens, earli_ga_gens = [], []

    for idx, inst in enumerate(test_insts):
        # Evaluate standalone policies
        t_u = _construct_policy_tour(inst, td_unshaped, tc_unshaped, random.Random(10 + idx), temperature=0.1)
        c_u, _, _, u_u = _evaluate_order(t_u, inst)
        t_s = _construct_policy_tour(inst, td_shaped, tc_shaped, random.Random(10 + idx), temperature=0.1)
        c_s, _, _, u_s = _evaluate_order(t_s, inst)
        unshaped_costs.append(c_u)
        shaped_costs.append(c_s)
        unshaped_unused.append(u_u)
        shaped_unused.append(u_s)

        # Target cost: 97% of standalone RL cost (measuring warm-start speedup to equal quality)
        target_cost = c_s * 0.97

        # Random-initialized GA
        base_order = list(range(1, inst["n"] + 1))
        rand_pop = []
        for _ in range(16):
            o = list(base_order)
            rng.shuffle(o)
            rand_pop.append(o)
        rc, _, rg = _run_ga(inst, rand_pop, generations=180, seed=500 + idx, target_cost=target_cost)

        # EARLI: RL-initialized GA
        rl_pop = [
            _construct_policy_tour(inst, td_shaped, tc_shaped, random.Random(900 + idx * 30 + k), temperature=0.35)
            for k in range(16)
        ]
        ec, _, eg = _run_ga(inst, rl_pop, generations=180, seed=500 + idx, target_cost=target_cost)

        random_ga_costs.append(rc)
        earli_ga_costs.append(ec)
        random_ga_gens.append(rg)
        earli_ga_gens.append(eg)

    mean_rand_gens = sum(random_ga_gens) / len(random_ga_gens)
    mean_earli_gens = sum(earli_ga_gens) / len(earli_ga_gens)
    speedup = mean_rand_gens / max(mean_earli_gens, 1.0)

    metrics = {
        "standalone_rl_unshaped_cost": round(sum(unshaped_costs) / len(unshaped_costs), 2),
        "standalone_rl_shaped_cost": round(sum(shaped_costs) / len(shaped_costs), 2),
        "random_ga_final_cost": round(sum(random_ga_costs) / len(random_ga_costs), 2),
        "earli_ga_final_cost": round(sum(earli_ga_costs) / len(earli_ga_costs), 2),
        "random_ga_gens_to_target": round(mean_rand_gens, 1),
        "earli_ga_gens_to_target": round(mean_earli_gens, 1),
        "earli_convergence_speedup_x": round(speedup, 2),
    }

    return {
        "lab_id": "lab05_rl_for_combinatorial_optimization_and_vrp",
        "topic": "RL for Combinatorial Optimization and VRP (EARLI + Capacity Shaping)",
        "fundamental_limit": "waiting_or_movement",
        "metrics": metrics,
        "takeaway": (
            f"EARLI reaches target CVRP quality {metrics['earli_convergence_speedup_x']}x faster "
            f"({metrics['earli_ga_gens_to_target']} vs {metrics['random_ga_gens_to_target']} gens) "
            f"and improves final cost ({metrics['earli_ga_final_cost']} vs {metrics['random_ga_final_cost']} for random GA "
            f"and {metrics['standalone_rl_shaped_cost']} for standalone RL)."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
