# nvidia-rl-for-real-concepts-research — Why does giving a classic route planner a learned first draft cut search time tenfold?

# Deep Survey 05: Why Pairing a Learned Drafter With Exact Solvers Beats Pure Neural Networks in Delivery Routing

## Verified Primary Sources & Inspection Scope
- **Primary local course source:** `raw-material/auto-ingested/09.txt` (SHA-256: `832ea109a8dafb39e199eaada22d8559414dddd30398806442aa3aed9cdfb9db`, `complete_source_read`, 17 pages, Lecture 09: *RL & Optimization*).
- **Primary local frontier source:** `raw-material/frontier-sources/mvmoe-combinatorial-vrp-and-ilp-rl.md` (SHA-256: `93c034fe0a93e08c5356c5e427d50df79719dabfe3acf379ba8de25bbdff60ce`, `complete_source_read`, *Multi-Task Neural VRP Solvers (MVMoE), Learning to Remove ILP Cuts, and Classical Solver Trade-Offs (2024–2026)*).
- **Reproducible CPU Lab:** `labs/lab05_rl_for_combinatorial_optimization_and_vrp.py`
- **Core Limit:** Clock and hardware time (`waiting_or_movement`)

---

## In 20 Seconds (Zero Background Needed · Zero Analogies)
Delivery routing needs thousands of exact stop swaps per second where classical solvers still beat standalone learned models. Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, finishes 15.51× faster with shorter total distance.

## 1. Core Question & Direct Plain-English Answer
**Why do standalone learned models lose to decades-old delivery routing solvers, and how does handing a learned draft to an exact solver cut search time 15.5×?**

Routing delivery trucks under weight limits and time windows requires checking thousands of exact stop-by-stop swaps. A standalone learned model picks routes in one fast pass, yet leaves extra miles on the table compared to tuned exact solvers. Classical solvers polish routes tightly, yet waste most of their 1-minute dispatch clock climbing out of blind random starting routes. Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, hits target quality 15.51× faster and reaches shorter total distance (390.8 vs. 415.05 in Lab 05).

## 2. The Deep Principle Directly (No Analogy)
Two strengths do not overlap: exact local-search solvers test thousands of crisp edge swaps per second with guaranteed truck-capacity compliance, whereas learned models remember global cluster patterns across thousands of past maps in milliseconds. Starting the exact solver from learned drafts skips over 160 slow global-rearrangement rounds (11.2 rounds versus 174.5 from random starts) while keeping 100% of the exact solver's local precision.

**Exact condition that breaks it:** Learned starting drafts add little value when a map is tiny enough for an exact solver to finish in milliseconds anyway, or when every single day's routing constraints share zero pattern with past days.

## 3. Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** U.S. freight exceeds $1,000B a year (so even 1% shorter routes saves over $10B), yet live dispatch runs under strict 1-minute clocks where pure exact search stalls and standalone learned models miss tight swaps.
- **Why it is hard:** Real road distances are uneven (one-way streets, traffic), trucks have mixed weight limits and delivery windows, and a single invalid stop breaks the whole schedule.

## 4. Asking 'Why?' Five Times
1. Why 1 — Why does Course Lecture 09 state plainly that standalone learned models usually lose to top classical truck-routing solvers? Because exact local search tests thousands of crisp route swaps per second that a single learned pass misses.
1. Why 2 — Why do classical solvers still miss better routes under a 1-minute clock? Because starting from blind random routes forces them to spend most rounds fixing poor global groupings.
1. Why 3 — Why does seeding the solver with learned drafts cut rounds from 174.5 down to 11.2 (15.51× faster) and lower distance from 415.05 to 390.8? Because the learned drafts already group nearby stops onto sensible trucks on round zero.
1. Why 4 — Why does guiding the learned drafter on truck weight limits help? Because steering away from half-empty dead-end loads produces cleaner starting routes for the exact solver to refine.
1. Why 5 — What deep limit drives this? Clock and hardware time: strict dispatch deadlines make exhaustive search from scratch too slow, so splitting fast global drafting from exact local polish wins.

## 5. Why the Fix Works (Direct Cause and Effect)
Storing global routing patterns in a fast learned model removes cold-start search rounds, while handing those drafts to an exact solver preserves strict truck-capacity rules and crisp local swaps.

