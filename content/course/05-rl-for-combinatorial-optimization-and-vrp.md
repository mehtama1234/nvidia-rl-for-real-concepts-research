---json
{
  "num": 5,
  "key": "p5",
  "slug": "05-rl-for-combinatorial-optimization-and-vrp",
  "short_title": "Pairing Learned Drafts With Exact Solvers (15.5× Faster)",
  "lectures": "Lecture 09",
  "glyph": "warm_start",
  "glyph2": "world_map",
  "limit": "waiting_or_movement",
  "limit_label": "Clock and hardware time",
  "lab_id": "lab05_rl_for_combinatorial_optimization_and_vrp",
  "everyday_words": ["route", "draft", "swap", "clock", "exact"],
  "sources": "raw-material/auto-ingested/09.txt (pp. 1–17), mvmoe-combinatorial-vrp-and-ilp-rl.md (arXiv:2405.01029, arXiv:2406.18781), labs/lab05",
  "lab_takeaway": "Handing learned starting routes to an exact truck solver reaches target quality 15.51× faster (11.2 vs. 174.5 rounds) and lowers final distance to 390.8 (vs. 415.05 random start)."
}
---

# Why Pairing a Learned Drafter With Exact Solvers Beats Pure Neural Networks in Delivery Routing

> Delivery routing needs thousands of exact stop swaps per second where classical solvers still beat standalone learned models. Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, finishes 15.51× faster with shorter total distance.

## Core Question & Direct Answer

**Why do standalone learned models lose to decades-old delivery routing solvers, and how does handing a learned draft to an exact solver cut search time 15.5×?**

Routing delivery trucks under weight limits and time windows requires checking thousands of exact stop-by-stop swaps. A standalone learned model picks routes in one fast pass, yet leaves extra miles on the table compared to tuned exact solvers. Classical solvers polish routes tightly, yet waste most of their 1-minute dispatch clock climbing out of blind random starting routes. Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, hits target quality 15.51× faster and reaches shorter total distance (390.8 vs. 415.05 in Lab 05).

## Underlying Mechanism

Two strengths do not overlap: exact local-search solvers test thousands of crisp edge swaps per second with guaranteed truck-capacity compliance, whereas learned models remember global cluster patterns across thousands of past maps in milliseconds. Starting the exact solver from learned drafts skips over 160 slow global-rearrangement rounds (11.2 rounds versus 174.5 from random starts) while keeping 100% of the exact solver's local precision.

**Exact condition that breaks it:** Learned starting drafts add little value when a map is tiny enough for an exact solver to finish in milliseconds anyway, or when every single day's routing constraints share zero pattern with past days.

## Why It Is a Problem & Why It Is Hard

- **Why it is a problem:** U.S. freight exceeds $1,000B a year (so even 1% shorter routes saves over $10B), yet live dispatch runs under strict 1-minute clocks where pure exact search stalls and standalone learned models miss tight swaps.
- **Why it is hard:** Real road distances are uneven (one-way streets, traffic), trucks have mixed weight limits and delivery windows, and a single invalid stop breaks the whole schedule.

## Five-Why Chain

1. Why 1 — Why does Course Lecture 09 state plainly that standalone learned models usually lose to top classical truck-routing solvers? Because exact local search tests thousands of crisp route swaps per second that a single learned pass misses.
2. Why 2 — Why do classical solvers still miss better routes under a 1-minute clock? Because starting from blind random routes forces them to spend most rounds fixing poor global groupings.
3. Why 3 — Why does seeding the solver with learned drafts cut rounds from 174.5 down to 11.2 (15.51× faster) and lower distance from 415.05 to 390.8? Because the learned drafts already group nearby stops onto sensible trucks on round zero.
4. Why 4 — Why does guiding the learned drafter on truck weight limits help? Because steering away from half-empty dead-end loads produces cleaner starting routes for the exact solver to refine.
5. Why 5 — What deep limit drives this? Clock and hardware time: strict dispatch deadlines make exhaustive search from scratch too slow, so splitting fast global drafting from exact local polish wins.

## Why the Fix Works

Storing global routing patterns in a fast learned model removes cold-start search rounds, while handing those drafts to an exact solver preserves strict truck-capacity rules and crisp local swaps.

## Three Views (Universities, Frontier Labs, Live Systems)

