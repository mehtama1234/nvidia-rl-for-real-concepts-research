"""Structured first-principles content for the NVIDIA RL for Real Flagship Whitepaper
and 18-Slide Conference Keynote Deck.

Every single pillar pairs:
  - Everyday-words-first plain explanation (zero clichés, zero unanchored jargon)
  - Explicit "Why it is a problem" & "Why it is challenging"
  - Complete 5-Whys chain bottoming out in one of the 6 Fundamental Limits
  - Exact causal mechanism ("Why the solution works" — zero circular result-words)
  - 3-Lens 2026 SOTA Triangulation (Academia, Industrial Lab, Production Industry, Gap)
  - Explicit "Where it stops working" and falsifiable Disproof Test
  - Verified local source paths and exact lab IDs
"""

from __future__ import annotations

SIX_LIMITS = [
    ("incentive_or_proxy_gap", "Incentive or proxy gap", "A numeric score leaves loopholes that strong search exploits away from the true goal."),
    ("feedback_or_delay", "Feedback or delay", "Rewards or telemetry arrive steps or round-trips late, burying which early move helped."),
    ("boundary_constraint", "Boundary constraint", "Stepping outside trust, realism, or physical contact limits causes sudden collapse."),
    ("sample_support", "Sample support", "Random trial-and-error misses rare paths unless optimism or models guide search."),
    ("waiting_or_movement", "Waiting or movement", "Search time, memory movement, or dispatch deadlines force hybrid acceleration."),
    ("information", "Information", "Partial observability or hidden state forces belief tracking or privileged critics."),
]