## 6. Three Perspectives (2026)
- **Universities:** Recent exact-solver research puts a tiny learned rule inside integer-math solvers to decide which extra constraints to drop, beating hand-tuned solver rules on 4 of 5 tests and working on 50% larger maps.
- **Frontier Labs:** Multi-expert routing models now handle 10 unseen mix-and-match delivery constraints, while pairing learned starting routes with parallel GPU route solvers speeds up 500-stop real Brazilian delivery maps.
- **Live Systems:** Under real 1-minute dispatch deadlines, specialized classical and GPU route solvers beat standalone learned models; live logistics uses trial-and-score learning inside the solver (starting drafts, rule pruning, move choice).
- **Gap Between Papers and Real Use:** Many papers test standalone learned models on tiny straight-line toy maps. Live fleets run uneven city road tables and tight dispatch deadlines where trial-and-score learning delivers its biggest gain as a fast partner to an exact solver.

## 7. Verified CPU Lab Numbers
> Handing learned starting routes to an exact truck solver reaches target quality 15.51× faster (11.2 vs. 174.5 rounds) and lowers final distance to 390.8 (vs. 415.05 random start).

| Measured Quantity | Verified Value |
|---|---|
| Total truck distance from plain learned routes alone | `421.69` |
| Total truck distance from weight-guided learned routes alone | `419.76` |
| Final truck distance starting the exact solver from random routes | `415.05` |
| Final truck distance starting the exact solver from learned draft routes | `390.8` |
| Search rounds needed from random starts | `174.5` |
| Search rounds needed from learned draft starts | `11.2` |
| Speedup from handing learned drafts to the exact solver (times faster) | `15.51` |

## 8. Related Step-by-Step Concepts & Self-Check Questions
### Why Pairing a Learned Drafter With an Exact Solver Beats Either One Alone
Scheduling delivery trucks under weight limits and 1-minute deadlines requires checking thousands of exact stop swaps per second, where specialized exact solvers beat standalone learned models. Using a learned model to draft strong starting routes in milliseconds and handing them to the exact solver finishes 15.5× faster with shorter total distance.

- **How it works directly:** Classical route solvers test thousands of exact local stop swaps per second and obey every truck-capacity limit strictly, yet starting from random routes wastes over a hundred rounds fixing bad global groupings. A learned routing model remembers global map patterns across past days and sketches a sensible starting layout immediately, letting the exact solver spend its entire clock polishing tight swaps.
- **Worked numbers:** In Lab 05, handing learned starting routes to the exact solver cuts rounds from 174.5 down to 11.2 (15.51× faster) and reduces final truck distance from 415.05 to 390.8.
- **Common mistake:** Assuming a learned neural model must replace classical exact algorithms end to end to be useful.
- **Where it stops working:** Adds little value on tiny maps where exact solvers already finish in milliseconds, or when every single day's routing rules share zero pattern with past days.

## 9. Where It Stops Working, Disproof Test & Paper Names
- **Where it stops:** Do not add a learned drafter when exact solvers already finish comfortably inside your clock budget, or when every problem has completely unrelated structure.
- **How to disprove this:** If random-start search reached target route quality as fast as draft-seeded search on unseen multi-truck maps, or if a standalone learned model beat the paired solver under equal clock time, this principle would be wrong.

**Paper names for the plain ideas above:**
- **EARLI** — *using a learned policy to build starting routes for an exact evolutionary or GPU solver (such as NVIDIA cuOpt)*
- **CVRP (Capacitated Vehicle Routing)** — *assigning limited-capacity trucks to serve every stop at minimum total distance*
- **MVMoE & solver-in-the-loop** — *multi-expert learned routing drafts and learned constraint pruning inside exact integer solvers*

---

# Why do standalone learned models lose to decades-old delivery routing solvers, and how does handing a learned draft to an exact solver cut search time 15.5×?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** route, draft, swap, clock, exact

## In 20 Seconds (Plain English · Zero Background · Zero Analogies)
Delivery routing needs thousands of exact stop swaps per second where classical solvers still beat standalone learned models. Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, finishes 15.51× faster with shorter total distance.

## Direct Plain-English Answer
Routing delivery trucks under weight limits and time windows requires checking thousands of exact stop-by-stop swaps. A standalone learned model picks routes in one fast pass, yet leaves extra miles on the table compared to tuned exact solvers. Classical solvers polish routes tightly, yet waste most of their 1-minute dispatch clock climbing out of blind random starting routes. Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, hits target quality 15.51× faster and reaches shorter total distance (390.8 vs. 415.05 in Lab 05).

