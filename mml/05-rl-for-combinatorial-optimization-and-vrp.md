# Why do standalone neural networks lose to classical delivery-routing solvers—and why does pairing a learned drafter with an exact solver beat either one alone?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Key terms:** route, draft, swap, clock, exact

## Summary
Decades-old exact routing solvers still beat standalone neural networks on delivery dispatch because they test thousands of crisp stop-by-stop swaps per second without breaking truck weight limits. Yet those exact solvers waste precious minutes climbing out of blind random starting routes. Using a learned model to draft sensible starting clusters in milliseconds—and handing that draft straight to the exact solver—gets the best of both worlds.

## Direct Answer
Routing delivery trucks under strict weight limits, one-way streets, and tight customer time windows requires checking thousands of exact local stop swaps. A standalone learned model sketches a route in milliseconds, yet misses tight local improvements that specialized classical solvers spot effortlessly. Classical solvers, meanwhile, polish routes sharply yet burn most of a one-minute dispatch deadline repairing messy random starting layouts. Splitting the job—letting a learned model recall global map clusters to draft strong starting routes on round zero, then handing those drafts to the exact solver for tight local polish—reaches shorter routes in a fraction of the search time.

## Cause-and-Effect Chain (Core Limit: Clock and hardware time)
1. Why 1 — Why do standalone neural routing models still lose to mature exact truck-routing solvers? Because exact local search tests thousands of crisp stop-by-stop swaps per second that a single neural pass cannot check.
1. Why 2 — Why do classical exact solvers still leave route savings on the table under tight one-minute dispatch clocks? Because starting from blind random routes forces them to spend most of their clock untangling poor global groupings.
1. Why 3 — Why does seeding the exact solver with learned starting drafts cut search time dramatically and produce shorter routes? Because the learned drafts already place nearby stops onto balanced trucks on round zero, freeing the entire clock for tight local polish.
1. Why 4 — Why does guiding the learned drafter on truck load limits improve the paired result? Because penalizing awkward half-empty dead-end loads produces cleaner starting layouts that the exact solver can refine much farther.
1. Why 5 — What deep limit drives this? Clock and hardware time: strict dispatch deadlines make exhaustive exact search from scratch too slow, so splitting fast global drafting from exact local polish wins outright.

## Underlying Mechanism
The two methods excel at completely non-overlapping parts of the search. Exact local-search solvers evaluate thousands of crisp edge swaps every second while strictly obeying every truck-capacity and time-window rule, yet have zero memory from yesterday's city maps so they start cold from scratch. Learned routing models absorb global cluster structure across thousands of past dispatch days and output sensible truck groupings in milliseconds, yet lack exact local swap precision. Warm-starting the exact solver with learned drafts skips hundreds of wasted cold-start rearrangement rounds while keeping one hundred percent of the exact solver's precision.

- **Exact condition that breaks it:** Learned starting drafts add little value on tiny maps where exact solvers already finish in milliseconds on their own, or when each day's routing constraints share zero structural pattern with past days.
- **Why the fix works:** Remembering global map structure inside a fast learned drafter eliminates wasted cold-start search rounds, while handing those drafts directly to an exact solver preserves airtight truck-capacity rules and crisp local stop swaps.
- **Where it stops working:** Skip adding a learned drafter whenever an exact solver already finishes comfortably inside your dispatch clock, or when every new instance has completely unrelated structure.
- **What would show this is wrong:** If random-start exact search reached target route quality just as quickly as draft-seeded search on unseen multi-truck maps, or if a standalone learned model beat the paired solver under equal clock time, this principle would be wrong.

## Measured Lab Check
- **Measured result:** Exact routing solvers check thousands of crisp stop swaps per second yet waste precious dispatch minutes untangling random starts; handing them a fast learned draft on round zero delivers shorter routes far faster.

## Self-Check Questions
- **Q:** Why do standalone neural networks still lose to decades-old exact truck-routing solvers?
  - *Direct answer:* Because exact local-search routines check thousands of crisp stop-by-stop swaps per second that a single neural forward pass cannot test.
  - *Common mistake:* Assuming newer neural models automatically beat classical exact solvers on every optimization task.
- **Q:** Why do exact solvers still leave savings on the table under a one-minute dispatch clock?
  - *Direct answer:* Starting from blind random routes forces them to spend most of their clock untangling poor global stop groupings.
  - *Common mistake:* Thinking exact solvers already operate at their theoretical speed ceiling.
- **Q:** Why does guiding the learned drafter on truck load limits improve the paired result?
  - *Direct answer:* Avoiding awkward half-empty trucks gives the exact solver cleaner global groupings to refine much farther.
  - *Common mistake:* Assuming any rough starting draft works just as well as a load-balanced draft.
- **Q:** When should you skip adding a learned drafter altogether?
  - *Direct answer:* Whenever the exact solver already finishes comfortably inside your real-world dispatch deadline.
  - *Common mistake:* Adding machine learning where exact math already finishes in milliseconds.

## Research Terminology & Primary Sources
- **EARLI** — *using a learned policy to build starting routes for an exact evolutionary or GPU solver (such as NVIDIA cuOpt)*
- **CVRP (Capacitated Vehicle Routing)** — *assigning limited-capacity trucks to serve every stop at minimum total distance*
- **MVMoE & solver-in-the-loop** — *multi-expert learned routing drafts and learned constraint pruning inside exact integer solvers*
- **Survey:** `research/deep-surveys/05-rl-for-combinatorial-optimization-and-vrp.md` (`d5dde4958143bef8…`)
- **Primary Sources:** `raw-material/auto-ingested/09.txt, arXiv:2405.01029, arXiv:2406.18781`