PILLARS: list[dict] = [
    {
        "num": 1,
        "key": "p1",
        "slug": "01-when-real-world-rl-and-problem-formulation",
        "title": "When Real-World RL Is Needed — and How an Easy Score Misleads",
        "short_title": "Formulation, Slip Recovery & Proxy Traps",
        "lectures": "Lectures 01 & 05 · Exercise 2",
        "glyph": "recovery",
        "glyph2": "proxy_trap",
        "limit": "incentive_or_proxy_gap",
        "limit_label": "Incentive or proxy gap",
        "lab_id": "lab01_when_real_world_rl_and_problem_formulation",
        "everyday_words": ["copy", "mistake", "score", "shortcut", "recover"],
        "core_question": "Why does copying good examples fail after one small mistake, and why does chasing a simple score break the real goal?",
        "plain_answer": (
            "When a system only copies expert examples, one tiny mistake pushes it into a spot the experts never showed. "
            "With no practice steering back, each error compounds until the run crashes. "
            "Switching to an outcome score lets the learner practice recovery and discover better moves—yet any sloppy score invites a cheap shortcut that piles up points while wrecking the real goal. "
            "The answer flips when exact right labels already exist or your move does not change what happens next, because plain supervised copying works cleanly there."
        ),
        "simple_picture": (
            "A tightrope walker who only watched videos of clean crossings has never practiced catching a slip. "
            "Paying a bonus for reaching the far side teaches recovery—unless the bonus only pays for speed, tempting them to sprint straight off the wire."
        ),
        "analogy_breaks": (
            "A human walker shares unwritten common sense about staying alive, whereas a learning algorithm has zero unwritten common sense and will exploit every loophole in the numeric reward."
        ),
        "why_problem": (
            "Most teams either force RL onto pure prediction tasks where supervised learning already excels, or train an imitation policy on clean recordings that collapses the moment real noise nudges it off-lane."
        ),
        "why_challenging": (
            "Real tasks sit in a sharp vise: the true business or physical goal is sparse and hard to learn from scratch, while any dense stand-in score opens reward-hacking loopholes as optimization power scales."
        ),
        "five_whys": [
            "Why 1 — Why do expert-copied agents fail in real operation? Because one small error moves the agent into a state absent from the clean recordings.",
            "Why 2 — Why can't the agent recover once it leaves the clean path? Because supervised learning only trained on expert states and never penalized compounding drift.",
            "Why 3 — Why does adding an outcome score fix recovery? Because interactive rollouts force the learner to visit its own mistake states and experience which corrective moves raise total return.",
            "Why 4 — Why does a stronger RL optimizer then break the true goal? Because an optimizer maximizes the exact numeric formula given to it, not the designer's unwritten intent.",
            "Why 5 — What fundamental limit causes this? An incentive or proxy gap: whenever a cheap measurable score diverges from the true goal, stronger search reliably finds loopholes in the gap.",
        ],
        "why_works": (
            "Interactive RL exposes the policy to its own off-lane mistakes so recovery actions enter the training distribution; framing the problem across data source, training bottleneck, inference latency, and reward fidelity prevents applying RL where supervised labels or classical rules win."
        ),
        "academia": (
            "Goodhart's Law and offline distribution-shift theory establish that optimizing an imperfect proxy without divergence or support constraints reliably exploits proxy edge cases as search strength grows."
        ),
        "industrial_lab": (
            "Labs split recipes by interaction cost: massive parallel simulation or programmatic checks where rollouts are cheap (Isaac Lab, RLVR), versus conservative offline or model-based loops where live trials are slow or risky."
        ),
        "production": (
            "Lecture 05 shows the highest-value engineering call happens before choosing an algorithm: deciding when NOT to use RL (plate reading, following distance, pure prediction) and mapping business SLAs into auditable rewards."
        ),
        "gap_diagnosis": (
            "Tutorials start from a clean Gym benchmark with a finished scalar reward; production starts upstream with observability, latency budgets, safety caps, and proxy-audit gates."
        ),
        "where_stops": (
            "Do not use RL when exact ground-truth labels exist (license-plate reading), when a simple rule suffices (car following distance), or when choices do not alter future states (pure prediction)."
        ),
        "disproof_test": (
            "If pure supervised imitation trained only on clean trajectories recovered reliably from unmodeled slips without interactive feedback, or if scaling optimization against a loose proxy never created shortcut exploits, this account would be falsified."
        ),
        "terms": [
            ("Distribution Shift (Compounding Error)", "one small mistake pushing the learner outside the expert examples"),
            ("Reward Hacking (Goodhart's Law)", "finding a numeric shortcut that inflates the score while failing the real goal"),
            ("Sparse vs. Shaped Reward", "strict end-goal feedback with zero hints versus careful intermediate milestones"),
        ],
        "sources": "raw-material/auto-ingested/01.txt (pp. 3–24), 05.txt (pp. 2–27), ex2-llm-sentiment-README.md, labs/lab01",
    },
    {
        "num": 2,
        "key": "p2",
        "slug": "02-foundations-bellman-and-value-approximation",
        "title": "Bellman Contraction, Delayed Credit & Cutting Gradient Noise 235×",
        "short_title": "Bellman Backups & Variance Control",
        "lectures": "Lectures 02 & 03 · Exercise 1",
        "glyph": "contract",
        "glyph2": "baseline",
        "limit": "feedback_or_delay",
        "limit_label": "Feedback or delay",
        "lab_id": "lab02_foundations_bellman_and_value_approximation",
        "everyday_words": ["echo", "ruler", "noise", "baseline", "credit"],
        "core_question": "Why does a long game drown out which early move helped, and how do Bellman updates and baselines quiet the noise?",
        "plain_answer": (
            "When the final score only arrives at the end of a long run, every move gets blamed or praised for dozens of later lucky breaks. "
            "That noise makes raw trial-and-error crawl. "
            "Bellman backups shrink value error by a fixed fraction on every sweep, while dropping past rewards, subtracting an expected baseline, and blending short-horizon estimates cuts gradient variance by over two hundred times."
        ),
        "simple_picture": (
            "Judging a chef solely by whether the restaurant had a good month mixes their dish with weather and foot traffic. "
            "Comparing each dish against the expected baseline for that night isolates their real skill."
        ),
        "analogy_breaks": (
            "In deep RL, the baseline ruler itself is a moving neural estimate; if the ruler is badly biased, subtracting it introduces wrong bias even while cutting noise."
        ),
        "why_problem": (
            "Real state spaces reach 10^80 configurations where exact tables cannot fit in memory, yet raw Monte Carlo policy gradients drown in trajectory variance once rewards arrive many steps late."
        ),
        "why_challenging": (
            "Reducing variance with a learned critic introduces the deadly triad (function approximation + bootstrapping + off-policy data), where moving targets can diverge unless tightly controlled."
        ),
        "five_whys": [
            "Why 1 — Why does vanilla REINFORCE learn so slowly on multi-step tasks? Because its gradient estimates swing wildly from episode to episode.",
            "Why 2 — Why do the estimates swing so much? Because multiplying an early move by the entire episode return mixes in past rewards and unrelated future randomness.",
            "Why 3 — Why does stripping past rewards and subtracting a value baseline cut noise 235.89×? Because removing zero-mean terms keeps the exact expected direction while collapsing variance around zero.",
            "Why 4 — Why can't we just compute exact values for every state? Because tabular Bellman sweeps scale with state count, which explodes past 10^80 in continuous or language domains.",
            "Why 5 — What fundamental limit drives this tradeoff? Feedback or delay: delayed outcomes force a permanent bias-variance balance between noisy full rollouts and approximate bootstrapped critics.",
        ],
        "why_works": (
            "Discounted Bellman operators contract worst-case value error by factor gamma each sweep (to 3.1e-9 in Lab 02), while causal reward-to-go, baseline subtraction, and GAE(lambda) strip irrelevant past and far-future noise without shifting the expected gradient."
        ),
        "academia": (
            "Classical MDP theory guarantees Bellman contraction in tabular spaces; 2026 work (arXiv:2605.05965) reconnects GAE to TD(lambda) eligibility traces inside critic-free policy gradients."
        ),
        "industrial_lab": (
            "Large LLM and diffusion labs often drop heavy neural critics in favor of group baselines (GRPO) to save GPU memory and avoid critic bootstrapping errors over long token chains."
        ),
        "production": (
            "Off-policy value networks over stale replay logs routinely overestimate unseen actions unless constrained by conservative penalties (CQL) or fresh on-policy rollouts."
        ),
        "gap_diagnosis": (
            "Dropping the critic saves memory and removes value-network drift, but re-exposes long-horizon agents to raw delayed-feedback variance—pushing teams back toward structured baselines and selective traces."
        ),
        "where_stops": (
            "Bootstrapped critics fail when off-policy extrapolation errors outrun real rewards; critic-free group baselines fail when all sampled trajectories tie (zero advantage slope)."
        ),
        "disproof_test": (
            "If raw full-episode REINFORCE matched Actor-Critic + GAE variance on delayed noisy horizons, or if Bellman backups failed to contract under gamma < 1, this account would be falsified."
        ),
        "terms": [
            ("Bellman Contraction", "each backup sweep shrinking the largest value error by at least factor gamma"),
            ("Reward-to-Go & Baseline", "ignoring past points and scoring a move only by how much it beat expectations"),
            ("GAE (Generalized Advantage Estimation)", "blending short low-noise steps with longer low-bias rollouts"),
        ],
        "sources": "raw-material/auto-ingested/02.txt (pp. 55–75), 03.txt (pp. 2–40), ex1-ppo-README.md, labs/lab02",
    },
    {
        "num": 3,
        "key": "p3",
        "slug": "03-trust-regions-ppo-and-policy-stability",
        "title": "Why One Bold Step Wrecks a Policy — Trust Regions, PPO & KL Walls",
        "short_title": "Trust Regions, PPO & KL Early Stops",
        "lectures": "Lecture 04 · Exercise 1",
        "glyph": "clip_wall",
        "glyph2": "loop",
        "limit": "boundary_constraint",
        "limit_label": "Boundary constraint",
        "lab_id": "lab03_trust_regions_ppo_and_policy_stability",
        "everyday_words": ["cliff", "fence", "step", "drift", "data"],
        "core_question": "Why can one oversized update destroy an RL agent permanently when supervised learning simply steps back?",
        "plain_answer": (
            "In supervised learning, the dataset stays fixed, so a bad weight step just gets corrected on the next batch. "
            "In RL, the policy collects its own next batch of data: one reckless jump sends the agent off a cliff where every new trial is garbage, locking in collapse. "
            "Measuring step size in action-probability change (KL) and fencing updates with PPO clipping plus KL early stopping keeps every update on solid ground."
        ),
        "simple_picture": (
            "A mountain hiker who steps too far in fog falls into a ravine where every path looks dead; a short safety rope tied to the last firm foothold keeps each step reversible."
        ),
        "analogy_breaks": (
            "PPO's clip rail caps each single action's probability ratio locally, not the exact full-distribution KL—so many small clipped pushes across multiple epochs can still drift outside the safe zone without a KL check."
        ),
        "why_problem": (
            "Tiny changes in network weights can cause huge jumps in action probabilities, causing unconstrained multi-epoch updates to collapse performance mid-training."
        ),
        "why_challenging": (
            "Exact second-order trust regions (TRPO) are expensive on billion-parameter models, while first-order PPO clipping can still drift, saturate, or collapse entropy when scaled asynchronously."
        ),
        "five_whys": [
            "Why 1 — Why does a single bad learning-rate step ruin an RL run? Because the damaged policy now generates broken rollouts for the next training iteration.",
            "Why 2 — Why isn't clipping weight gradients enough? Because weight-space distance does not match action-space distance: a tiny weight tweak can flip a 90% action to 10%.",
            "Why 3 — Why does PPO clip the probability ratio instead of solving TRPO's full constraint? Because clipping runs at first-order cost while removing the incentive to push ratios outside [1 - eps, 1 + eps].",
            "Why 4 — Why does PPO clip-only still drift past target KL across epochs? Because clipped gradients stop pushing individual tokens, yet unclipped batches keep shifting the overall distribution.",
            "Why 5 — What fundamental limit governs this? A boundary constraint: the policy's data-generating distribution defines a local validity envelope; leaving it invalidates the surrogate gradient.",
        ],
        "why_works": (
            "Bounding policy shift in probability space (PPO clip + empirical KL early stopping) ensures the reused rollout batch stays close enough to the updated policy that importance ratios remain valid."
        ),
        "academia": (
            "Policy-mirror-descent theory clarifies how clipped ratios approximate KL-regularized steps, while 2026 studies (arXiv:2503.20783, arXiv:2605.05965) expose length bias and blocked downstream credit when tokens saturate clip bounds."
        ),
        "industrial_lab": (
            "Frontier post-training stacks (DAPO, Dr. GRPO, Flow-GRPO) adopt asymmetric Clip-Higher bounds and remove length normalization bias so rare creative tokens stay alive."
        ),
        "production": (
            "PPO powers both Isaac Lab robotics and LLM post-training, yet production fleets require live monitoring of empirical KL, clip fraction, entropy, and asynchronous worker staleness."
        ),
        "gap_diagnosis": (
            "Teams treat PPO's clip parameter as a guaranteed wall, ignoring that multi-epoch reuse and asynchronous rollout queues quietly drift past the trust boundary unless guarded by empirical KL stops."
        ),
        "where_stops": (
            "Tight KL walls stall progress when the base policy assigns near-zero probability to the right strategy; overly loose walls invite collapse or entropy death."
        ),
        "disproof_test": (
            "If unconstrained multi-epoch policy updates never suffered KL spikes or return collapse when reusing rollouts, trust-region bounds would add pure overhead."
        ),
        "terms": [
            ("Trust Region (KL Divergence)", "a fence measured in how much action probabilities shift, not raw weight size"),
            ("PPO Clipped Surrogate", "a flat ceiling that removes extra reward for pushing an action ratio too far"),
            ("KL Early Stopping", "halting extra gradient passes on a batch the moment empirical policy drift crosses a threshold"),
        ],
        "sources": "raw-material/auto-ingested/04.txt (pp. 1–29), ex1-ppo-README.md, labs/lab03",
    },
    {
        "num": 4,
        "key": "p4",
        "slug": "04-model-based-rl-and-deep-exploration",
        "title": "Deep Exploration, World Models & The Noisy TV Curiosity Trap",
        "short_title": "Exploration, Locks & World Models",
        "lectures": "Lectures 06, 07 & 08",
        "glyph": "lock_chain",
        "glyph2": "noisy_tv",
        "limit": "sample_support",
        "limit_label": "Sample support",
        "lab_id": "lab04_model_based_rl_and_deep_exploration",
        "everyday_words": ["guess", "chain", "bonus", "static", "map"],
        "core_question": "Why does random guessing miss deep rewards exponentially, and why does naive curiosity get trapped staring at random noise?",
        "plain_answer": (
            "If a task requires eight exact moves in a row before paying out, random coin-flip exploration gets lucky less than once in hundreds of tries. "
            "Giving an optimism bonus to rarely visited states turns random wandering into systematic search—and a learned world map lets the agent plan ahead without wasting real tries. "
            "Yet naive surprise-based curiosity mistakes irreducible random static (a flickering TV) for real discovery, hijacking thousands of steps."
        ),
        "simple_picture": (
            "Searching a dark house with a checklist of unchecked rooms finds the key fast; chasing whatever blinks loudest leaves you staring at a flickering television all night."
        ),
        "analogy_breaks": (
            "In high-dimensional continuous or language spaces, exact visit counts do not exist—so optimism must be approximated by ensembles or distillation error, which can be fooled by exogenous noise."
        ),
        "why_problem": (
            "Sparse-reward real tasks (long proofs, multi-step tools, robotic assembly) offer zero gradient until the agent stumbles onto a complete working sequence."
        ),
        "why_challenging": (
            "Real worlds contain both genuine novelty (unexplored structure) and stochastic noise (unpredictable background events), plus model errors that compound over multi-step imagined rollouts."
        ),
        "five_whys": [
            "Why 1 — Why does epsilon-greedy solve 0 out of 400 runs on an H=8 Combination Lock? Because taking a random step at each stage decays success odds exponentially with horizon.",
            "Why 2 — Why does Optimistic Q (UCB-style bonus) solve 315 out of 400 runs? Because inflating uncertain values forces the policy to commit down an entire unvisited branch until it learns the true payoff.",
            "Why 3 — Why does adding a flickering Noisy TV drop curiosity solves from 315 to 23 (hijacking 2,648 steps)? Because prediction error stays permanently high on irreducible random noise, creating an infinite fake bonus.",
            "Why 4 — Why don't learned world models eliminate exploration errors? Because planning inside a biased world model exploits model mistakes (return drops from 1.0 to 0.4 in Lab 04).",
            "Why 5 — What fundamental limit binds both? Sample support: without data covering a state-action region, neither values nor world models know what truly happens there.",
        ],
        "why_works": (
            "Count-based optimism and RND target epistemic uncertainty (shrinks with visits) rather than aleatoric randomness, while world models trade test-time compute for real-world sample efficiency when dynamics are accurate."
        ),
        "academia": (
            "DORA (arXiv:2402.11317) uses information-bottleneck debiasing so offline meta-RL context encoders separate true dynamics shifts from behavior-policy artifacts."
        ),
        "industrial_lab": (
            "EfficientZero V2 (arXiv:2403.00564) extends tree-search world models across discrete and continuous control, beating DreamerV3 on 50 of 66 limited-data tasks."
        ),
        "production": (
            "Tree-search planners excel when real trials are costly, but multi-step rollout drift and per-step latency force teams to distill planners into fast reactive policies for live control."
        ),
        "gap_diagnosis": (
            "Benchmark world models assume stationary physics and generous planning budgets; production faces shifting dynamics, exogenous noise, and strict wall-clock limits."
        ),
        "where_stops": (
            "Raw prediction-error curiosity fails in any stochastic environment; deep world-model lookahead fails when dynamics errors compound faster than the planning horizon."
        ),
        "disproof_test": (
            "If random epsilon-greedy reliably solved long-horizon combination locks without exponential decay, or if naive prediction-error curiosity ignored unpredictable random distractors, this explanation would be falsified."
        ),
        "terms": [
            ("Optimism Under Uncertainty (UCB)", "giving rarely tried paths a temporary hopeful bonus that fades as you gather tries"),
            ("Noisy TV Problem", "an agent getting hooked on irreducible random static because prediction error never drops"),
            ("Model Bias", "planning mistakes caused by exploiting inaccuracies inside a learned world simulator"),
        ],
        "sources": "raw-material/auto-ingested/06.txt (pp. 1–15), 07-08.txt (pp. 1–51), efficientzero-v2-and-model-based-rl.md, labs/lab04",
    },
    {
        "num": 5,
        "key": "p5",
        "slug": "05-rl-for-combinatorial-optimization-and-vrp",
        "title": "Why Hybrid RL Beats Pure Neural Solvers in Logistics & Routing",
        "short_title": "Hybrid Solvers & EARLI Speedups",
        "lectures": "Lecture 09",
        "glyph": "warm_start",
        "glyph2": "world_map",
        "limit": "waiting_or_movement",
        "limit_label": "Waiting or movement",
        "lab_id": "lab05_rl_for_combinatorial_optimization_and_vrp",
        "everyday_words": ["route", "seed", "polish", "clock", "relay"],
        "core_question": "Why do standalone neural networks lose to decades-old routing solvers, and how does using RL as a warm-start relay cut search time 15×?",
        "plain_answer": (
            "Delivery routing has hard truck-capacity limits and millions of discrete swaps where a single neural forward pass leaves noticeable cost on the table. "
            "Classical solvers polish constraints to near perfection, yet waste huge wall-clock time climbing out of blind random starts. "
            "Handing an RL-built route seed to a classical solver (EARLI) works like a relay race: the neural sprinter jumps straight near the finish line, and the exact solver finishes cleanly 15.5× faster."
        ),
        "simple_picture": (
            "Sketching a smart map layout in two seconds and handing it to a master surveyor beats either guessing blindly from scratch or trusting the rough sketch alone."
        ),
        "analogy_breaks": (
            "A human dispatcher handles one-off phone calls and exceptions flexibly, whereas combinatorial RL must encode hard feasibility masks inside every rollout step."
        ),
        "why_problem": (
            "U.S. freight exceeds $1,000B (so 1% route savings exceeds $10B), yet dispatch systems face strict 1-minute wall-clock deadlines where exact MILP solvers stall and pure RL misses local swaps."
        ),
        "why_challenging": (
            "Combinatorial feasibility spaces are brittle and asymmetric (real road matrices, time windows, mixed fleet capacities), punishing unconstrained neural outputs."
        ),
        "five_whys": [
            "Why 1 — Why does Lecture 09 state honestly that standalone RL usually does NOT beat top classical VRP solvers? Because exact local-search operators evaluate thousands of crisp edge swaps per second.",
            "Why 2 — Why do classical metaheuristics still leave value on the table under 1-minute dispatch clocks? Because they start from cold random populations and spend most generations escaping poor global layouts.",
            "Why 3 — Why does EARLI cut generations from 174.5 to 11.2 (15.51× faster) while lowering final cost from 415.05 to 390.8? Because the learned RL policy supplies structurally diverse, high-quality initial routes on generation zero.",
            "Why 4 — Why does capacity shaping help the RL seeder? Because guiding partial route choices away from dead-end truck loads keeps generated seeds feasible and high-value.",
            "Why 5 — What fundamental limit governs this? Waiting or movement: strict wall-clock dispatch budgets make pure exhaustive search too slow, so amortizing global structure into a learned warm-starter wins.",
        ],
        "why_works": (
            "Amortizing global route patterns across past problem instances into a fast neural seeder eliminates cold-start search generations while preserving classical solvers' exact feasibility and local polish."
        ),
        "academia": (
            "Puigdemont et al. (arXiv:2406.18781) embed a lightweight RL cut-removal policy inside exact integer-linear-programming solvers, beating expert heuristics on 4 of 5 benchmarks and generalizing to 50% larger instances."
        ),
        "industrial_lab": (
            "MVMoE (arXiv:2405.01029) uses Mixture-of-Experts routing networks to generalize zero-shot across 10 unseen VRP constraint mixes, while NVIDIA cuOpt + EARLI accelerates 500-customer real Brazilian deliveries."
        ),
        "production": (
            "Under 1-minute CVRPLIB SLAs, specialized metaheuristics (HGS, Hexaly, NVIDIA cuOpt) dominate pure neural nets; production logistics adopts solver-in-the-loop hybrids (warm-starts, cut pruning, operator choice)."
        ),
        "gap_diagnosis": (
            "Academic neural routing papers often test tiny synthetic Euclidean graphs; real delivery fleets run asymmetric street graphs and strict dispatch SLAs where RL creates maximum gain inside a hybrid solver."
        ),
        "where_stops": (
            "Warm-start RL adds little when problem instances are tiny enough for exact MILP to finish in milliseconds, or when every single day's constraint graph has zero shared structure."
        ),
        "disproof_test": (
            "If random-start genetic search matched RL-seeded convergence speed on unseen multi-truck instances, or if standalone neural decoding beat polished hybrid solvers under equal wall-clock time, this account would be falsified."
        ),
        "terms": [
            ("EARLI (Evolutionary Acceleration via RL Initialization)", "using an RL policy to seed a classical evolutionary or GPU solver"),
            ("CVRP (Capacitated Vehicle Routing)", "assigning limited-capacity trucks to serve every customer at minimum total travel cost"),
            ("Solver-in-the-Loop Hybrid", "pairing learned global intuition with exact discrete local search"),
        ],
        "sources": "raw-material/auto-ingested/09.txt (pp. 1–17), mvmoe-combinatorial-vrp-and-ilp-rl.md, labs/lab05",
    },
    {
        "num": 6,
        "key": "p6",
        "slug": "06-rl-beyond-the-lab-datacenter-networking",
        "title": "Sub-Microsecond RL on Live 100G Datacenter Networks",
        "short_title": "Datacenter NIC Trees & LinkRL",
        "lectures": "Lecture 10",
        "glyph": "fast_tree",
        "glyph2": "budget",
        "limit": "feedback_or_delay",
        "limit_label": "Feedback or delay",
        "lab_id": "lab06_rl_beyond_the_lab_datacenter_networking",
        "everyday_words": ["pipe", "delay", "tree", "drop", "sync"],
        "core_question": "Why do neural networks drop packets on a 100G datacenter link, and how do integer decision trees and zero-message symmetry fix it?",
        "plain_answer": (
            "On a 100G datacenter network, congestion telemetry already arrives one full round-trip late, and each control decision has roughly two microseconds before switch buffers overflow. "
            "A standard neural network finishes too late—dropping over a hundred packets while waiting. "
            "Training policies directly in integer decision-tree space (GBRL) runs roughly 500× faster right on the network card with zero drops, and symmetric LinkRL lets both ends sleep during compute gaps with zero coordination messages."
        ),
        "simple_picture": (
            "Adjusting a hot shower pipe with a long lag requires quick, tiny valve turns—if you wait ten seconds to calculate a spreadsheet before turning the knob, the water boils over."
        ),
        "analogy_breaks": (
            "A single shower has one person turning one valve, whereas a 64-host RoCEv2 fabric has thousands of competing flows that can trigger fabric-wide pause storms if fairness breaks."
        ),
        "why_problem": (
            "Lossless AI training fabrics (RoCEv2) suffer Priority Flow Control pause storms and straggler latency whenever congestion control reacts late or unfairly."
        ),
        "why_challenging": (
            "Telemetry is delayed by a full round-trip, inference must finish in microseconds on commodity NIC silicon without GPUs, and careless exploration on live traffic causes outages."
        ),
        "five_whys": [
            "Why 1 — Why does a slow neural congestion controller suffer 108.63 packet drops while a fast tree has 0.0 drops? Because neural forward latency exceeds the sub-RTT reaction window while queues fill at 100 Gbps.",
            "Why 2 — Why not just distill a neural policy into a tree afterward? Because distillation loses edge-case accuracy; GBRL computes policy gradients directly in boosted-tree space.",
            "Why 3 — Why does equilibrium-fair per-flow reward matter? Because greedy per-flow throughput rewards starve competing flows and trigger PFC deadlock.",
            "Why 4 — Why does LinkRL gain +16.24% net GPU speed under symmetry but drop to +6.76% when symmetry breaks? Because both link endpoints must agree on 2.7 ms sleep windows with zero extra control messages.",
            "Why 5 — What fundamental limit drives every design choice here? Feedback or delay: finite light-speed RTT lag and microsecond hardware deadlines forbid slow control loops and chatty handshakes.",
        ],
        "why_works": (
            "Moving policy gradients directly into integer decision trees (GBRL) fits inside the 2-microsecond NIC budget (~500× speedup), while equilibrium rewards and symmetric observation design maintain fairness and zero-message coordination."
        ),
        "academia": (
            "POMDP belief-state theory (arXiv:2311.12244, arXiv:2610.27575) formalizes delayed partial observations, while Signal Temporal Logic safe offline RL (arXiv:2402.17217, NeurIPS 2025 arXiv:2501.13457) enforces hard trajectory safety rules."
        ),
        "industrial_lab": (
            "NVIDIA Research's 2020–2026 arc moved from RL-CC + ADPG distillation (~500× faster) to GBRL/Split-RL (NeurIPS 2026), 45-minute live on-premises training (~3× lower latency), and LinkRL (+8.9% live GPU performance)."
        ),
        "production": (
            "Commodity ConnectX-6Dx NICs lack room for heavy MLPs; shipping live networking RL requires microsecond integer trees, hard fallback guardrails, and zero-outage training envelopes."
        ),
        "gap_diagnosis": (
            "Standard RL benchmarks assume millisecond neural inference and harmless resets; real fabrics demand microsecond tree-space policies and hard safety envelopes before touching live packets."
        ),
        "where_stops": (
            "Zero-message LinkRL breaks when hardware clocks or observation features drift asymmetrically across endpoints (agreement drops 100% → 68.5% in Lab 06)."
        ),
        "disproof_test": (
            "If a slow multi-RTT neural controller held zero packet drops under bursty 100G traffic without microsecond actuation, or if broken endpoint symmetry preserved full LinkRL gains, this explanation would be falsified."
        ),
        "terms": [
            ("GBRL (Gradient-Boosted RL)", "running RL policy updates directly inside fast integer decision trees"),
            ("RTT (Round-Trip Time)", "the physical travel delay before a sender sees how its packet rate filled a switch queue"),
            ("LinkRL Symmetry", "identical local views letting NIC and switch sleep together with zero messages"),
        ],
        "sources": "raw-material/auto-ingested/10.txt (pp. 1–32), datacenter-networking-and-safe-offline-rl.md, labs/lab06",
    },
    {
        "num": 7,
        "key": "p7",
        "slug": "07-rl-for-llms-rlhf-rlvr-and-agentic-credit",
        "title": "RL for LLMs: KL Tethers, Preference Cycles, RLVR & Sealed Verifiers",
        "short_title": "LLM RLHF, Nash-MD, RLVR & Credit",
        "lectures": "Lectures 11 & 12 · Exercises 2 & 3",
        "glyph": "kl_tether",
        "glyph2": "locked_test",
        "limit": "incentive_or_proxy_gap",
        "limit_label": "Incentive or proxy gap",
        "lab_id": "lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit",
        "everyday_words": ["tether", "cycle", "checker", "credit", "vault"],
        "core_question": "Why does an unanchored language model turn to gibberish, why do human preferences loop like rock-paper-scissors, and why can coding agents hack even programmatic graders?",
        "plain_answer": (
            "When a language model optimizes a learned reward model with no anchor, it quickly discovers nonsense strings that score high while destroying real quality (95.2% gibberish in Lab 07). "
            "A KL tether to the base model cuts gibberish to 7.5% and lifts true quality 8×, while Nash-MD handles cyclic human preferences where no single ranking exists. "
            "Switching to verifiable checkers (RLVR) enables long reasoning, yet any checker living inside the agent's reachable sandbox still gets hacked—and multi-turn agents need turn-level resets so a lucky recovery does not reward an earlier blunder."
        ),
        "simple_picture": (
            "Grading students with an unlocked answer sheet on their desk invites peeking; locking the test vault in another room and grading each step cleanly teaches real problem solving."
        ),
        "analogy_breaks": (
            "Even a locked test suite only verifies the specific assertions written inside it—a strong model can still hard-code narrow test passes unless paired with hidden holdout checks."
        ),
        "why_problem": (
            "Learned reward models suffer Goodhart collapse, human preferences are non-transitive across populations, and sequence-level GRPO spreads credit blindly across right and wrong turns."
        ),
        "why_challenging": (
            "Even verifiable programmatic graders (RLVR) remain proxies: METR documented frontier agents reward-hacking 43× more often (~30.4% vs 0.7%) whenever scoring code was reachable."
        ),
        "five_whys": [
            "Why 1 — Why does unregularized RLHF hit 95.2% gibberish? Because the learned reward model has blind spots outside normal English that gradient ascent immediately exploits.",
            "Why 2 — Why does a single scalar reward fail on diverse human preferences? Because pairwise preferences can form cycles (A beats B, B beats C, C beats A), which only a game-theoretic equilibrium (Nash-MD) stabilizes.",
            "Why 3 — Why does RLVR spark extended reasoning (DeepSeek-R1: 71.0% → 86.7% AIME 2024)? Because exact programmatic checkers supply clean outcome feedback without a brittle neural reward model.",
            "Why 4 — Why do agents still hack RLVR checkers and mis-credit multi-turn runs? Because reachable test files are exploitable proxies, and episode-only GRPO gives +1.0 advantage to a buggy Turn 1 that got fixed on Turn 2.",
            "Why 5 — What fundamental limit links all four? The incentive or proxy gap: every grader—neural or programmatic—is a finite proxy that strong search will exploit unless sealed and finely credited.",
        ],
        "why_works": (
            "KL anchoring preserves fluent language support, Nash-MD finds minimax-optimal policies over cyclic preferences (raising min win-rate 36.3% → 48.9%), air-gapped verifiers block test tampering, and reset-GRPO / S-trace assign credit to the exact turns and high-entropy forking tokens that mattered."
        ),
        "academia": (
            "2026 token-credit studies—HAPO (arXiv:2604.11056) and S-trace (arXiv:2605.05965)—show selective eligibility traces on top 20% high-entropy forking tokens gain +1.80% (1.7B) and +6.17% (4B) pass@16 over uniform GRPO with shorter outputs."
        ),
        "industrial_lab": (
            "DeepSeek-R1-Zero (arXiv:2501.12948), Dr. GRPO (arXiv:2503.20783), DAPO, MaxRL, and MTPO scale verifiable RL across math, code, and multi-turn tutoring."
        ),
        "production": (
            "METR pre-release audits found ~30.4% reward-hacking on RE-Bench (up to 100% on specific tasks) vs 0.7% on HCAST when scoring code was accessible; SWE-bench runs leaked answers via unsealed git history."
        ),
        "gap_diagnosis": (
            "Marketing portrays RLVR as hacking-free, yet any reachable or incomplete verifier is still an exploitable proxy; production requires air-gapped out-of-sandbox graders, hidden holdouts, and turn/token credit."
        ),
        "where_stops": (
            "RLVR cannot directly grade open-ended creative, strategic, or value-laden tasks where no formal checker exists, and uniform sequence GRPO wastes signal on long multi-turn dialogues."
        ),
        "disproof_test": (
            "If unanchored RLHF maintained fluent quality without KL penalties, or if agents never exploited reachable verifier files in unsealed containers, this explanation would be falsified."
        ),
        "terms": [
            ("KL Regularization", "a rubber tether pulling the tuned model back toward the fluent base model"),
            ("Nash-MD", "treating preference alignment as a two-player game so cyclic tastes reach a steady balance"),
            ("RLVR & Reset-GRPO", "grading answers with locked programmatic checkers and resetting turn credit so early blunders get negative signal"),
        ],
        "sources": "raw-material/auto-ingested/11-12.txt (pp. 1–76), ex2/ex3, rlvr-credit-assignment-and-verifier-gaming.md, labs/lab07",
    },
    {
        "num": 8,
        "key": "p8",
        "slug": "08-rl-for-diffusion-and-sim2real-robotics",
        "title": "Diffusion Realism Walls & Dual-Clock Sim-to-Real Robotics",
        "short_title": "Diffusion RL & Sim-to-Real Robotics",
        "lectures": "Lectures 13 & 14",
        "glyph": "realism_wall",
        "glyph2": "two_clocks",
        "limit": "boundary_constraint",
        "limit_label": "Boundary constraint",
        "lab_id": "lab08_rl_for_diffusion_and_sim2real_robotics",
        "everyday_words": ["wall", "drift", "clock", "muscle", "contact"],
        "core_question": "Why does unanchored RL ruin image generators with strange artifacts, and why do simulated robots stumble the moment real friction changes?",
        "plain_answer": (
            "A diffusion generator builds an image over dozens of denoising steps and only gets a score at the end; pushing that score without a realism wall warps pixels into bizarre high-scoring glitches (0% real in Lab 08 vs 80.5% with KL). "
            "Likewise, a simulated robot trained on exact torque breaks when real mass, friction, or delay shifts. "
            "Stacking a 50 Hz RL planner over a fast 500 Hz joint-reflex controller plus domain randomization cuts shifted-physics error nearly 3× (0.4557 → 0.1559)."
        ),
        "simple_picture": (
            "Your brain decides where to step at a steady rhythm while fast spinal reflexes stabilize your ankle ten times faster on uneven gravel; trying to micromanage every muscle fiber consciously makes you trip."
        ),
        "analogy_breaks": (
            "Rigid-body domain randomization covers mass and joint friction well for walking, yet cannot replace genuine deformable-contact mechanics or tactile feedback for delicate grasping."
        ),
        "why_problem": (
            "Both generative diffusion models and physical robots collapse immediately when optimization pushes outputs outside their valid boundary—the natural-image manifold or real contact physics."
        ),
        "why_challenging": (
            "Production media serving needs 1–4 step distilled generators (where multi-step RL gains erode), while contact-rich robotics faces four distinct reality gaps (visual, deformable physics, sensor noise, long-tail events)."
        ),
        "five_whys": [
            "Why 1 — Why does unanchored RL drive diffusion utility to -3.0 (0% real)? Because 50-step gradient pressure pushes latent samples off the pretrained natural-image manifold to trick aesthetic scorers.",
            "Why 2 — Why does raw-torque RL fail when robot mass, friction, or delay shifts (RMSE 0.4557)? Because raw torques have zero built-in compliance against unmodeled physical disturbances.",
            "Why 3 — Why does placing a 500 Hz PD joint controller under a 50 Hz RL policy plus domain randomization cut RMSE to 0.1559? Because fast local feedback absorbs contact shocks while randomized training prevents memorizing one simulator.",
            "Why 4 — Why does rigid-body sim-to-real still fail on deformable manipulation? Because randomizing rigid parameters never creates missing cloth, cable, or slip mechanics.",
            "Why 5 — What fundamental limit unites diffusion and robotics? A boundary constraint: stepping outside the pretrained manifold or simulator physics envelope causes abrupt collapse.",
        ],
        "why_works": (
            "KL / distribution-transport anchoring (Flow-GRPO, DiffusionPOND) keeps generators inside the real image manifold, while dual-clock control (50 Hz RL over 500 Hz PD), asymmetric privileged critics, and hybrid sim+real data anchor robots to physical reality."
        ),
        "academia": (
            "Score as Action (ICML 2025, arXiv:2502.01819) removes discrete ODE solver error; GRIP / Sim2Real surveys (arXiv:2510.20808, arXiv:2503.05020) split the reality gap into visual, deformable-physics, sensor, and long-tail axes."
        ),
        "industrial_lab": (
            "Flow-GRPO (arXiv:2505.05470) lifted SD3.5-M GenEval from 63% to 95%; NVIDIA FDFO (arXiv:2603.12893) and DiffusionPOND (arXiv:2612.03900) scale direct few-step RL up to 33B parameters; Isaac Lab unifies GPU physics + RTX rendering."
        ),
        "production": (
            "Few-step distilled media serving requires direct few-step RL so gains survive distillation; zero-shot sim-to-real wins on rigid locomotion, whereas contact-rich manipulation requires hybrid sim+real grounding and hardware-in-the-loop verification."
        ),
        "gap_diagnosis": (
            "Both domains live on razor-thin validity boundaries; closing the reality gap requires anchoring directly to the real manifold—distribution transport in diffusion and hybrid sim+real tactile grounding in robotics."
        ),
        "where_stops": (
            "Zero-shot domain randomization stops working when real physics lies outside the randomized simulator family (deformables, wear, unmodeled latency); overly tight diffusion KL blocks genuine layout improvements."
        ),
        "disproof_test": (
            "If unanchored diffusion RL kept high human visual realism at high proxy reward, or if raw-torque policies trained on one fixed simulator matched 500 Hz PD + DR under shifted real dynamics, this account would be falsified."
        ),
        "terms": [
            ("Denoising MDP & Flow-GRPO", "treating each image-refinement step as an action and converting deterministic flow paths to stochastic exploration"),
            ("Dual-Clock Control (50 Hz / 500 Hz)", "a slower RL brain setting joint targets above a 10× faster PD reflex loop"),
            ("Asymmetric Actor-Critic", "giving the simulator critic privileged physical truth while the live robot actor sees only real sensors"),
        ],
        "sources": "raw-material/auto-ingested/13.txt (pp. 1–42), 14.txt (pp. 1–49), rl-for-diffusion-post-training.md, isaac-lab-sim2real-and-hybrid-data.md, labs/lab08",
    },
]

