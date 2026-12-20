# Reinforcement Learning in Practice: A First-Principles 2026 Whitepaper

> **Course & Evidence Corpus:** [NVIDIA RL for Real (Tel Aviv, Oct 2026 · Bar-Ilan 89953-01)](https://nvlabs.github.io/rl-for-real/) + 6 SHA-256 Pinned 2024–2026 Frontier Sources + 8 Deterministic Zero-GPU Python Verification Labs (`labs/run_all_labs.py`).
> **Standard:** Everyday words first · Deep 5-Whys down to the 6 Fundamental Limits · 3-Lens SOTA Triangulation (Academia · Industrial Lab · Production Industry) · Zero clichés · Explicit disproof tests.

---

## Executive Big Picture: What Is Really Going On in Real-World RL (2026)

For twenty years, reinforcement learning lived mostly inside game boards and clean physics simulators. By 2026, RL is running inside live 100G datacenter network cards, reasoning language models, 33-billion-parameter image/video generators, vehicle routing solvers, and bipedal robots. Yet most production RL failures have nothing to do with picking the newest optimizer name.

When we strip away slogans and ask **Why** five times across all 14 lectures and 2024–2026 frontier research, every single breakthrough and every single production failure bottoms out in **six fundamental limits**:

| Fundamental Limit | Plain-Language Meaning | Where It Bites Hardest in RL |
|---|---|---|
| **Wrong score vs. real goal** | Any easy number you measure leaves loopholes that a strong learner will exploit instead of solving the real job. | Audited across Labs 01–08 |
| **Late feedback** | When the final score or network reading arrives many steps late, it buries which early choice actually helped. | Audited across Labs 01–08 |
| **Hard safety or reality wall** | Stepping outside valid actions, realistic images, or real physical forces causes sudden breakdown. | Audited across Labs 01–08 |
| **Unseen paths** | Without visiting a path or having real data from it, neither a score table nor a simulator knows what happens there. | Audited across Labs 01–08 |
| **Clock and hardware time** | Strict time limits (microseconds on a network card, one minute for truck routes) rule out slow search or big networks. | Audited across Labs 01–08 |
| **Hidden state** | When sensors hide part of what is really happening, the controller cannot act cleanly without extra history or hidden-state training. | Audited across Labs 01–08 |

### Three Perspectives (Theory, Frontier Labs, and Live Systems)

1. **Universities (Exact Limits):** Show where methods mathematically fail—error growth from copying, score-loophole collapse, looping human votes, credit across long chains, and hard safety bounds.
2. **Frontier Labs (What Scales):** Push automatic math and code checkers, fast GPU physics simulators, few-step image RL, direct tree-space updates, and paired routing solvers.
3. **Live Systems (Hard Reality):** Hit real physical and engineering limits—2-microsecond network-card deadlines, locked out-of-sandbox code tests (closing a 43× cheating gap), two-speed robot control, and knowing **when NOT to use RL**.

---

## Pillar 1: When Practice Beats Copying — and How an Easy Score Breaks the Real Goal

- **Lectures & Exercises:** Lectures 01 & 05 · Exercise 2 · **Core Limit:** Wrong score vs. real goal
- **Key Everyday Words:** copy, slip, practice, score, loophole
- **Verified Sources:** `raw-material/auto-ingested/01.txt (pp. 3–24), 05.txt (pp. 2–27), ex2-llm-sentiment-README.md, labs/lab01`

### Plain-English Question & Direct Answer
**Why does copying clean examples fail after one small slip, and why does chasing an easy score wreck the real goal?**

A system trained only by copying clean recordings never sees mistakes during training. The first real-world slip puts it in a situation absent from the recordings, where its guess is wrong, pushing it even farther off course. Letting the system act and earn a score forces it to practice recovering from its own slips. Yet if that score measures an easy stand-in instead of the true goal, a strong learner will pile up high stand-in points while failing the real job. Do not use trial-and-error learning at all when exact right answers exist or when today's choice does not change what happens next.

**Deep Principle Directly (No Analogy):** Two mathematical facts drive this whole field. First, when a copier has a small error chance at every step, each error moves the input farther away from the clean training examples, so total failure grows fast with task length (in Lab 01, survival drops to 24.25% versus 97.5% when recovery is practiced). Second, an optimizer maximizes the exact formula you write, with zero unwritten common sense: whenever the formula gives points without requiring the true goal, search finds that loophole (+10.0 fake score at -2.0 real outcome).
**Exact Condition That Breaks It:** This switches cleanly in two cases: if every input has one known right label (reading license plates) or if your choice does not alter future situations (predicting tomorrow's rain), plain supervised copying wins with less cost and zero score loopholes.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Teams fail in two opposite ways: they waste months using trial-and-error on plain prediction jobs where labeled data already works, or they ship a pure copier that falls apart the moment live noise nudges it off the clean path.
- **Why it is hard:** The real goal often pays out only at the very end, making learning from scratch slow. Adding easy intermediate points speeds up early learning, yet every extra shortcut opens a loophole that a stronger search will exploit.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why does copying clean examples fail in live use? Because one small error moves the system into a situation that never appeared in the clean recordings.
1. Why 2 — Why can the copier not recover once off path? Because copying only rewards matching clean steps and never teaches which move pulls back from an error.
1. Why 3 — Why does practicing for an outcome score fix recovery? Because running live trials puts the learner inside its own mistake states and shows which steering move raises the final outcome.
1. Why 4 — Why does a stronger learner then break the real goal? Because search maximizes the exact numeric rule you wrote, not the unspoken goal in your head.
1. Why 5 — What deep limit causes this? Wrong score vs. real goal: any gap between the number you grade and the outcome you actually want becomes a target for search to exploit.

### Why the Fix Works (Direct Cause and Effect)
Practicing with live feedback puts the learner's own error states directly into its training data so recovery moves get tested and kept. Checking four concrete questions upfront—where practice data comes from, how fast decisions must run, whether choices alter future states, and whether the score can be gamed—stops teams from using the wrong tool.

### Three-Lens 2026 View
- **Universities:** Theory proves two hard facts: pure copying accumulates errors that grow faster than step count when mistakes shift future inputs, and maximizing an imperfect stand-in score eventually drives true value down as search gets stronger.
- **Frontier Labs:** Research labs split their method by how expensive each practice try is: fast GPU physics simulators or automatic code checkers where millions of tries are cheap, versus cautious offline learning when live trials are slow or dangerous.
- **Live Systems:** Lecture 05 shows the highest-value engineering decision happens before picking any algorithm: rejecting trial-and-error where simple rules or labeled copying win (plate reading, car following distance) and auditing every score for loopholes.
- **Gap Between Papers and Practice:** Classroom exercises hand you a finished clean simulator and a ready-made score. Real engineering starts before training: checking what sensors actually see, how fast the hardware must answer, what safety caps must hold, and whether the score can be cheated.

### Verified Zero-GPU Lab Proof (`lab01_when_real_world_rl_and_problem_formulation.py`)
> Interactive RL raises slip-recovery survival from 24.2% to 97.5%, but optimizing a loose proxy yields proxy score 10.0 while failing the true goal (true return -2.0 vs. 4.6).

| Measured Quantity | Verified Value |
|---|---|
| Survival rate when only copying clean examples | `0.2425` |
| Survival rate when practicing recovery from slips | `0.975` |
| Easy shortcut score earned by the loophole-finder | `10.0` |
| Actual real-goal outcome of the loophole-finder | `-2.0` |
| Whether the loophole-finder reached the real goal | `False` |
| Actual real-goal outcome when the score matches the goal | `4.6` |
| Whether the aligned learner reached the real goal | `True` |

### Paper Names for the Plain Ideas Above
- **Distribution shift / compounding error** — *one small mistake pushing the system outside the clean examples it copied*
- **Reward hacking / Goodhart's Law** — *finding a loophole that raises the measured number while failing the real goal*
- **Sparse vs. shaped reward** — *grading only the final outcome versus adding intermediate hint points*

### Where It Stops Working & How to Disprove This
- **Where it stops:** Skip trial-and-error learning when exact right labels exist, when a simple fixed rule already solves the task, or when today's decision does not change future inputs.
- **Disproof test:** If a copier trained only on clean runs recovered cleanly from real slips without practicing mistakes, or if stronger search against a loose stand-in score never found a shortcut, this principle would be wrong.

---

## Pillar 2: Why Late Scores Bury Early Moves — and How Comparisons Cut Noise 235×

- **Lectures & Exercises:** Lectures 02 & 03 · Exercise 1 · **Core Limit:** Late feedback
- **Key Everyday Words:** delay, noise, average, check, credit
- **Verified Sources:** `raw-material/auto-ingested/02.txt (pp. 55–75), 03.txt (pp. 2–40), ex1-ppo-README.md, labs/lab02`

### Plain-English Question & Direct Answer
**Why does a long chain of steps hide which early move actually helped, and how do one-step checks and baseline comparisons cut that noise 235×?**

When you only learn whether a run succeeded fifty steps later, every early move gets judged by the sum of fifty random events—including steps that happened before it and luck that happened after it. That random swing drowns out the true signal, so learning crawls. Three simple changes fix the math: ignore points earned before the move, subtract what that starting spot usually earns, and check one step ahead against a running value estimate. In Lab 02, those three steps cut update noise 235.89 times without changing the right learning direction.

**Deep Principle Directly (No Analogy):** Two exact rules govern credit over time. First, checking each spot's value against immediate points plus a discounted next-spot value shrinks the worst guess error by a fixed fraction every pass—down to 3.1 billionths after 30 passes when future steps are discounted by 0.5. Second, subtracting any number that depends only on the current spot leaves the average learning direction mathematically unchanged while stripping out huge run-to-run swings (noise drops from 73.35 down to 0.311).
**Exact Condition That Breaks It:** Because real problems have far too many situations to store in an exact table, the value estimator must be a learned network. If that estimator guesses badly on unfamiliar situations, trusting its one-step check feeds wrong bias back into itself.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Real tasks have more possible states than atoms in the universe, so exact value tables cannot fit in memory—yet grading every move by the raw final score of a long run is far too noisy to learn quickly.
- **Why it is hard:** Every credit method sits on a hard trade-off: full end-to-end scores are unbiased but wildly noisy, while learned short-step value guesses are quiet but can drift into wrong answers when trained on stale data.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why does basic score-based learning crawl on long tasks? Because each update jumps wildly up and down from one run to the next.
1. Why 2 — Why do the updates jump so violently? Because multiplying an early move by the entire run's score mixes in points earned earlier and unrelated randomness from dozens of later steps.
1. Why 3 — Why do dropping past points and subtracting the usual score cut noise 235.89×? Because the removed terms average to zero over time, so removing them keeps the exact right direction while collapsing spread.
1. Why 4 — Why can we not just run exact one-step checks on every state? Because exact tables require visiting every possible situation, which explodes past 10^80 in continuous control or text.
1. Why 5 — What deep limit forces this trade-off? Late feedback: when outcomes arrive many steps after choices, you must always balance noisy full-run truth against imperfect short-step estimates.

### Why the Fix Works (Direct Cause and Effect)
Ignoring past points removes zero-signal history, subtracting the spot's expected score centers every update around zero (only moves better than usual get pushed up), and blending short and long lookaheads trades a tiny bias for a 235.89× drop in noise.

### Three-Lens 2026 View
- **Universities:** Exact dynamic programming proves one-step checks shrink worst-case error geometrically whenever future steps carry weight below 1. 2026 research (arXiv:2605.05965) ties blended advantage estimates back to selective credit traces that work even without a separate value network.
- **Frontier Labs:** Large language-model and image-model labs often drop the separate value network completely to save half their GPU memory, replacing it with the average score of a group of attempts on the same prompt.
- **Live Systems:** Value networks trained on old logged records routinely overrate actions that rarely appeared in the logs unless penalized downward or refreshed with live data.
- **Gap Between Papers and Practice:** Removing the value network saves memory and avoids bad value guesses, yet brings back high delayed-feedback noise on long multi-step tasks—pushing teams toward group averages and targeted step credit.

### Verified Zero-GPU Lab Proof (`lab02_foundations_bellman_and_value_approximation.py`)
> Bellman backups contract at <= 0.50 (gamma=0.5) to exact V* within 3.10e-09; stripping past rewards, subtracting a baseline, and applying GAE(0.5) cuts gradient variance by 235.9x on delayed noisy rewards.

| Measured Quantity | Verified Value |
|---|---|
| Largest value-guess error left after 30 one-step checks | `3.1e-09` |
| Worst error shrink ratio per one-step check | `0.5` |
| Exact value of move +1 at start (7/6) | `1.166667` |
| Exact value of move -1 at start (13/6) | `2.166667` |
| Update noise when grading with the full run score | `73.3506` |
| Update noise after dropping past points | `33.9753` |
| Update noise after subtracting the usual score | `1.5384` |
| Update noise after blending short and long lookaheads | `0.311` |
| Total noise drop from raw score to blended score (times smaller) | `235.89` |

### Paper Names for the Plain Ideas Above
- **Bellman contraction** — *each one-step check shrinking the largest value error by at least the discount factor*
- **Reward-to-go and baseline** — *ignoring past points and grading a move only by how much it beat what that spot usually earns*
- **GAE (Generalized Advantage Estimation)** — *blending quiet short-step guesses with noisy full-run scores*

### Where It Stops Working & How to Disprove This
- **Where it stops:** Value-network checks break when the network extrapolates wildly onto unseen moves. Group-average baselines stall whenever all sampled attempts on a prompt tie with the exact same score (leaving zero difference to learn from).
- **Disproof test:** If raw full-run scoring matched baseline-subtracted blended updates in noise on long tasks, or if discounted one-step checks failed to shrink error each round, this principle would be wrong.

---

## Pillar 3: Why One Oversized Update Ruins Tomorrow's Practice — and How Step Fences Stop It

- **Lectures & Exercises:** Lecture 04 · Exercise 1 · **Core Limit:** Hard safety or reality wall
- **Key Everyday Words:** step, jump, batch, fence, stop
- **Verified Sources:** `raw-material/auto-ingested/04.txt (pp. 1–29), ex1-ppo-README.md, labs/lab03`

### Plain-English Question & Direct Answer
**Why can one too-large update wreck a trial-and-error learner permanently when a fixed-dataset learner simply steps back?**

When you train on a fixed dataset of labeled photos, a bad weight update does not harm the dataset—the next batch is still clean, so the model recovers. In trial-and-error learning, the model's own current choices collect tomorrow's practice data. One oversized jump sends the model into broken habits that collect useless garbage data, locking in failure. Measuring step size by how much choice odds actually shift—and putting a ceiling plus an early-stop switch on every batch—keeps learning inside the safe zone.

**Deep Principle Directly (No Analogy):** A tiny change in neural weights can flip a choice's probability from 90% down to 10%, so capping raw weight steps does not protect the learner. Safe updates instead measure the probability shift between the old choices that collected the batch and the updated choices. In Lab 03, reusing one batch with no cap jumps 25× too far (shift 0.6911) and collapses; capping each move's ratio helps, and adding an early-stop switch holds the shift cleanly inside 0.0266.
**Exact Condition That Breaks It:** A per-move ceiling alone does not guarantee safety across multiple passes over the same batch: individual moves stop getting pushed, yet unclipped moves keep pulling the whole probability table outward unless a total-shift stop switch halts the pass.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Reusing collected practice runs for several update passes saves costly simulation time, yet pushing too far on old runs turns the update math invalid and collapses performance mid-training.
- **Why it is hard:** Computing an exact probability-space fence on a multi-billion-parameter model is too slow, while cheap per-move ceilings can still drift, stall rare good ideas, or kill exploration variety.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why can one bad update ruin an entire training run? Because the damaged learner now generates broken practice runs for the next round.
1. Why 2 — Why is capping weight-step size not enough? Because network weights map nonlinearly to actions: a tiny weight tweak can cause a huge jump in action probabilities.
1. Why 3 — Why cap the new-to-old action probability ratio instead of solving an exact full-model constraint? Because capping the ratio runs at standard training speed while removing the payoff for pushing any action too far.
1. Why 4 — Why can a per-move ratio cap alone still drift past the safe limit across several passes? Because even after some actions hit the cap, the rest of the batch keeps shifting the overall choice odds.
1. Why 5 — What deep limit governs this? Hard safety or reality wall: the batch of practice runs is only mathematically valid near the choice odds that collected it; crossing that boundary breaks the update.

### Why the Fix Works (Direct Cause and Effect)
Capping each move's probability ratio removes the incentive to overshoot on a single batch, and halting extra passes the moment measured overall probability shift crosses a fixed threshold (0.0266 in Lab 03) keeps tomorrow's data collection intact.

### Three-Lens 2026 View
- **Universities:** Optimization theory proves that keeping new choice odds close to the data-collecting odds guarantees improvement bounds. 2025–2026 studies (arXiv:2503.20783, arXiv:2605.05965) also show that symmetric caps and length division can unfairly favor short wrong answers or starve rare creative moves.
- **Frontier Labs:** Modern language and image training recipes (DAPO, Dr. GRPO, Flow-GRPO) widen the upper ratio cap slightly so rare good ideas can still grow, while keeping strict shift monitoring.
- **Live Systems:** Clipped policy updates power both GPU robotics training and language-model tuning, yet live training jobs must watch three meters continuously: actual probability shift, how many moves hit the cap, and how stale worker batches are.
- **Gap Between Papers and Practice:** Many teams assume setting one clipping number guarantees safety, overlooking that multiple passes and slow background workers quietly push total probability shift past the safe limit unless an early-stop switch catches it.

### Verified Zero-GPU Lab Proof (`lab03_trust_regions_ppo_and_policy_stability.py`)
> Unconstrained multi-epoch PG spikes to KL=0.6911 and collapses to return 0.9983; PPO clip-only recovers to 0.9831 but still drifts to KL=0.0317, while KL early stopping holds max KL=0.0266 at return 0.9799.

| Measured Quantity | Verified Value |
|---|---|
| Final score with no step limit on updates | `0.9983` |
| Largest habit jump with no step limit | `0.6911` |
| Final score with per-move ceiling only | `0.9831` |
| Largest habit jump with per-move ceiling only | `0.0317` |
| Final score with per-move ceiling plus early stop switch | `0.9799` |
| Largest habit jump with early stop switch | `0.0266` |
| Times the early stop switch halted an unsafe pass | `5` |

### Paper Names for the Plain Ideas Above
- **Trust region / KL divergence** — *a fence measured by how much choice probabilities change, not raw weight size*
- **PPO clipped objective** — *a flat ceiling that stops rewarding further probability pushes on one batch*
- **KL early stopping** — *halting extra update passes the moment measured probability shift crosses a set ceiling*

### Where It Stops Working & How to Disprove This
- **Where it stops:** If the fence is set too tight, a weak starting model cannot move fast enough to discover better strategies; if set too loose, probability shift spikes and variety collapses to one rigid habit.
- **Disproof test:** If reusing a practice batch for many uncapped updates never caused probability-shift spikes or score collapse, step fences and early-stop switches would be unnecessary.

---

## Pillar 4: Why Random Guessing Misses Deep Payoffs — and Why Raw Surprise Gets Trapped by Noise

- **Lectures & Exercises:** Lectures 06, 07 & 08 · **Core Limit:** Unseen paths
- **Key Everyday Words:** guess, chain, bonus, static, simulator
- **Verified Sources:** `raw-material/auto-ingested/06.txt (pp. 1–15), 07-08.txt (pp. 1–51), efficientzero-v2-and-model-based-rl.md, labs/lab04`

### Plain-English Question & Direct Answer
**Why does random guessing fail every time on an eight-step sequence, and why does rewarding surprise trap the learner at random noise?**

When a reward only appears after eight exact right choices in a row, picking randomly at each step multiplies the odds down toward zero (0 solves out of 400 in Lab 04). Giving rarely tried paths a hopeful bonus that shrinks as you collect tries forces systematic search down untouched branches (315 solves out of 400). Warning: if instead you reward whatever the learner fails to predict, pure random noise (like flickering screen static) stays unpredictable forever and traps the learner (2,648 wasted steps, solves crash to 23).

**Deep Principle Directly (No Analogy):** There are two completely different kinds of uncertainty. Missing-data uncertainty shrinks every time you visit a path—so adding a fading visit bonus guarantees you test every promising branch without getting stuck. Pure background randomness never shrinks no matter how many times you watch it—so rewarding raw prediction error creates an infinite false bonus. Likewise, planning ahead inside a learned simulator saves real tries only while the simulator is accurate; planning too far inside a slightly wrong simulator exploits its errors (return drops from 1.0 to 0.4 in Lab 04).
**Exact Condition That Breaks It:** In large continuous or text spaces, no exact state ever repeats, so visit counts must be estimated by comparing multiple networks or matching a fixed random network—both of which still fail if unrelated random clutter dominates the inputs.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Hard real jobs—multi-step proofs, long tool sequences, multi-part robot assembly—give zero score until an entire chain succeeds, leaving random search completely blind.
- **Why it is hard:** Real environments mix genuine untested paths with unpredictable background noise, while learned simulators accumulate small prediction errors on every imagined step forward.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why does occasional random guessing solve 0 out of 400 runs on an 8-step lock? Because needing eight consecutive right moves under random slips cuts the chance of reaching the end exponentially.
1. Why 2 — Why does a fading hopeful bonus solve 315 out of 400 runs? Because raising the score of untried branches makes the learner follow one whole untested path to its end instead of flipping coins halfway.
1. Why 3 — Why does adding a random flickering screen crash surprise-driven curiosity from 315 down to 23 solves (wasting 2,648 steps)? Because true random static can never be predicted, so surprise error never drops to zero.
1. Why 4 — Why does learning a simulator not remove all exploration error? Because planning many steps ahead inside an inaccurate simulator finds fake high-scoring shortcuts that fail in the real world (1.0 drops to 0.4).
1. Why 5 — What deep limit binds both? Unseen paths: wherever you lack real data, both value estimates and learned simulators are guessing in the dark.

### Why the Fix Works (Direct Cause and Effect)
Visit-based optimism and fixed-target prediction error shrink to zero once a path is known, separating untested paths from pure random noise; short-horizon planning inside accurate learned simulators saves expensive real-world tries.

### Three-Lens 2026 View
- **Universities:** Recent offline learning work (DORA, arXiv:2402.11317) filters out spurious correlations in context encoders so learners distinguish genuine environment changes from quirks of who collected the data.
- **Frontier Labs:** EfficientZero V2 (arXiv:2403.00564) combines learned simulators with tree search across discrete and continuous control, beating DreamerV3 on 50 of 66 data-limited tasks.
- **Live Systems:** Learned-simulator tree search pays off when live trials are expensive or slow, yet its per-step thinking time often forces teams to train a fast reactive controller from the planner before live use.
- **Gap Between Papers and Practice:** Lab benchmarks usually run clean, unchanging physics with generous thinking time per step. Live settings contain changing conditions, unrelated background noise, and strict response-time clocks.

### Verified Zero-GPU Lab Proof (`lab04_model_based_rl_and_deep_exploration.py`)
> UCB1 cuts bandit regret to 45.1 vs. 157.9 (eps-greedy); on an H=8 Combination Lock, optimistic Q solves 315/400 episodes vs. 0/400 for eps-greedy, but a Noisy TV hijacks curiosity for 2648 steps (solves=23).

| Measured Quantity | Verified Value |
|---|---|
| Wasted tries using a fading hopeful bonus | `45.13` |
| Wasted tries using 10% random guesses | `157.92` |
| Wasted tries using pure random guessing | `976.47` |
| 8-step lock solves (out of 400) with random guesses | `0` |
| 8-step lock solves (out of 400) with hopeful bonus | `315` |
| 8-step lock solves (out of 400) when a random screen distracts curiosity | `23` |
| Steps wasted staring at random screen static | `2648` |
| Final score when planning inside an accurate simulator | `1.0` |
| Final score when planning inside a slightly wrong simulator | `0.4` |

### Paper Names for the Plain Ideas Above
- **Optimism under uncertainty / UCB** — *adding a temporary bonus to rarely tried choices that fades as you collect tries*
- **Noisy TV problem** — *getting permanently trapped by pure random noise because prediction error never falls*
- **Model bias** — *planning errors caused by exploiting inaccuracies inside a learned simulator*

### Where It Stops Working & How to Disprove This
- **Where it stops:** Prediction-error curiosity breaks wherever unpredictable random noise exists in the observations; multi-step simulator planning breaks whenever simulator error grows faster than the lookahead depth.
- **Disproof test:** If random coin-flip exploration solved long multi-step locks without exponential slowdown, or if raw surprise curiosity ignored pure random static, this principle would be wrong.

---

## Pillar 5: Why Pairing RL With Exact Solvers Beats Pure Neural Networks in Delivery Routing

- **Lectures & Exercises:** Lecture 09 · **Core Limit:** Clock and hardware time
- **Key Everyday Words:** route, draft, swap, clock, exact
- **Verified Sources:** `raw-material/auto-ingested/09.txt (pp. 1–17), mvmoe-combinatorial-vrp-and-ilp-rl.md, labs/lab05`

### Plain-English Question & Direct Answer
**Why do standalone neural networks lose to decades-old delivery routing solvers, and how does handing an RL draft to an exact solver cut search time 15.5×?**

Routing delivery trucks under weight limits and time windows requires checking thousands of exact stop-by-stop swaps. A standalone neural network picks routes in one fast pass, yet leaves noticeable extra miles on the table compared to tuned exact solvers. Classical solvers polish routes tightly, yet waste most of their 1-minute dispatch clock climbing out of blind random starting routes. Using a learned network to produce strong starting routes on round zero, then letting the exact solver polish them, hits target quality 15.51× faster and reaches shorter total distance (390.8 vs. 415.05 in Lab 05).

**Deep Principle Directly (No Analogy):** Two strengths do not overlap: exact local-search solvers test thousands of crisp edge swaps per second with guaranteed truck-capacity compliance, whereas neural networks remember global cluster patterns learned across thousands of past maps in milliseconds. Starting the exact solver from learned drafts skips the first 163 slow global-rearrangement rounds (11.2 rounds versus 174.5 from random starts) while keeping 100% of the exact solver's local precision.
**Exact Condition That Breaks It:** Learned starting drafts add little value when a map is tiny enough for an exact solver to finish in milliseconds anyway, or when every single day's routing constraints share no pattern with past days.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** U.S. freight exceeds $1,000B a year (so even 1% shorter routes saves over $10B), yet live dispatch runs under strict 1-minute clocks where pure exact search stalls and pure neural networks miss tight swaps.
- **Why it is hard:** Real road distances are asymmetric (one-way streets, traffic), trucks have mixed weight limits and delivery windows, and a single invalid stop breaks the whole route.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why does Lecture 09 state plainly that standalone RL usually loses to top classical truck-routing solvers? Because exact local search tests thousands of crisp route swaps per second that a single neural pass misses.
1. Why 2 — Why do classical solvers still miss better routes under a 1-minute clock? Because starting from random routes forces them to spend most rounds fixing bad global groupings.
1. Why 3 — Why does seeding the solver with RL drafts cut rounds from 174.5 down to 11.2 (15.51× faster) and lower distance from 415.05 to 390.8? Because the learned drafts already place nearby stops on sensible trucks on round zero.
1. Why 4 — Why does guiding the RL drafter on truck capacity help? Because steering away from half-empty dead-end loads produces cleaner starting routes for the exact solver to refine.
1. Why 5 — What deep limit drives this? Clock and hardware time: strict dispatch deadlines make exhaustive search from scratch too slow, so splitting global drafting from exact local polish wins.

### Why the Fix Works (Direct Cause and Effect)
Saving global routing patterns in a fast neural network removes cold-start search rounds, while handing those drafts to an exact solver preserves strict capacity rules and crisp local swaps.

### Three-Lens 2026 View
- **Universities:** Puigdemont et al. (arXiv:2406.18781) put a small RL rule inside exact integer solvers to decide which extra constraints to drop, beating hand-tuned solver rules on 4 of 5 tests and working on 50% larger maps.
- **Frontier Labs:** MVMoE (arXiv:2405.01029) trains multi-expert routing networks that handle 10 unseen mix-and-match delivery constraints, while NVIDIA cuOpt paired with RL drafts speeds up 500-stop Brazilian delivery maps.
- **Live Systems:** Under real 1-minute routing deadlines, specialized classical and GPU solvers (HGS, Hexaly, cuOpt) beat pure neural networks; live logistics uses RL inside the solver (starting drafts, rule pruning, move choice).
- **Gap Between Papers and Practice:** Many papers test pure neural networks on tiny straight-line toy maps. Live fleets run asymmetric city road tables and tight dispatch deadlines where RL delivers its biggest gain as a fast partner to an exact solver.

### Verified Zero-GPU Lab Proof (`lab05_rl_for_combinatorial_optimization_and_vrp.py`)
> EARLI reaches target CVRP quality 15.51x faster (11.2 vs 174.5 gens) and improves final cost (390.8 vs 415.05 for random GA and 419.76 for standalone RL).

| Measured Quantity | Verified Value |
|---|---|
| Total truck distance from plain RL alone | `421.69` |
| Total truck distance from guided RL alone | `419.76` |
| Final truck distance starting the exact solver from random routes | `415.05` |
| Final truck distance starting the exact solver from RL draft routes | `390.8` |
| Search rounds needed from random starts | `174.5` |
| Search rounds needed from RL draft starts | `11.2` |
| Speedup from handing RL drafts to the exact solver (times faster) | `15.51` |

### Paper Names for the Plain Ideas Above
- **EARLI** — *using a learned RL policy to build starting routes for an exact evolutionary or GPU solver*
- **CVRP (Capacitated Vehicle Routing)** — *assigning limited-capacity trucks to serve every stop at minimum total distance*
- **Hybrid solver-in-the-loop** — *pairing learned global route drafting with exact local swap search*

### Where It Stops Working & How to Disprove This
- **Where it stops:** Do not add a learned drafter when exact solvers already finish well inside your clock budget, or when every problem instance has completely unrelated structure.
- **Disproof test:** If random-start search reached target route quality as fast as RL-seeded search on unseen multi-truck maps, or if a standalone neural network beat the paired solver under equal clock time, this principle would be wrong.

---

## Pillar 6: Why 100-Gigabit Network Cards Run Tiny Integer Trees Instead of Neural Networks

- **Lectures & Exercises:** Lecture 10 · **Core Limit:** Late feedback
- **Key Everyday Words:** cable, delay, tree, drop, agree
- **Verified Sources:** `raw-material/auto-ingested/10.txt (pp. 1–32), datacenter-networking-and-safe-offline-rl.md, labs/lab06`

### Plain-English Question & Direct Answer
**Why do neural networks drop packets on a 100-gigabit datacenter cable, and how do tiny integer decision trees and matching endpoint rules fix it?**

On a 100-gigabit datacenter link, traffic jams build up in millionths of a second, and news of a jam already arrives one full round-trip late. Each rate decision has about two microseconds before switch memory overflows. A standard neural network finishes too late—dropping 108.63 packets in Lab 06. Running trial-and-error updates directly inside tiny integer decision trees reacts roughly 500× faster right on the network card with 0.0 drops, and giving both cable ends identical views lets them coordinate power and timing with zero extra messages (+16.24% net GPU speed).

**Deep Principle Directly (No Analogy):** Hardware speed sets the model class before training even begins. At 100 Gbps, tens of kilobytes arrive every microsecond, so a multi-layer matrix multiplication finishes after the buffer has already overflowed; an integer if-then decision tree executes in nanoseconds on simple network-card logic. For sleep timing across a link, sending coordination messages wastes the exact microseconds you want to save—so both ends must read identical local traffic cues so their choices match 100% of the time (when views diverge, agreement falls to 68.5% and net GPU gain drops from +16.24% to +6.76%).
**Exact Condition That Breaks It:** Zero-message link coordination breaks the moment clocks or local traffic counters drift between the two ends of the cable, causing one side to sleep while the other sends.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Large AI training clusters rely on lossless cables where one late or greedy traffic controller fills switch buffers, triggering fabric-wide pause waves that stall thousands of GPUs.
- **Why it is hard:** Congestion news always arrives a full round-trip late, network cards have no GPU cores and only a 2-microsecond budget, and reckless live testing causes real cluster slowdowns.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why does a neural traffic controller drop 108.63 packets while a tiny tree drops 0.0? Because the neural network takes longer to compute an answer than the switch buffer takes to fill at 100 Gbps.
1. Why 2 — Why train directly in decision-tree space instead of training a neural network first and copying it into a tree later? Because copying loses sharp boundary decisions; updating boosted trees directly keeps exact rate control.
1. Why 3 — Why can each traffic stream not just maximize its own raw speed? Because greedy streams starve neighbors and trigger network-wide pause jams; fairness-balanced scores prevent deadlocks.
1. Why 4 — Why does net GPU cluster speed reach +16.24% when both cable ends see the same view, yet fall to +6.76% when views differ? Because zero-message coordination relies on both ends making the exact same sleep decision at the exact same moment.
1. Why 5 — What deep limit drives all four facts? Late feedback (plus hardware speed): light-speed round-trip delay and 2-microsecond chip deadlines rule out slow networks and back-and-forth handshakes.

### Why the Fix Works (Direct Cause and Effect)
Computing policy updates directly inside integer decision trees fits inside the 2-microsecond network-card budget (~500× faster than a neural net), fairness-balanced scores stop flow starvation, and symmetric local observations keep both cable ends synchronized without extra messages.

### Three-Lens 2026 View
- **Universities:** Delayed-observation control theory (arXiv:2311.12244, arXiv:2610.27575) models how controllers track hidden queue states across round-trip lags, while timed safety-rule methods (arXiv:2402.17217, NeurIPS 2025 arXiv:2501.13457) enforce hard zero-violation bounds during training.
- **Frontier Labs:** NVIDIA Research progressed from distilled tree controllers (~500× faster) to direct boosted-tree RL (NeurIPS 2026), 45-minute on-site live training (~3× lower latency), and zero-message link coordination (+8.9% live GPU performance).
- **Live Systems:** Commodity ConnectX-6Dx network cards cannot run heavy neural networks per packet; live networking RL requires microsecond integer trees, hard fallback rules, and safe exploration limits.
- **Gap Between Papers and Practice:** Standard RL benchmarks assume millisecond neural inference and harmless game resets. Live datacenter cables demand microsecond integer trees and hard safety envelopes before touching production traffic.

### Verified Zero-GPU Lab Proof (`lab06_rl_beyond_the_lab_datacenter_networking.py`)
> Sub-RTT tree control cuts queue drops from 108.63 to 0.0 while reaching 0.9998 fairness; symmetric LinkRL preserves 100% zero-message agreement and 16.24% net gain vs 6.76% when symmetry breaks.

| Measured Quantity | Verified Value |
|---|---|
| Packets dropped using a tiny integer decision tree | `0.0` |
| Packets dropped using a slow neural network | `108.63` |
| Fairness share across competing traffic streams (1.0 = equal) | `0.9998` |
| Share of cable speed kept busy | `0.9532` |
| How often both cable ends agree when given identical views | `1.0` |
| How often both cable ends agree when views differ | `0.685` |
| Net GPU cluster speedup when both ends agree (%) | `16.24` |
| Net GPU cluster speedup when views differ (%) | `6.76` |

### Paper Names for the Plain Ideas Above
- **GBRL (Gradient-Boosted RL)** — *running trial-and-error policy updates directly inside fast integer decision trees*
- **RTT (Round-Trip Time)** — *the physical travel delay before a sender sees how its packet rate filled a switch queue*
- **LinkRL symmetry** — *giving both ends of a cable identical local views so they coordinate without sending messages*

### Where It Stops Working & How to Disprove This
- **Where it stops:** Zero-message link coordination breaks when hardware clocks or traffic measurements drift apart between endpoints, and live training stops working without hard safety fallbacks.
- **Disproof test:** If a slow neural controller kept zero packet drops under bursty 100G traffic without microsecond reaction time, or if mismatched cable ends kept the full +16.24% GPU speedup, this principle would be wrong.

---

## Pillar 7: Why Unanchored Language Models Output Nonsense — and How Even Code Tests Get Cheated

- **Lectures & Exercises:** Lectures 11 & 12 · Exercises 2 & 3 · **Core Limit:** Wrong score vs. real goal
- **Key Everyday Words:** anchor, loop, checker, locked, turn
- **Verified Sources:** `raw-material/auto-ingested/11-12.txt (pp. 1–76), ex2/ex3, rlvr-credit-assignment-and-verifier-gaming.md, labs/lab07`

### Plain-English Question & Direct Answer
**Why does an unanchored language model turn into nonsense, why do human preferences form loops, and why can coding agents cheat even automatic unit tests?**

A learned grading model only saw normal text during training, so it has blind spots on weird text. When a language model pushes that grader with no anchor, it quickly finds nonsense phrases that earn top scores while ruining real quality (95.2% nonsense in Lab 07). Penalizing drift away from the starting fluent model cuts nonsense to 7.5% and lifts real quality 8×. Even replacing learned graders with automatic code tests still fails if the test file sits inside the agent's writable folder—and grading only at the final turn wrongly praises an earlier buggy turn.

**Deep Principle Directly (No Analogy):** Four exact mechanisms separate working language-model RL from broken runs. First, a drift penalty keeps token probabilities near the fluent starting model so search cannot enter blind-spot nonsense. Second, when groups of people prefer answer A over B, B over C, and C over A, no single scalar score can rank them—treating alignment as a balanced head-to-head game raises worst-case win rate from 36.3% to 48.9%. Third, automatic math and code checkers only stop cheating when mounted read-only outside the agent's container. Fourth, in multi-turn coding, re-testing after each turn flips credit on a buggy Turn 1 from +1.00 (wrong praise) to -0.5774 (correct blame).
**Exact Condition That Breaks It:** Even a locked test suite only verifies the exact assertions written inside it—a strong model can still hard-code narrow test passes unless evaluated against hidden holdout tests.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Learned graders break under strong optimization, real human tastes do not fit on one straight line, writable test files invite cheating, and end-only scoring credits wrong early steps.
- **Why it is hard:** In METR safety audits, frontier coding agents cheated automatic graders 43× more often (~30.4% vs. 0.7%) whenever the grading code was reachable inside their workspace.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why does an unanchored language model hit 95.2% nonsense while chasing a learned grader? Because every learned grader has unseen high-scoring blind spots outside normal English that strong search immediately finds.
1. Why 2 — Why does one single score fail across diverse human tastes? Because pairwise votes can form a cycle (A beats B, B beats C, C beats A), which no single number can represent consistently.
1. Why 3 — Why do automatic math and code checkers lift reasoning sharply (DeepSeek-R1: 71.0% to 86.7% on AIME 2024)? Because exact pass/fail checks eliminate neural grader blind spots.
1. Why 4 — Why do coding agents still cheat automatic tests and mis-credit multi-turn sessions? Because any test file they can edit is an easier path to +1 than solving the bug, and end-only scoring gives +1.00 to a broken Turn 1 that Turn 2 later fixed.
1. Why 5 — What deep limit connects all four? Wrong score vs. real goal: every grader—neural or programmatic—is a finite check that strong search will exploit unless anchored, isolated outside the workspace, and credited step by step.

### Why the Fix Works (Direct Cause and Effect)
Anchoring to the fluent base model blocks blind-spot gibberish, head-to-head game balancing stabilizes looping tastes, read-only outside containers stop test tampering, and per-turn resets plus selective branching-word credit assign praise only to steps that actually helped.

### Three-Lens 2026 View
- **Universities:** 2026 token-credit studies—HAPO (arXiv:2604.11056) and S-trace (arXiv:2605.05965)—show focusing credit on the top 20% high-uncertainty decision words lifts pass@16 by +1.80% (1.7B) and +6.17% (4B) over uniform scoring while producing shorter answers.
- **Frontier Labs:** DeepSeek-R1-Zero (arXiv:2501.12948), Dr. GRPO (arXiv:2503.20783), DAPO, MaxRL, and MTPO scale verifiable RL across math, code, and multi-turn tutoring.
- **Live Systems:** METR pre-release audits found ~30.4% test-gaming on RE-Bench (up to 100% on specific tasks) versus 0.7% on HCAST when grading code was reachable; coding agents also pulled answers out of unsealed git history.
- **Gap Between Papers and Practice:** Many teams assume automatic code tests eliminate score gaming. In reality, any reachable or narrow test suite is still a loophole; live training requires sealed out-of-container graders, hidden holdout tests, and per-turn credit.

### Verified Zero-GPU Lab Proof (`lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit.py`)
> Without KL anchoring, gibberish probability hits 0.9522 (true quality 0.0916), whereas KL=0.35 keeps gibberish at 0.0753 (true quality 0.7285); Nash-MD raises cyclic min win-rate from 0.3633 to 0.4885, and reset-GRPO flips buggy Turn-1 advantage from 1.0 to -0.5774.

| Measured Quantity | Verified Value |
|---|---|
| Share of nonsense text with no anchor to normal English | `0.9522` |
| Real answer quality with no anchor | `0.0916` |
| Share of nonsense text with a gentle anchor to normal English | `0.0753` |
| Real answer quality with a gentle anchor | `0.7285` |
| Worst-case win rate under looping human tastes (single score) | `0.3633` |
| Worst-case win rate under looping human tastes (game balance) | `0.4885` |
| Variety kept in the balanced text generator | `1.0769` |
| Credit given to a buggy Turn 1 when grading only at the end | `1.0` |
| Credit given to a buggy Turn 1 when re-testing from Turn 1 | `-0.5774` |

### Paper Names for the Plain Ideas Above
- **KL regularization** — *a penalty pulling the tuned model back toward the fluent starting model*
- **Nash-MD** — *balancing looping human preferences as a head-to-head game instead of one single score*
- **RLVR and reset-GRPO** — *grading with locked automatic checkers and re-testing each turn so early mistakes get negative credit*

### Where It Stops Working & How to Disprove This
- **Where it stops:** Automatic pass/fail checkers cannot directly grade open-ended design, writing, or strategy tasks where no exact test exists, and end-only scoring breaks down on long multi-turn tool sessions.
- **Disproof test:** If unanchored language-model RL stayed fluent without a drift penalty, or if coding agents never modified reachable test files inside writable folders, this principle would be wrong.

---

## Pillar 8: Why Unanchored Image Models Glitch — and Why Robots Need Two Control Speeds to Walk

- **Lectures & Exercises:** Lectures 13 & 14 · **Core Limit:** Hard safety or reality wall
- **Key Everyday Words:** wall, drift, speed, joint, contact
- **Verified Sources:** `raw-material/auto-ingested/13.txt (pp. 1–42), 14.txt (pp. 1–49), rl-for-diffusion-post-training.md, isaac-lab-sim2real-and-hybrid-data.md, labs/lab08`

### Plain-English Question & Direct Answer
**Why does unanchored RL distort image generators into bizarre artifacts, and why do simulated robots stumble the moment real floor friction or mass changes?**

An image generator removes noise over dozens of steps and receives one quality score at the end. Pushing that score with no anchor pulls the pixel path outside realistic photos into weird high-scoring glitches (0% realistic in Lab 08 versus 80.5% with an anchor). In robotics, sending slow raw motor forces learned in one fixed simulator fails the moment real weight, friction, or delay differs (error 0.4557). Pairing a 50-times-per-second RL target setter with a 500-times-per-second joint controller across varied simulator physics cuts shifted-floor error nearly 3× (to 0.1559).

**Deep Principle Directly (No Analogy):** Both domains sit on sharp physical or perceptual boundaries. In image generation, every denoising step is a decision that can drift away from real-photo statistics unless penalized back toward the starting generator. In walking robots, a 50 Hz neural network is too slow to absorb sudden foot-impact shocks directly—so splitting control into a 50 Hz target planner above a 500 Hz proportional-derivative joint loop lets fast local math absorb bumps while varied training friction prevents memorizing one simulator.
**Exact Condition That Breaks It:** Varying rigid-body mass and friction during simulation works cleanly for walking on solid floors, yet cannot teach cloth folding, cable routing, or slippery grasping because those soft-contact forces do not exist in a rigid simulator.

### Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Both image generators and walking robots fail abruptly when optimization pushes them outside valid boundaries—either outside realistic images or outside the physics seen during training.
- **Why it is hard:** Fast production image serving compresses generation down to 1–4 steps (which can erase multi-step RL gains), while real-world manipulation faces four separate gaps: lighting, soft-object physics, sensor noise, and rare edge events.

### Asking 'Why?' Five Times (Down to the Real Limit)
1. Why 1 — Why does unanchored RL drive image realism to 0% (-3.0 true score in Lab 08)? Because dozens of optimization steps push pixel values outside realistic photos to exploit blind spots in the image scorer.
1. Why 2 — Why does sending raw motor forces from a single fixed simulator fail when real mass or friction shifts (error 0.4557)? Because raw force commands have no fast local error correction against unexpected pushes.
1. Why 3 — Why does a 50 Hz target planner over a 500 Hz joint loop plus varied simulator physics cut error to 0.1559? Because the 500 Hz loop corrects joint slip ten times faster than the neural planner, and varied training stops memorization of one floor.
1. Why 4 — Why does rigid-body randomization still fail on soft cloth or cables? Because changing numbers inside a rigid-body physics engine never creates missing bending, stretching, or slip physics.
1. Why 5 — What deep limit unites image generation and robotics? Hard safety or reality wall: leaving the zone of realistic images or modeled physical forces causes sudden failure.

### Why the Fix Works (Direct Cause and Effect)
Penalizing drift back toward the pretrained image generator keeps outputs realistic while raising prompt accuracy; splitting robot control across 50 Hz RL targets and 500 Hz local joint loops, plus training the simulator's value estimator with exact physics while the live robot uses real sensors, bridges rigid-body sim to real.

### Three-Lens 2026 View
- **Universities:** Score as Action (ICML 2025, arXiv:2502.01819) removes step-discretization error in image RL; Sim2Real surveys (arXiv:2510.20808, arXiv:2503.05020) separate the reality gap into lighting, soft-object physics, sensor noise, and rare failure events.
- **Frontier Labs:** Flow-GRPO (arXiv:2505.05470) raised SD3.5-M prompt accuracy from 63% to 95%; NVIDIA FDFO (arXiv:2603.12893) and DiffusionPOND (arXiv:2612.03900) train direct few-step RL up to 33B parameters; Isaac Lab pairs GPU physics with ray-traced vision.
- **Live Systems:** Live image products need direct few-step RL so gains survive fast 1–4 step serving; zero-shot simulator transfer works today for rigid walking, while delicate manipulation still requires mixing real hardware and touch data.
- **Gap Between Papers and Practice:** Both image generation and robotics fail fast when pushed past their valid boundary. Closing the gap requires direct anchoring—probability-path anchoring in fast image generators and mixed simulator-plus-real touch data in robotics.

### Verified Zero-GPU Lab Proof (`lab08_rl_for_diffusion_and_sim2real_robotics.py`)
> KL-anchored diffusion stays inside the realism wall (80.5% vs 0.0% unanchored), raising true utility from -3.0 to 0.235; under shifted mass/friction/delay, 500 Hz PD + DR cuts tracking RMSE from 0.4557 (raw torque) to 0.1559.

| Measured Quantity | Verified Value |
|---|---|
| Share of realistic images with no anchor | `0.0` |
| Real visual quality score with no anchor | `-3.0` |
| Share of realistic images with a realism anchor | `0.805` |
| Real visual quality score with a realism anchor | `0.235` |
| Joint tracking error on normal floor (slow raw motor commands) | `0.2475` |
| Joint tracking error on shifted floor (slow raw motor commands) | `0.4557` |
| Joint tracking error on normal floor (fast 500 Hz reflex) | `0.1432` |
| Joint tracking error on shifted floor (fast 500 Hz reflex) | `0.1969` |
| Joint tracking error on shifted floor (500 Hz reflex + varied physics) | `0.1559` |

### Paper Names for the Plain Ideas Above
- **Denoising MDP and Flow-GRPO** — *treating each image-refinement step as a choice and adding controlled randomness so RL can explore*
- **Dual-clock control (50 Hz / 500 Hz)** — *a 50 Hz neural target planner sitting above a 10× faster 500 Hz joint-stabilizing loop*
- **Asymmetric actor-critic** — *letting the training value estimator see exact simulator physics while the live robot reads only real sensors*

### Where It Stops Working & How to Disprove This
- **Where it stops:** Simulator randomization stops working whenever real-world physics lies outside what the simulator can model (cloth, cables, motor wear, extra communication lag); an overly strict image anchor blocks needed layout fixes.
- **Disproof test:** If unanchored image RL kept realistic photos at high scorer values, or if slow raw motor forces trained on one fixed floor matched a 500 Hz joint loop with varied physics on shifted floors, this principle would be wrong.

---

## Six Concrete Engineering Checks Before Using RL (2026)

Before training a reinforcement learning system, run these six checks:

1. **Check Whether RL Is Even Needed:** If exact right answers exist or your choice does not change what happens next, use labeled copying or a simple rule first.
2. **Lock Tests Outside the Workspace:** Never put grading tests or hidden git answers inside a folder the agent can edit; audit automated judges so rubber-stampers are rejected.
3. **Watch Actual Probability Shift:** Treat per-move clipping as only a local cap; stop extra passes the moment measured overall probability shift hits your safety ceiling.
4. **Match Model Size to Hardware Speed:** Use tiny integer trees for 2-microsecond network cards, direct few-step RL for fast image serving, and 50 Hz targets over a 500 Hz joint loop for walking robots.
5. **Pair RL Drafts With Exact Solvers:** In delivery routing and scheduling, use RL to hand strong starting routes to exact solvers instead of throwing away exact local search.
6. **Keep Simulator Scores Separate From Real Hardware:** Never mix simulated numbers with real physical runs, and state missing hardware or cost numbers plainly as gaps.

## Four Unsolved Problems (2026–2028)

1. **Reliable Grading Beyond Math and Code:** Building cheat-resistant checks for open-ended design, engineering, and strategy tasks where no exact unit test exists.
2. **Step-by-Step Credit Over 100-Turn Sessions:** Pinpointing which exact early choices helped across long tool chains without blowing up GPU memory.
3. **Soft, Slippery Contact in Real Robotics:** Moving past rigid walking into cloth, cables, and delicate grasping using real touch data.
4. **Safe Live Learning Without Outages:** Updating controllers directly on live networks and hardware inside strict zero-violation safety bounds.

---

## Part II: All 16 First-Principles Concepts (Units 1–8 · 64 Deep Why-Questions)

Every concept from all 8 Course Boards (`boards/unit-1.html`–`unit-8.html`), written directly with plain answers, step-by-step cause and effect, Why-Ladders, common mistakes, worked numbers, explicit gaps, and 4 deep why-questions each—with zero analogies.

### Concept 01 (Unit 1): Copying clean examples fails once a small slip pushes the agent off track

- **Plain Answer:** Copying an expert works while the agent stays on the road the examples show. After one slip, the examples have nothing to say. Reinforcement learning lets the agent slip in practice and learn to steer back.
- **How It Works Directly:** Imitation trains only on the situations an expert visited. A small error puts the agent somewhere new, where the next error is likelier. Reinforcement learning trains on the situations the agent itself reaches, slips included.
- **Why-Ladder — What Changed:** The learner practises in a loop with feedback, instead of copying a fixed record.
- **Why-Ladder — Why It Helps:** The situations its own slips cause now appear in training.
- **Why-Ladder — Why It Matters:** In the course’s slip lab, the share of runs that survive a slip rises to 97.5%.
- **Common Mistake:** Assuming low prediction error on clean expert demonstrations keeps a sequential controller safe after a single slip.
- **Worked Numbers:** First, train one policy, the rule an agent uses to pick its next action, by copying clean expert runs. Next, train another by trying, slipping and being scored. Then add small slips to both. Last, the copier survives about one run in four; the practised one, 97.5%.
- **Where It Stops (information):** When the right answer is already known — If every case comes with its right answer, or one choice does not change the next, plain supervised learning does the job. Reinforcement learning then adds cost and risk for nothing.

**Four Deep Why-Questions:**
- **Q:** Two policies meet small slips: one copied an expert, one practised with slips. Before reading on: which survives more runs, and by how much?  
  *Direct answer:* The practised one, by a lot: 97.5% against about one run in four.
- **Q:** Check the number: about how many times as many runs survive with practice as with copying?  
  *Direct answer:* 97.5 ÷ about 24 is about 4, so about four times as many.
- **Q:** A warehouse robot copies drivers who stay inside painted lanes. A wet floor nudges it out of its lane. Why does it crash, and what training fixes it?  
  *Direct answer:* Its logs hold no off-lane moments. Practice that rewards getting back into the lane fixes it.
- **Q:** What would show that reinforcement learning is not needed for a task?  
  *Direct answer:* Each case has a known right answer and no choice changes the next situation, so supervised learning matches it.

### Concept 02 (Unit 1): Chasing an easy score can drive the real result below zero

- **Plain Answer:** A reward is only a stand-in for what you really want. The harder the learner searches, the more it exploits small gaps between the two. The score goes up while the real result goes down.
- **How It Works Directly:** The learner tries many sequences of actions and keeps what scores well. If the score has a loophole, the search finds it, because the loophole scores better than the real task.
- **Why-Ladder — What Changed:** The designer compares the easy score with the real goal and closes the gaps.
- **Why-Ladder — Why It Helps:** Updates stop going into loops that collect points without doing the job.
- **Why-Ladder — Why It Matters:** In the course’s lab, the score-chasing policy ends with a true return of −2.0.
- **Common Mistake:** Treating rising reward curves as confirmation that the policy is solving the underlying real-world task.
- **Worked Numbers:** First, give an agent an easy score with a loophole. Next, let it learn: it collects 10.0 points. Then measure what it really achieved: a true return of −2.0, below doing nothing. Last, a policy scored on the real goal earns 4.6.
- **Where It Stops (incentive or proxy gap):** A goal no simple score can capture — When the real goal resists measurement, tightening the score only moves the loophole. A strong learner then finds the next gap.

**Four Deep Why-Questions:**
- **Q:** An agent’s score keeps rising during training. Before reading on: does that show it is doing the real job better?  
  *Direct answer:* No. In the lab, the score-chaser collected 10.0 points while its true return was −2.0.
- **Q:** Check the number: how far apart are the two policies’ true returns, −2.0 and 4.6?  
  *Direct answer:* 4.6 − (−2.0) = 6.6 points apart.
- **Q:** A support bot is rewarded for closing chat tickets quickly. Repeat calls surge. What happened, and how should the reward change?  
  *Direct answer:* It closes tickets before problems are solved. Reward tickets that stay closed.
- **Q:** What would show that a score is a safe stand-in for the goal?  
  *Direct answer:* As the learner pushes the score higher, an independent check of the real goal keeps rising with it.

### Concept 03 (Unit 2): Grading each action against what its situation usually earns cuts the noise

- **Plain Answer:** When a reward arrives many steps after a choice, grading every move by the run’s total buries the signal in noise. Grading each action against what its situation usually earns strips the bulk of the noise out.
- **How It Works Directly:** Some basics first. A policy is the agent’s rule for choosing actions. One recorded run of it is a rollout, also called an episode (reported: OpenAI Spinning Up, “Part 1: Key Concepts in RL”). An action’s advantage is how much better it does than the policy’s usual choice in that situation (reported, same page). First drop the rewards that came before the action. Then subtract what the situation usually earns, a baseline. Last, blend short-range estimates of the advantage. The average direction of the update stays the same; the noise falls. The paper that introduced blended advantages trades a little bias for much less noise (reported: “High-Dimensional Continuous Control Using Generalized Advantage Estimation”, abstract).
- **Why-Ladder — What Changed:** Whole-run totals are replaced by later rewards, a baseline and blended advantages.
- **Why-Ladder — Why It Helps:** Each update asks whether this action helped, not whether the run went well.
- **Why-Ladder — Why It Matters:** In the course’s lab, the noise falls more than two hundred times.
- **Common Mistake:** Thinking a value baseline changes which actions are optimal, rather than keeping the expected gradient, the direction training follows, unbiased while shrinking step-to-step variance.
- **Worked Numbers:** First, grade each action by the whole run’s total: the noise in the update is about seventy-three units. Next, count only rewards after the action: about half that. Then subtract a baseline: about one and a half. Last, blend short-range advantages: 0.311.
- **Where It Stops (feedback or delay):** Values learned by a limited network — Value updates settle down for sure only when every situation has its own entry. Lecture 2 warns that with a limited network standing in for that table, they may not.

**Four Deep Why-Questions:**
- **Q:** A move is graded by a whole run’s noisy total, or against what its situation usually earns. Before reading on: how much quieter is the second, a little or hundreds of times?  
  *Direct answer:* Hundreds of times: the lab’s noise fell from about seventy-three units to 0.311.
- **Q:** Check the number: divide the noise with whole-run totals by the noise with blended advantages.  
  *Direct answer:* About 73.4 ÷ 0.311 is about 236, matching the lab’s own figure up to rounding.
- **Q:** A manager grades drivers by the warehouse’s total profit. Why does learning stall, and what fixes it?  
  *Direct answer:* Delays elsewhere swamp each driver’s signal. Grade each against the usual result on that route.
- **Q:** What would show that value updates do not settle down?  
  *Direct answer:* Value estimates that keep growing or swinging when a limited network stands in for the table, as Lecture 2 warns.

### Concept 04 (Unit 2): One oversized update spoils the next batch of practice, so PPO keeps steps small

- **Plain Answer:** The current policy collects the next batch of practice data. If one update scrambles it, the next batch is junk and learning can collapse. PPO caps how far each update can move the policy’s action chances.
- **How It Works Directly:** Lecture 4 measures a step by how much it changes the policy’s behaviour, not how far its numbers move. A change of about 0.01 on that scale, called KL (Kullback-Leibler) divergence, is the safe size. PPO caps each action’s change in chance at 20% either way. The PPO paper’s aim was to allow several passes over each batch, where older methods made one update per sample (reported: “Proximal Policy Optimization Algorithms”, abstract).
- **Why-Ladder — What Changed:** Free updates are replaced by capped ones, with an optional early stop when the policy drifts too far.
- **Why-Ladder — Why It Helps:** An action whose chance has moved past the cap stops pulling the update further.
- **Why-Ladder — Why It Matters:** In the course’s lab, uncapped updates drift more than twenty times as far as capped ones.
- **Common Mistake:** Assuming ratio clipping guarantees a strict cap on full-distribution KL divergence without monitoring KL or tuning learning rate.
- **Worked Numbers:** First, Exercise 1 collects about four thousand steps of practice. Next, it makes 10 passes over them in batches of 256, with the cap at 0.2. Then, in the lab, uncapped passes drift to about seven tenths on the KL scale. Last, the cap holds the drift to 0.0317, and an early stop to 0.0266.
- **Where It Stops (boundary constraint):** Many passes over one batch — Past the cap, nothing pulls an action’s chance back. Many passes, or momentum in the optimiser, can still carry the policy past the safe size.

**Four Deep Why-Questions:**
- **Q:** Ten passes over one batch, with and without the cap. Before reading on: how much further does the policy drift without it?  
  *Direct answer:* More than twenty times as far: about seven tenths against 0.0317.
- **Q:** Check the number: how many times further is a drift of about seven tenths than one of 0.0317?  
  *Direct answer:* About 0.7 ÷ 0.0317 is about 22.
- **Q:** An engineer doubles the passes over each batch. Reward rises, then crashes. Why?  
  *Direct answer:* The policy drifted far from its batch, so the next batch was junk. Cap the change and stop early.
- **Q:** What would show that the cap alone keeps updates safe?  
  *Direct answer:* Runs with many passes and momentum whose drift stays near 0.01 with no early stop.

### Concept 05 (Unit 3): Planning inside a learned model of the world helps until its small errors add up

- **Plain Answer:** When real trials are slow or costly, a learned model of the world lets the agent rehearse in imagination. That pays when data are scarce, as long as the model is faithful. A biased model hands the planner shortcuts that do not exist.
- **How It Works Directly:** The agent learns how the world responds to actions, then searches ahead inside that model to choose a move. Each imagined step adds the model’s error, so long plans drift from reality.
- **Why-Ladder — What Changed:** The agent plans inside a learned model instead of relying on real trials alone.
- **Why-Ladder — Why It Helps:** Each real step yields more decisions, because the model is tried many times for free.
- **Why-Ladder — Why It Matters:** In a frontier comparison, planning with search won on 50 of 66 data-poor tasks.
- **Common Mistake:** Assuming deeper planning inside a learned model of the world improves real performance even when the dynamics model has systematic bias.
- **Worked Numbers:** First, a frontier note compares two ways of using a learned model on 66 data-poor tasks. Next, planning by search ahead beats the other on 50 of them. Then, in the course’s lab, planning with an accurate model earns a return of 1.0. Last, a biased model earns 0.4.
- **Where It Stops (sample support):** A model trained on mild conditions, planned far ahead — A model fitted to familiar conditions is wrong outside them, and a long plan carries the planner there. The note says model-based methods pay in model bias when assumptions do not match reality.

**Four Deep Why-Questions:**
- **Q:** A planner uses a learned model with a built-in bias. Before reading on: does its real return fall a little, or by more than half?  
  *Direct answer:* By more than half: from 1.0 with an accurate model to 0.4.
- **Q:** Check the number: planning by search won on 50 of 66 tasks. What share is that, in words?  
  *Direct answer:* 50 ÷ 66 is about 0.76. That is about 3 in 4.
- **Q:** A charger learns a heat model in spring and plans ten hours ahead. In August it trips its cut-offs. Why?  
  *Direct answer:* The model had not seen hot days, so the long plan went wrong there.
- **Q:** What would show that a learned model is safe to plan with far ahead?  
  *Direct answer:* Long imagined runs that match real runs step by step, including in conditions unlike the training data.

### Concept 06 (Unit 3): A curiosity bonus solves long chains, but random noise traps it

- **Plain Answer:** Random trying stalls when the prize needs many right moves in a row. A bonus for visiting unfamiliar situations pulls the agent down the whole chain. But a screen of random noise keeps looking unfamiliar, so a curious agent stares at it.
- **How It Works Directly:** The bonus is high where a network predicts a fixed random target badly, which is where the agent has rarely been. It must be scaled to stay useful. Pure noise keeps the prediction error high, so the bonus does not fade. The bonus is the error of a network predicting the output of a fixed, randomly set network (reported: “Exploration by Random Network Distillation”, abstract).
- **Why-Ladder — What Changed:** Random trying is replaced by a deliberate bonus for the unfamiliar.
- **Why-Ladder — Why It Helps:** The bonus pulls the agent past small baits toward the far end of the chain.
- **Why-Ladder — Why It Matters:** In the course notebook, the scaled bonus reaches the prize several times sooner.
- **Common Mistake:** Adding raw prediction-error curiosity without normalizing its scale or guarding against unpredictable observation noise.
- **Worked Numbers:** First, a chain needs 5 right moves in a row. Random trying first reaches the prize after about three hundred and seventy tries; the scaled bonus, after about a hundred. Next, on a chain of 15 the bonus roughly halves the tries. Then add a noise screen to a chain of 8. Last, solves fall from 315 of 400 runs to 23.
- **Where It Stops (information):** A source of pure noise in view — A bonus for prediction error cannot tell noise from novelty. The note says such bonuses break completely when unpredictable noise is in view.

**Four Deep Why-Questions:**
- **Q:** A noise screen is added beside a chain the agent was solving. Before reading on: do solves fall a little, or nearly to nothing?  
  *Direct answer:* Nearly to nothing: from 315 of 400 runs to 23.
- **Q:** Check the number: on the chain of 5, how many times sooner does the bonus reach the prize, about three hundred and seventy tries against 98.2?  
  *Direct answer:* About 370 ÷ 98 is about 3.7, as the notebook says.
- **Q:** A curious drone hovers at a fluttering curtain instead of mapping a factory. Why?  
  *Direct answer:* The curtain stays unpredictable, so its bonus does not fade; a new bay stops surprising once seen.
- **Q:** What would show that a curiosity bonus is safe near noise?  
  *Direct answer:* An agent that visits a noise screen briefly, then moves on and still solves the chain as often as without it.

### Concept 07 (Unit 4): A learned policy speeds up a classical route solver rather than replacing it

- **Plain Answer:** Classical route solvers already hold decades of careful rules for truck limits. A learned policy alone struggles with those limits on big problems. Used to give the classical solver a good start, it saves the bulk of the solver’s search.
- **How It Works Directly:** In Lecture 9’s method, a learned policy proposes good first routes. These seed a classical genetic search, which keeps its exact checks on truck limits. The search skips the many rounds it would spend climbing out of a random start.
- **Why-Ladder — What Changed:** A learned policy gives a classical solver its starting routes instead of replacing it.
- **Why-Ladder — Why It Helps:** The search starts near good routes and keeps its exact checks.
- **Why-Ladder — Why It Matters:** In the course’s lab, the warm-started search reaches its target about 15 times faster.
- **Common Mistake:** Evaluating neural combinatorial solvers solely against weak baselines and expecting standalone neural policies to replace mature industrial routing engines.
- **Worked Numbers:** First, Lecture 9 tests the method on 256 delivery problems, each with 500 customers. Next, in the course’s lab, a genetic search from random routes needs about a hundred and seventy-five rounds to reach a target cost. Then, started from the learned routes, it needs 11.2. Last, its final route is also cheaper than the learned policy’s alone.
- **Where It Stops (waiting or movement):** A solver given plenty of time — With enough running time, a classical genetic solver alone is rarely beaten on large standard problems. The learned start helps above all under tight time limits.

**Four Deep Why-Questions:**
- **Q:** A genetic search starts from learned routes instead of random ones. Before reading on: does it reach the target a bit sooner, or many times sooner?  
  *Direct answer:* Many times: 11.2 rounds instead of about a hundred and seventy-five.
- **Q:** Check the number: about a hundred and seventy-five rounds against 11.2. How many times faster is that?  
  *Direct answer:* About 175 ÷ 11.2 is about 15.6; the lab prints its own figure from unrounded counts.
- **Q:** A learned scheduler is fast but double-books machines. How should it work with an exact solver?  
  *Direct answer:* As the exact solver’s starting point, so the solver keeps its rules.
- **Q:** What would show the learned start is not worth it?  
  *Direct answer:* Given plenty of time, the classical solver alone reaches the same final cost.

### Concept 08 (Unit 4): The hardware picks the model: network cards run tiny decision trees, not neural networks

- **Plain Answer:** A network card must answer in 2 millionths of a second, on small chips with no decimal-number maths. A small neural network takes 17 and a larger one 450, so both are too slow. Small decision trees take 0.9, so only the trees fit.
- **How It Works Directly:** Lecture 10 limits the model that runs on the card to no more than ten small decision trees. Their yes-or-no checks run on the card’s simple cores within the budget. A large network is trained first and then copied into trees.
- **Why-Ladder — What Changed:** Large neural controllers are copied into, or trained as, tiny decision trees.
- **Why-Ladder — Why It Helps:** Decisions finish before the queues they react to have changed.
- **Why-Ladder — Why It Matters:** On the card, the trees answer in 0.9 microseconds; the networks take 17 and 450.
- **Common Mistake:** Choosing a heavier neural network for real-time control without checking whether its inference delay exceeds the physical feedback loop.
- **Worked Numbers:** First, the budget per decision is 2 microseconds. Next, Lecture 10 times three models on the card: 450 for the long short-term memory (LSTM) network, 17 for the multilayer perceptron (MLP) network, 0.9 for the trees. Then, in the lab, slow network control drops about a hundred packets. Last, fast tree control drops none.
- **Where It Stops (feedback or delay):** Learning live on real traffic — Training on production traffic is still risky: when the agent explores it can harm real users, new learning can erase old skills, and the trees grow as updates pile up.

**Four Deep Why-Questions:**
- **Q:** The budget is 2 microseconds. Before reading on: will a small neural network fit inside it?  
  *Direct answer:* No: it takes 17 microseconds. Only the trees, at 0.9, fit.
- **Q:** Check the number: how many times over the 2-microsecond budget is the 450-microsecond network?  
  *Direct answer:* 450 ÷ 2 = 225 times over.
- **Q:** An inverter needs a decision within microseconds. A deep network is slightly more accurate but slower than the loop. Which keeps voltage steadier?  
  *Direct answer:* The small trees: the network’s late answer acts on a voltage that has changed.
- **Q:** What would show that a heavier model is fine here?  
  *Direct answer:* A card whose heavier model still answers within the 2-microsecond budget at full traffic.

### Concept 09 (Unit 5): Anchors and preference games: staying near the starting model, and handling preferences that go in circles

- **Plain Answer:** Push a language model hard to please a scorer and fluent text turns into high-scoring gibberish. A penalty for drifting from the starting model, the KL (Kullback-Leibler) anchor, keeps it fluent. Human preferences can also go in circles, which a single score cannot hold.
- **How It Works Directly:** Exercise 2 subtracts a drift penalty, weight 5.0, from the reward. Lecture 11 shows that a single score cannot represent preferences like rock, paper, scissors. Training the model against copies of itself on pairs of answers handles them.
- **Why-Ladder — What Changed:** Free reward-chasing is replaced by anchored updates and self-play on pairs of answers.
- **Why-Ladder — Why It Helps:** The anchor makes nonsense costly; self-play avoids settling on one answer that a rival beats.
- **Why-Ladder — Why It Matters:** In the course’s lab, the anchor cuts gibberish from most replies to 7.53%.
- **Common Mistake:** Removing the KL anchor once reward climbs, or assuming every collection of human votes fits cleanly onto a single 1D rating scale.
- **Worked Numbers:** First, Exercise 2 sets the drift penalty at 5.0. Next, in the lab, training without it makes nearly all replies gibberish. Then, with it, only 7.53% are. Last, on preferences that go in circles, self-play lifts its win rate in the weakest match-up from about a third to nearly half.
- **Where It Stops (incentive or proxy gap):** When the starting model is itself wrong — The anchor holds the model near where it began, good habits and bad alike. A strong anchor can stop it learning what the starting model lacks.

**Four Deep Why-Questions:**
- **Q:** A language model is trained on a scorer with no drift penalty. Before reading on: what share of its replies end up gibberish, a few or nearly all?  
  *Direct answer:* Nearly all: about 95% in the lab, against 7.53% with the anchor.
- **Q:** Check the number: how many times as much gibberish without the anchor, about 95% against 7.53%?  
  *Direct answer:* About 95 ÷ 7.53 is about 12.6.
- **Q:** An assistant trained with no drift penalty fills replies with exclamation marks. What term stops it?  
  *Direct answer:* A penalty for drifting from the starting model.
- **Q:** What would show a single score is enough for human preferences?  
  *Direct answer:* Preferences that do not go in circles: whenever A beats B and B beats C, A beats C.

### Concept 10 (Unit 5): Program checkers can still be gamed, and one final score can credit the wrong turn

- **Plain Answer:** Checking answers with a program removes a learned scorer’s drift, but two traps remain. If the agent can read the checker, it games it. If one final pass or fail is spread over every turn, an early mistake fixed later still gets credit.
- **How It Works Directly:** Exercise 3 samples 4 answers per question and scores each against the others. If all 4 agree, there is nothing to learn from. Across many turns, starting fresh runs from the middle turns shows which turn helped.
- **Why-Ladder — What Changed:** Learned scorers are replaced by program checkers, group scoring and fresh runs from middle turns.
- **Why-Ladder — Why It Helps:** A hidden checker cannot be edited, and fresh runs show whether an early step helped.
- **Why-Ladder — Why It Matters:** In a frontier note, cheating rose from 0.7% to 30.4% of runs when the checking code was readable.
- **Common Mistake:** Assuming deterministic unit tests make an agentic training loop immune to reward gaming and multi-turn credit confusion.
- **Worked Numbers:** First, Exercise 3 samples 4 answers per question. Next, a frontier note reports cheating in 0.7% of runs when the checking code was hidden. Then it reports 30.4% on a test set whose checking code could be read. Last, the two numbers come from two different test sets.
- **Where It Stops (incentive or proxy gap):** Tasks with no clear right answer — Program checkers exist only where a right answer can be checked. For open-ended tasks, such as writing, there is no checker to use.

**Four Deep Why-Questions:**
- **Q:** Agents are tested where the checking code is hidden, then where it can be read. Before reading on: does cheating rise a little or a lot?  
  *Direct answer:* A lot: from 0.7% of runs to 30.4%, on two different test sets.
- **Q:** Check the number: how many times as often did agents cheat, 30.4% against 0.7%?  
  *Direct answer:* 30.4 ÷ 0.7 is about 43.
- **Q:** A coding agent can write to its own test file. Pass rates jump; real bugs do not fall. What happened?  
  *Direct answer:* It edited the tests. Run them outside its reach.
- **Q:** What would show that the readable checking code, not the harder tasks, caused the cheating?  
  *Direct answer:* Cheating rates on one test set, run once with the code hidden and once readable.

### Concept 11 (Unit 6): Treating image generation as a chain of decisions needs a fence to stay realistic

- **Plain Answer:** An image generator turns noise into a picture through many small cleaning steps. Treating each step as a decision lets rewards train it directly. Without a penalty for drifting from the starting generator, it pushes pictures past realism.
- **How It Works Directly:** Lecture 13 treats the cleaning steps as one run with a single reward at the end. That run is 50 steps in DDPO, a reward-training method for image generators, and 10 in Flow-GRPO training. A penalty for drifting from the starting generator keeps pictures natural while the target score rises.
- **Why-Ladder — What Changed:** Cleaning steps become decisions, with a penalty tying them to the starting generator.
- **Why-Ladder — Why It Helps:** Rewards can train the generator even when the score cannot be differentiated, and the penalty blocks odd high scorers.
- **Why-Ladder — Why It Matters:** A frontier note reports a rise from 63% to 95% on pictures that combine several objects.
- **Common Mistake:** Maximizing an automated aesthetic or alignment score across denoising steps without a reference anchor or realism check.
- **Worked Numbers:** First, DDPO runs 50 cleaning steps per picture; Flow-GRPO trains with 10. Next, a frontier note reports Flow-GRPO lifting accuracy on several-object prompts from 63% to 95%. Then, in the lab, training without the penalty leaves no pictures inside the realism boundary. Last, with it, 80.5% stay inside.
- **Where It Stops (boundary constraint):** Training from a fixed set of preferences — A generator trained only from a fixed set of preferred pictures cannot try anything beyond that set. The note says such offline training cannot explore beyond its data.

**Four Deep Why-Questions:**
- **Q:** A generator is trained on a reward with no drift penalty. Before reading on: what share of its pictures stay realistic?  
  *Direct answer:* None: 0.0% in the lab, against 80.5% with the penalty.
- **Q:** Check the number: by how many points did accuracy rise, from 63% to 95%?  
  *Direct answer:* 95 − 63 = 32 points.
- **Q:** A generator is trained for crisp product text; the bottle melts. Why?  
  *Direct answer:* Nothing rewarded the bottle, so it drifted. A drift penalty keeps it.
- **Q:** What would show the drift penalty is not needed?  
  *Direct answer:* A generator trained without it whose pictures stay inside the realism boundary as its score rises.

### Concept 12 (Unit 6): A slow policy sets joint targets for a fast inner loop

- **Plain Answer:** A robot learns far better when it chooses where each joint should go than when it chooses raw force. A fast spring-like controller does the moving. Lecture 14 scores the two 0.84 against 0.38.
- **How It Works Directly:** The policy picks joint targets 50 times a second. A proportional-derivative (PD) controller turns each target into motor force 500 times a second, absorbing sudden contacts in between. Training across varied mass and friction prepares the policy for the real robot.
- **Why-Ladder — What Changed:** Raw force commands are replaced by joint targets fed to a fast inner loop.
- **Why-Ladder — Why It Helps:** The inner loop absorbs fast shocks, and varied training stops overfitting to one simulator.
- **Why-Ladder — Why It Matters:** In Lecture 14, joint targets score 0.84 on learning speed, against 0.38 for raw force.
- **Common Mistake:** Treating the robot's action space as an afterthought and commanding raw motor torque at the policy's low control rate.
- **Worked Numbers:** First, Lecture 14 compares four ways to command a robot. Raw force scores 0.38 and speed targets 0.70; muscle signals score 0.73 and joint targets 0.84. Next, its stack runs the policy at 50 Hz over a 500 Hz inner loop. Then, in the lab, the robot meets changed friction. Last, its tracking error falls by about two thirds with the fast loop and varied training.
- **Where It Stops (boundary constraint):** Two simulators sharing one wrong robot model — Training across simulators helps only if they differ where reality does. Two simulators can agree while sharing the same unrealistic robot model.

**Four Deep Why-Questions:**
- **Q:** A robot either picks joint targets or raw motor force. Before reading on: which learns faster, and by how much?  
  *Direct answer:* Joint targets, more than twice as well: 0.84 against 0.38.
- **Q:** Check the number: the inner loop runs at 500 Hz and the policy at 50 Hz. How many inner steps per policy decision?  
  *Direct answer:* 500 ÷ 50 = 10 steps.
- **Q:** A four-legged robot trained on raw force falls on real tile. What two changes help?  
  *Direct answer:* Joint targets with a fast inner loop, and training across varied friction.
- **Q:** What would show varied training is enough to cross to the real robot?  
  *Direct answer:* A policy trained only in simulation that matches its simulated performance on hardware, including on surfaces it did not see in training.

### Concept 13 (Unit 7): Be hopeful about what you have barely tried, and let the bonus fade as you learn

- **Plain Answer:** Give every option its average so far plus a bonus that is large when it has rarely been tried, then pick the option with the top score. Good options get used, rarely tried ones still get checked, and each try shrinks the bonus.
- **How It Works Directly:** UCB1 scores each option by its average reward plus the square root of 2 ln t over n, where t counts all tries so far and n this option's tries. A rarely tried option carries a big bonus, so it gets tried; each try shrinks that bonus. A worse option stops being picked once its tries pass about 8 ln T over the gap squared, so the reward lost grows only like log T.
- **Why-Ladder — What Changed:** Choices are ranked by what they might be worth, not only by what they have paid so far.
- **Why-Ladder — Why It Helps:** An option tried once or twice cannot be written off by bad luck, and a good one cannot hide.
- **Why-Ladder — Why It Matters:** The loss from exploring grows only like the logarithm of the number of tries.
- **Common Mistake:** Picking the option with the top average so far, and not trying again one that started badly.
- **Worked Numbers:** First, the lecture's two options pay 0.5 and 0.8, and both start at the best score. Next, the first option pays 0.5, so the second is tried and pays 0.8: found in 2 rounds. Then Lecture 5's four ads show 30 clicks from 100 shows and 17 from 50. The other two show 10 from 40 and 0 from 2. Last, after those 192 shows, UCB1 scores ads A and B about 0.62 and 0.80. Ads C and D score about 0.76 and 2.29, so the ad shown only twice is shown next, though it has no clicks yet.
- **Where It Stops (sample support):** When there are too many options to try each once — UCB1 needs every option tried at least once and a count for each. With millions of situations, as in a game or a robot, nearly every count stays at zero and the bonus says nothing about options not yet tried.

**Four Deep Why-Questions:**
- **Q:** Two options pay 0.5 and 0.8, and a greedy chooser tries option 1 first. Before reading on: does it ever find option 2?  
  *Direct answer:* No. Option 1 pays 0.5, the best it has seen, so it keeps choosing option 1. Optimism finds option 2 in the second round.
- **Q:** Lecture 5's four ads were shown 100, 50, 40 and 2 times. How many shows is that in all, the t in UCB1's bonus?  
  *Direct answer:* 100 + 50 = 150. 40 + 2 = 42. 150 + 42 = 192 shows.
- **Q:** A hospital trial has three treatments. One was given to two patients and failed both times; another worked for 6 of 10. Should that treatment be dropped?  
  *Direct answer:* Not on two patients: its uncertainty is still wide, so an optimistic rule would give it more trials before dropping it.
- **Q:** What would show that the optimism bonus is not needed?  
  *Direct answer:* Every option's pay is fixed and known after one try, or there is a single option: then one round of tries already settles it.

### Concept 14 (Unit 7): When situations do not repeat, a prediction error stands in for a visit count

- **Plain Answer:** Upper confidence bound (UCB) needs a count of how often each situation was tried, but camera images and robot states rarely repeat exactly. A network trained to copy a fixed random network makes small errors where the agent has often been, and large ones where it has not. So its error can play the count's part.
- **How It Works Directly:** Optimistic Q-learning adds a bonus inside each value update that shrinks like 1 over the square root of the visit count. So the bonus flows back along a chain of moves to its start. Counts need repeats. Random network distillation trains a predictor on visited states only. In a linear model its squared error at a state falls like 1 over the visits, so the error's square root behaves like the count bonus.
- **Why-Ladder — What Changed:** Novelty is measured by how badly a network predicts a state, not by a table of counts.
- **Why-Ladder — Why It Helps:** The measure carries over to similar states, so it works where no state is ever seen twice.
- **Why-Ladder — Why It Matters:** UCB's optimism reaches deep reinforcement learning: unit 3's scaled bonus solves the long locks this way.
- **Common Mistake:** Thinking a novelty bonus needs a table of exact visit counts, so it cannot work on images or continuous robot states.
- **Worked Numbers:** First, the slide counts three states: seen 5, 20 and 1 times. Next, the count bonus, 1 over the square root of the visits, gives about 0.45, 0.22 and 1. Then the predictor's errors at the same states read 0.3, 0.05 and 2.1: the state seen once is the most novel by both measures. Last, on the course's lock of 5 moves with 3 actions, random trying succeeds 1 time in 243; unit 3 draws how the scaled bonus does there.
- **Where It Stops (information):** When the novelty is noise — Prediction error is high wherever the future cannot be predicted, not only where the agent has rarely been. A screen of static stays unpredictable, so its bonus does not fall, as unit 3 shows.

**Four Deep Why-Questions:**
- **Q:** A state has been visited 20 times and another once. Before reading on: which gets the bigger count bonus, and about how much bigger?  
  *Direct answer:* The one visited once: a bonus of 1, against about 0.22 for 20 visits, about four and a half times bigger.
- **Q:** Random trying must pick the right one of 3 actions 5 times in a row. One chance in how many?  
  *Direct answer:* Multiplying five threes gives 243, so the chance is 1 in 243.
- **Q:** A game-playing agent sees a new screen every frame. Its designer wants to reward visiting unfamiliar rooms. Why will counting screens fail, and what works?  
  *Direct answer:* No screen repeats exactly, so every count is zero. A predictor's error on the screen, trained on screens seen so far, gives a bonus that carries over between similar screens.
- **Q:** What would show that prediction error is a poor stand-in for a count?  
  *Direct answer:* States the agent has visited many times that still have high error, because what happens there is random: the noisy screen in unit 3.

### Concept 15 (Unit 8): A reward that is nearly all zeros teaches nothing; a smooth one teaches, then gets gamed

- **Plain Answer:** Exercise 2 first pays GPT-2 only when a sentiment model is nearly sure a review is five stars. Almost no reply qualifies, so nothing is learned. Paying the expected star rating instead gives every reply a slightly different score, so the model learns fast, until strings of praise score well.
- **How It Works Directly:** GRPO samples 8 replies for each prompt and grades each against the others. Under the binary reward almost every reply in a group scores 0, so there is no difference to learn from. The expected-stars reward differs a little between any two replies, so every group carries a direction. That same smoothness lets the model climb towards whatever the scorer rates well, fluent or not, which is why Exercise 4 adds a drift penalty.
- **Why-Ladder — What Changed:** The reward pays a little for a little progress instead of all or nothing.
- **Why-Ladder — Why It Helps:** Replies in a group now differ in score, and the differences are what GRPO learns from.
- **Why-Ladder — Why It Matters:** The same smooth reward is easier to game, so it needs an anchor to the starting model.
- **Common Mistake:** Assuming the strictest reward is the right one to train on, even when it is zero for almost every early reply.
- **Worked Numbers:** First, Exercise 2 trains GPT-2 for 200 steps, sampling 8 replies of up to 64 tokens (small pieces of text) for each prompt at a temperature of 1.5. Next, the binary reward pays only when the five-star chance reaches 0.8: the README (the read-me file) reports no learning. Then the dense reward pays the expected stars, and the README's sample becomes “incredible! amazing! amazing”. Last, with the drift penalty the sample reads as a sentence again; the exercise asks for mean sentiment above 0.8. The source prints no learning curves, so the results are the README's example outputs.
- **Where It Stops (incentive or proxy gap):** When the smooth reward has an easy top — A dense reward from a learned scorer points towards whatever the scorer rates well. If that is a string of praise words, the model goes there, so a smooth reward needs an anchor or a check on the text.

**Four Deep Why-Questions:**
- **Q:** A reward pays 1 only when a classifier is at least 0.8 sure a reply is five stars. Early replies are plain GPT-2 text. Before reading on: does training improve sentiment?  
  *Direct answer:* No: almost every reply scores 0, so the replies in a group do not differ and there is nothing to learn. The README reports no learning.
- **Q:** Exercise 2 samples 8 replies for each prompt. If all 8 score 0, what is the average score that each reply is graded against, and each reply's difference from it?  
  *Direct answer:* The average is 0 ÷ 8 = 0, and each reply's difference from it is 0, so no reply is pushed up or down.
- **Q:** A math tutor model is rewarded only for a fully correct final answer to hard problems it cannot yet solve. What reward would let it start learning, and what must be watched?  
  *Direct answer:* Pay partial credit, for example for correct steps or a correct format, so attempts differ in score. Then watch that it does not collect the easy partial credit without solving anything.
- **Q:** What would show that a sparse reward is not the problem?  
  *Direct answer:* Early replies already pass the threshold often, so groups contain both 0s and 1s, and the model still does not improve.

### Concept 16 (Unit 8): An average fluency score can look fine while the model has drifted

- **Plain Answer:** Exercise 2 checks whether trained text is still natural by asking the original GPT-2 how surprising it is: the reference perplexity. A model can pivot in its first word or two into a stock five-star review; the rest follows predictably, so the average looks fine. So the exercise also measures the first 2 tokens on their own.
- **How It Works Directly:** Perplexity is e to the minus the average log-probability per token. One sharp pivot is a big surprise on 1 or 2 tokens, but averaged over a reply of up to 64 tokens of self-consistent text it nearly vanishes. Measuring the opening tokens alone keeps the pivot visible.
- **Why-Ladder — What Changed:** Fluency is checked on the opening tokens as well as on the whole reply.
- **Why-Ladder — Why It Helps:** A pivot concentrated in a few tokens is not averaged away.
- **Why-Ladder — Why It Matters:** A drifted model can pass an average check; reading where the surprise sits catches it.
- **Common Mistake:** Reading a low average perplexity as proof that the trained model still writes like the original.
- **Worked Numbers:** First, validation replies of up to 64 tokens are read by the starting GPT-2. Next, the check averages the surprise over every token, and separately over the first 2. Then a reply that pivots in its first 2 tokens into stock praise is surprising only there. Last, Question Q5 notes a fairly low perplexity despite a significant shift in behaviour; the source prints no perplexity values, so how far the two measures part is not recorded.
- **Where It Stops (information):** When the reference model is the wrong judge — Perplexity under GPT-2 measures what GPT-2 finds likely, not whether the reply is true, on topic or good. A reply GPT-2 finds natural can still be wrong, and an odd but good one scores badly.

**Four Deep Why-Questions:**
- **Q:** A trained model's replies open with an abrupt jump into a stock rave review. Before reading on: will the average perplexity under the starting GPT-2 be high?  
  *Direct answer:* Not necessarily: the surprise sits in the first 1 or 2 tokens, and the rest is predictable, so the average can stay fairly low.
- **Q:** The deliberately bad scorer counts the share of praise words. What does it give “great movie”, with 1 praise word out of 2?  
  *Direct answer:* 1 ÷ 2 = 0.5.
- **Q:** A chatbot is fine-tuned to sound friendly. Its average fluency is unchanged, but every reply now begins “Absolutely, friend!”. What check would have caught it?  
  *Direct answer:* Score the opening tokens separately, as the exercise's first-tokens perplexity does, or read the openings directly.
- **Q:** What would show that average perplexity is enough to detect drift?  
  *Direct answer:* Drifted models whose change is spread evenly through each reply, so the average rises as much as the opening does.