- **Universities:** Recent exact-solver research puts a tiny learned rule inside integer-math solvers to decide which extra constraints to drop, beating hand-tuned solver rules on 4 of 5 tests and working on 50% larger maps.
- **Frontier Labs:** Multi-expert routing models now handle 10 unseen mix-and-match delivery constraints, while pairing learned starting routes with parallel graphics-chip route solvers speeds up 500-stop real Brazilian delivery maps.
- **Live Systems:** Under real 1-minute dispatch deadlines, specialized classical and parallel-chip route solvers beat standalone learned models; live logistics uses trial-and-score learning inside the solver (starting drafts, rule pruning, move choice).
- **Gap Diagnosis:** Many papers test standalone learned models on tiny straight-line toy maps. Live fleets run uneven city road tables and tight dispatch deadlines where trial-and-score learning delivers its biggest gain as a fast partner to an exact solver.

## Where It Stops & Disproof Check

- **Where it stops:** Do not add a learned drafter when exact solvers already finish comfortably inside your clock budget, or when every problem has completely unrelated structure.
- **Disproof check:** If random-start search reached target route quality as fast as draft-seeded search on unseen multi-truck maps, or if a standalone learned model beat the paired solver under equal clock time, this principle would be wrong.

## Related Deep-Dive Concepts

### Why Pairing a Learned Drafter With an Exact Solver Beats Either One Alone [hybrid-routing-solvers | u4 | 6]

- **Limit:** Clock and hardware time
- **Plain answer:** Scheduling delivery trucks under weight limits and 1-minute deadlines requires checking thousands of exact stop swaps per second, where specialized exact solvers beat standalone learned models. Using a learned model to draft strong starting routes in milliseconds and handing them to the exact solver finishes 15.5× faster with shorter total distance.
- **Mechanism:** Classical route solvers test thousands of exact local stop swaps per second and obey every truck-capacity limit strictly, yet starting from random routes wastes over a hundred rounds fixing bad global groupings. A learned routing model remembers global map patterns across past days and sketches a sensible starting layout immediately, letting the exact solver spend its entire clock polishing tight swaps.
- **What changed:** Stopped trying to replace exact routing solvers with a standalone learned network; used the learned model to warm-start the exact solver.
- **Why it helps:** Skips over 160 slow cold-start rounds while keeping 100% of the exact solver's capacity rules and local swap precision.
- **Why it matters:** Under tight real-world clocks, combining learned global pattern memory with exact discrete search beats either method on its own.
- **Common mistake:** Assuming a learned neural model must replace classical exact algorithms end to end to be useful.
- **Worked numbers:** In Lab 05, handing learned starting routes to the exact solver cuts rounds from 174.5 down to 11.2 (15.51× faster) and reduces final truck distance from 415.05 to 390.8.
- **Where it stops:** Adds little value on tiny maps where exact solvers already finish in milliseconds, or when every single day's routing rules share zero pattern with past days.

#### Steps

1. Test a standalone learned model on multi-truck routes: fast in one pass, yet misses tight local swaps.
2. Test an exact solver from random starting routes: finds strong routes eventually, yet needs 174.5 rounds to hit target quality.
3. Train a learned model with truck-capacity guidance to produce diverse, valid starting routes on round zero.
4. Hand those learned starting routes straight to the exact solver.
5. Target quality arrives in just 11.2 rounds (15.51× faster) and final distance drops from 415.05 down to 390.8.

#### Deep Why-Questions

- **Q:** Why do standalone learned models still lose to decades-old exact truck-routing solvers?
  - **Direct:** Because exact local-search routines test thousands of precise stop-by-stop swaps per second that a single neural pass cannot check.
  - **Mistake:** Assuming newer neural models automatically beat classical solvers on every math problem.
- **Q:** Why do exact solvers still leave savings on the table under a 1-minute dispatch clock?
  - **Direct:** Starting from blind random routes forces them to burn most of their time budget untangling poor global groupings.
  - **Mistake:** Thinking exact solvers have no room to speed up.
- **Q:** Why does guiding the learned drafter on truck weight limits improve the final paired result?
  - **Direct:** Avoiding awkward half-empty loads produces cleaner starting routes that the exact solver can polish much farther.
  - **Mistake:** Assuming any rough draft is good enough as a starting point.
- **Q:** When should you skip adding a learned drafter altogether?
  - **Direct:** Whenever the exact solver already finishes comfortably inside your real-world clock limit.
  - **Mistake:** Adding machine learning where exact math already finishes in milliseconds.

## Technical Terms Reference

| Research Paper Name | Plain Meaning |
|---|---|
| `EARLI` | using a learned policy to build starting routes for an exact evolutionary or GPU solver (such as NVIDIA cuOpt) |
| `CVRP (Capacitated Vehicle Routing)` | assigning limited-capacity trucks to serve every stop at minimum total distance |
| `MVMoE & solver-in-the-loop` | multi-expert learned routing drafts and learned constraint pruning inside exact integer solvers |