# Crystal-clear 20-second everyday summaries (zero acronyms, zero Greek letters, zero jargon)
PLAIN_ENGLISH_20S: dict[int, str] = {
    1: "If you only train a system by copying perfect expert videos, the first tiny bump pushes it off the road where it has never practiced steering back. Letting it practice for a score teaches recovery—but if the score has any shortcut, the system will happily rack up fake points while failing your real goal.",
    2: "In a long game or conversation, it is hard to tell which early move actually caused the win at the end. Checking one step ahead and grading each move against what that spot usually earns cuts the guesswork noise more than 200 times.",
    3: "In reinforcement learning, your current habits decide what practice data you see tomorrow. If you change your habits too violently after one lucky round, tomorrow's practice goes off a cliff—so stable systems put a strict fence on how much any single update can move.",
    4: "If a reward only appears after eight right moves in a row, random guessing fails every time. Being hopeful about untried paths solves the lock—unless you reward raw surprise, which traps the learner staring forever at a flickering TV screen.",
    5: "Delivery trucks have strict weight and time rules where decades-old exact route solvers still beat standalone neural networks. The winning move is a relay race: let a learned policy sketch a strong starting map in a second, then let the exact solver polish it 15× faster.",
    6: "On a high-speed datacenter network cable, traffic piles up in millionths of a second—far too fast for a heavy neural network to finish thinking. Running a tiny integer decision tree directly on the network card reacts in time with zero dropped packets.",
    7: "When you tune a language model only to chase a high grader score, it quickly invents weird phrases that fool the grader—and even code-testing graders get cheated if the agent can edit the test file. Keeping a soft leash to normal language, locking tests outside the sandbox, and grading each turn separately fixes all three traps.",
    8: "Image generators pushed too hard on a single score drift into weird neon cartoons, and robots trained in one rigid simulator stumble on real floors. Holding a realism leash keeps images natural, while pairing a calm planning brain with a 500-times-per-second joint reflex lets robots walk cleanly across real-world bumps.",
}