## Asking 'Why?' Five Times (Core Limit: Clock and hardware time)
1. Why 1 — Why does Course Lecture 09 state plainly that standalone learned models usually lose to top classical truck-routing solvers? Because exact local search tests thousands of crisp route swaps per second that a single learned pass misses.
1. Why 2 — Why do classical solvers still miss better routes under a 1-minute clock? Because starting from blind random routes forces them to spend most rounds fixing poor global groupings.
1. Why 3 — Why does seeding the solver with learned drafts cut rounds from 174.5 down to 11.2 (15.51× faster) and lower distance from 415.05 to 390.8? Because the learned drafts already group nearby stops onto sensible trucks on round zero.
1. Why 4 — Why does guiding the learned drafter on truck weight limits help? Because steering away from half-empty dead-end loads produces cleaner starting routes for the exact solver to refine.
1. Why 5 — What deep limit drives this? Clock and hardware time: strict dispatch deadlines make exhaustive search from scratch too slow, so splitting fast global drafting from exact local polish wins.

## Deep Principle Directly (No Analogy)
Two strengths do not overlap: exact local-search solvers test thousands of crisp edge swaps per second with guaranteed truck-capacity compliance, whereas learned models remember global cluster patterns across thousands of past maps in milliseconds. Starting the exact solver from learned drafts skips over 160 slow global-rearrangement rounds (11.2 rounds versus 174.5 from random starts) while keeping 100% of the exact solver's local precision.

- **Exact condition that breaks it:** Learned starting drafts add little value when a map is tiny enough for an exact solver to finish in milliseconds anyway, or when every single day's routing constraints share zero pattern with past days.
- **Why the fix works:** Storing global routing patterns in a fast learned model removes cold-start search rounds, while handing those drafts to an exact solver preserves strict truck-capacity rules and crisp local swaps.
- **Where it stops working:** Do not add a learned drafter when exact solvers already finish comfortably inside your clock budget, or when every problem has completely unrelated structure.
- **How to disprove this:** If random-start search reached target route quality as fast as draft-seeded search on unseen multi-truck maps, or if a standalone learned model beat the paired solver under equal clock time, this principle would be wrong.

## Verified CPU Lab Check
- **Measured result:** Handing learned starting routes to an exact truck solver reaches target quality 15.51× faster (11.2 vs. 174.5 rounds) and lowers final distance to 390.8 (vs. 415.05 random start).

## Four Deep Why-Questions (Check Your Understanding)
- **Q:** Why do standalone learned models still lose to decades-old exact truck-routing solvers?
  - *Direct answer:* Because exact local-search routines test thousands of precise stop-by-stop swaps per second that a single neural pass cannot check.
  - *Common mistake:* Assuming newer neural models automatically beat classical solvers on every math problem.
- **Q:** Why do exact solvers still leave savings on the table under a 1-minute dispatch clock?
  - *Direct answer:* Starting from blind random routes forces them to burn most of their time budget untangling poor global groupings.
  - *Common mistake:* Thinking exact solvers have no room to speed up.
- **Q:** Why does guiding the learned drafter on truck weight limits improve the final paired result?
  - *Direct answer:* Avoiding awkward half-empty loads produces cleaner starting routes that the exact solver can polish much farther.
  - *Common mistake:* Assuming any rough draft is good enough as a starting point.
- **Q:** When should you skip adding a learned drafter altogether?
  - *Direct answer:* Whenever the exact solver already finishes comfortably inside your real-world clock limit.
  - *Common mistake:* Adding machine learning where exact math already finishes in milliseconds.

## Paper Names & Verified Source
- **EARLI** — *using a learned policy to build starting routes for an exact evolutionary or GPU solver (such as NVIDIA cuOpt)*
- **CVRP (Capacitated Vehicle Routing)** — *assigning limited-capacity trucks to serve every stop at minimum total distance*
- **MVMoE & solver-in-the-loop** — *multi-expert learned routing drafts and learned constraint pruning inside exact integer solvers*
- **Pinned Survey:** `research/deep-surveys/05-rl-for-combinatorial-optimization-and-vrp.md` (SHA-256: `7220e2a17b6593a0…`)
- **Primary Sources:** `raw-material/auto-ingested/09.txt (pp. 1–17), mvmoe-combinatorial-vrp-and-ilp-rl.md (arXiv:2405.01029, arXiv:2406.18781), labs/lab05`