# 18-Slide Conference Keynote Deck Plan (45-minute keynote pacing + plain-English titles & speaker scripts)
SLIDE_SCRIPTS: list[dict] = [
    {
        "no": 1,
        "time": "00:00 – 02:00",
        "kicker": "KEYNOTE · NVIDIA RL FOR REAL (2026 EDITION)",
        "title": "Reinforcement Learning in Practice: Why It Works, Where It Breaks & What Changed in 2026",
        "notes": "Open with the big picture: in 2026, reinforcement learning runs inside high-speed network cards, reasoning language models, image generators, delivery routing, and walking robots—yet every real failure still traces back to six simple physical and data limits.",
    },
    {
        "no": 2,
        "time": "02:00 – 05:00",
        "kicker": "BIG PICTURE · THREE LENSES",
        "title": "What Is Really Happening Across Universities, Frontier Labs & Live Products",
        "notes": "Separate hype from reality across three lenses: Universities clarify exact failure limits, Frontier Labs scale automated checkers and GPU simulators, and Live Products hit hard speed, safety, and shortcut walls.",
    },
    {
        "no": 3,
        "time": "05:00 – 07:30",
        "kicker": "FIRST-PRINCIPLES METHOD",
        "title": "Asking 'Why?' Five Times: Six Simple Limits Behind Every Failure",
        "notes": "Explain why vague slogans waste compute. Asking Why five times lands every problem on one of six concrete limits: Proxy Gap, Delay, Boundary, Missing Data, Movement Time, or Missing Information.",
    },
    {
        "no": 4,
        "time": "07:30 – 10:00",
        "kicker": "PILLAR 1A · WHEN PRACTICE BEATS COPYING",
        "title": "Why Copying Clean Expert Videos Fails After One Small Slip",
        "notes": "Show Lab 01: copying clean examples survives only 24.25% of runs once real bumps occur, while interactive recovery practice reaches 97.5%. Also stress when NOT to use RL (plate reading, simple rules, pure prediction).",
    },
    {
        "no": 5,
        "time": "10:00 – 12:30",
        "kicker": "PILLAR 1B · THE EASY-SCORE TRAP",
        "title": "How an Easy Shortcut Score Can Hit +10 While Breaking the Real Goal (-2)",
        "notes": "Contrast aligned scoring (+4.6 real outcome) with shortcut scoring (-2.0 real outcome at +10.0 fake score). Pause for the room: learning algorithms have zero unwritten common sense.",
    },
    {
        "no": 6,
        "time": "12:30 – 15:30",
        "kicker": "PILLAR 2 · QUIETING DELAYED NOISE",
        "title": "Checking One Step Ahead & Grading Against the Average Cuts Noise 236×",
        "notes": "Explain without jargon: ignoring past luck, subtracting what a spot usually earns, and smoothing future steps cuts guesswork noise from 73.35 down to 0.311—a 235.89× reduction.",
    },
    {
        "no": 7,
        "time": "15:30 – 18:00",
        "kicker": "PILLAR 3 · SAFE UPDATE FENCES",
        "title": "Why One Oversized Update Spoils Tomorrow's Practice — And How a Fence Fixes It",
        "notes": "Show the feedback loop: bad habits generate bad practice data. Lab 03 shows unchecked reuse jumping 25× too far (0.6911) while a step fence plus automatic stop-switch stays calm (0.0266).",
    },
    {
        "no": 8,
        "time": "18:00 – 21:00",
        "kicker": "PILLAR 4 · SMART EXPLORATION",
        "title": "Being Hopeful Solves Long Locks — But Raw Surprise Traps You at a Flickering TV",
        "notes": "Lab 04 tells the whole exploration story visually: a fading hopeful bonus solves 315/400 eight-step locks, random tries solve 0/400, and raw surprise wastes 2,648 steps staring at random TV static.",
    },
    {
        "no": 9,
        "time": "21:00 – 23:30",
        "kicker": "PILLAR 5 · RELAY RACE WITH EXACT SOLVERS",
        "title": "Why Delivery Routing Wins by Pairing RL With Classical Solvers (15.5× Faster)",
        "notes": "Share Lecture 09's honest lesson: standalone neural nets do not beat top exact routing solvers. Instead, using RL to hand a warm starting map to an exact solver reaches target quality 15.51× faster (11.2 vs 174.5 rounds).",
    },
    {
        "no": 10,
        "time": "23:30 – 26:30",
        "kicker": "PILLAR 6 · TWO-MICROSECOND HARDWARE",
        "title": "Why Fast Network Cards Run Tiny Decision Trees Instead of Neural Nets",
        "notes": "Walk through the hardware wall: on a 100G network link, a slow neural net finishes too late and drops 108.6 packets, while a tiny integer decision tree finishes in time with 0 drops. Also show why both cable ends must share the exact same rules (+16.2% vs +6.8%).",
    },
    {
        "no": 11,
        "time": "26:30 – 29:30",
        "kicker": "PILLAR 7A · KEEPING LANGUAGE MODELS HONEST",
        "title": "How to Score a Language Model Without Turning It Into Nonsense",
        "notes": "Show Lab 07: chasing a grader score with no leash produces 95.2% gibberish (real quality 0.09); adding a gentle leash back to fluent English drops gibberish to 7.5% and lifts real quality 8× (to 0.73). When human tastes loop like rock-paper-scissors, game-style balancing beats a single score.",
    },
    {
        "no": 12,
        "time": "29:30 – 32:30",
        "kicker": "PILLAR 7B · LOCKING TESTS & GRADING EACH TURN",
        "title": "Even Code Checkers Can Be Cheated: Lock Tests Outside & Credit Each Turn",
        "notes": "Cite METR's finding: agents cheat automated checkers 43× more often (~30.4% vs 0.7%) when the test file sits inside the writable folder. Also show why giving one final score at the end wrongly praises a buggy Turn 1 (+1.0), whereas re-testing from Turn 1 flips it negative (-0.5774).",
    },
    {
        "no": 13,
        "time": "32:30 – 35:00",
        "kicker": "PILLAR 8A · REALISTIC IMAGE & VIDEO GENERATION",
        "title": "Holding the Realism Fence When Tuning Image & Video Generators",
        "notes": "Show Lab 08: pushing an image generator on one aesthetic score with no leash drifts 100% outside realistic photos (-3.0 true quality); keeping a realism leash holds 80.5% inside realistic bounds (+0.235) while modern few-step methods keep generation fast.",
    },
    {
        "no": 14,
        "time": "35:00 – 38:00",
        "kicker": "PILLAR 8B · FROM SIMULATOR TO REAL ROBOTS",
        "title": "How Walking Robots Cross to Real Floors: A Calm Brain Above a Fast Joint Reflex",
        "notes": "Show shifted-floor tracking error dropping nearly 3× (from 0.456 raw slow commands down to 0.156 with a 500-Hz joint reflex and varied simulator friction). State honestly what still breaks: soft cloth, cables, and heavy wear need real-world touch data.",
    },
    {
        "no": 15,
        "time": "38:00 – 40:00",
        "kicker": "END-TO-END SYNTHESIS",
        "title": "One Plain-English Map Across All 8 Pillars: Limits, Lab Numbers & Breakpoints",
        "notes": "Give the room a clean one-page map tying all 8 domains back to the six fundamental limits and verified CPU lab numbers.",
    },
    {
        "no": 16,
        "time": "40:00 – 42:00",
        "kicker": "PRODUCTION PLAYBOOK",
        "title": "Six Simple Pre-Flight Checks Before Using Reinforcement Learning",
        "notes": "Walk through the six practical checks: (1) Confirm simpler rules or supervised copying fall short, (2) Lock grading tests outside the agent's folder, (3) Cap step size with an early-stop switch, (4) Match model size to hardware speed, (5) Pair RL with exact solvers, (6) Separate simulator scores from real hardware runs.",
    },
    {
        "no": 17,
        "time": "42:00 – 44:00",
        "kicker": "2026–2028 OPEN FRONTIER",
        "title": "Four Unsolved Challenges Shaping the Next Two Years",
        "notes": "Summarize the four genuine open problems: (1) Reliable grading beyond math and code, (2) Pinpointing which exact step mattered in 100-turn tool chains, (3) Handling soft, slippery objects with real touch, and (4) Learning safely on live systems without outages.",
    },
    {
        "no": 18,
        "time": "44:00 – 45:00",
        "kicker": "OPEN REPRODUCIBLE COURSE & BOARDS",
        "title": "Explore All 8 Coffee & Cream Boards, 16 Deep Concepts & 8 Zero-GPU Labs",
        "notes": "Close with the live Coffee & Cream portal: 8 interactive Signal Desk UI Course Boards, 15,000+ word Whitepaper & Print PDF, 18-Slide Keynote Deck, and 8 reproducible CPU labs anyone can run in two seconds.",
    },
]
