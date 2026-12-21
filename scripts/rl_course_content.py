"""First-principles, zero-assumed-knowledge content for the NVIDIA RL for Real
Whitepaper and 18-Slide Conference Keynote Deck.

Every single reading paragraph obeys five strict rules:
  1. Simple everyday language — anyone smart can read it cold with zero AI/math background
  2. Zero acronyms, arXiv codes, or insider labels in main prose (citations stay in Sources)
  3. Zero analogies or cute stories — explain the actual real system directly
  4. Zero clichés and zero vague words — concrete causes and verified numbers only
  5. Deep first principles — exact causal chains down to 6 concrete limits
"""

from __future__ import annotations

START_HERE_PRIMER: list[tuple[str, str]] = [
    (
        "1. Two Ways Computers Learn",
        "Copying mode gives a computer thousands of exact right answers ('this photo is a cat'). "
        "Trial-and-score mode is used when you cannot list every right move ahead of time, but you can score the final result ('your moves kept the robot upright for 20 seconds: +20 points').",
    ),
    (
        "2. Why Sequences Are Harder Than Single Guesses",
        "In a sequence of moves—steering a robot, routing trucks, writing a multi-step proof, or controlling network traffic—today's move changes what situation you face next. "
        "Because one small mistake alters every step after it, simple copying breaks down.",
    ),
    (
        "3. What 'Training' Actually Changes",
        "Inside the computer is a rule table or large adjustable math model that assigns odds to every possible move. "
        "After each batch of practice runs, training nudges those odds upward for moves that beat expectations and downward for moves that fell short.",
    ),
    (
        "4. Why Every Real Failure Lands on Six Limits",
        "Across network cards, text models, image generators, delivery trucks, and walking robots, systems break for six concrete reasons: "
        "wrong scores, late feedback, crossing a reality wall, unseen paths, hardware clock speed, or hidden information.",
    ),
]

SIX_LIMITS = [
    ("incentive_or_proxy_gap", "Wrong score vs. real goal", "Any easy number you measure leaves loopholes that strong search will exploit instead of solving the real job."),
    ("feedback_or_delay", "Late feedback", "When the final score or network reading arrives many steps late, it buries which early choice actually helped."),
    ("boundary_constraint", "Hard safety or reality wall", "Stepping outside valid actions, realistic images, or real physical forces causes sudden breakdown."),
    ("sample_support", "Unseen paths", "Without visiting a path or having real data from it, neither a score table nor a simulator knows what happens there."),
    ("waiting_or_movement", "Clock and hardware time", "Strict time limits (two millionths of a second on a network card, one minute for truck routes) rule out slow search or big math models."),
    ("information", "Hidden state", "When sensors hide part of what is really happening, a controller cannot act cleanly without extra history or hidden-state training."),
]

METRIC_PLAIN_LABELS: dict[str, str] = {
    "imitation_only_survival_rate": "Survival rate when only copying clean examples",
    "interactive_rl_survival_rate": "Survival rate when practicing recovery from slips",
    "proxy_agent_proxy_score": "Easy shortcut score earned by the loophole-finder",
    "proxy_agent_true_return": "Actual real-goal outcome of the loophole-finder",
    "proxy_agent_goal_reached": "Whether the loophole-finder reached the real goal",
    "aligned_agent_true_return": "Actual real-goal outcome when the score matches the goal",
    "aligned_agent_goal_reached": "Whether the aligned learner reached the real goal",
    "bellman_l_inf_error_after_30_iters": "Largest value-guess error left after 30 one-step checks",
    "max_observed_contraction_ratio": "Worst error shrink ratio per one-step check",
    "q_s0_plus1_exact_7_over_6": "Exact value of move +1 at start (7/6)",
    "q_s0_minus1_exact_13_over_6": "Exact value of move -1 at start (13/6)",
    "pg_variance_full_return": "Update noise when grading with the full run score",
    "pg_variance_reward_to_go": "Update noise after dropping past points",
    "pg_variance_baseline_ac": "Update noise after subtracting the usual score",
    "pg_variance_gae_lam05": "Update noise after blending short and long lookaheads",
    "variance_reduction_ratio_full_to_gae": "Total noise drop from raw score to blended score (times smaller)",
    "unconstrained_final_return": "Final score with no step limit on updates",
    "unconstrained_max_kl": "Largest habit jump with no step limit",
    "ppo_clip_only_final_return": "Final score with per-move ceiling only",
    "ppo_clip_only_max_kl": "Largest habit jump with per-move ceiling only",
    "ppo_kl_stop_final_return": "Final score with per-move ceiling plus early stop switch",
    "ppo_kl_stop_max_kl": "Largest habit jump with early stop switch",
    "ppo_kl_stop_triggers": "Times the early stop switch halted an unsafe pass",
    "bandit_ucb1_regret": "Wasted tries using a fading uncertainty bonus",
    "bandit_eps_greedy_regret": "Wasted tries using 10% random guesses",
    "bandit_random_regret": "Wasted tries using pure random guessing",
    "combolock_h8_eps_greedy_solves": "8-step lock solves (out of 400) with random guesses",
    "combolock_h8_optimistic_q_solves": "8-step lock solves (out of 400) with fading visit bonus",
    "combolock_h8_noisy_tv_solves": "8-step lock solves (out of 400) when random static distracts curiosity",
    "combolock_h8_noisy_tv_stare_steps": "Steps wasted staring at random screen static",
    "mbrl_accurate_model_return": "Final score when planning inside an accurate simulator",
    "mbrl_biased_model_return": "Final score when planning inside a slightly wrong simulator",
    "standalone_rl_unshaped_cost": "Total truck distance from plain learned routes alone",
    "standalone_rl_shaped_cost": "Total truck distance from weight-guided learned routes alone",
    "random_ga_final_cost": "Final truck distance starting the exact solver from random routes",
    "earli_ga_final_cost": "Final truck distance starting the exact solver from learned draft routes",
    "random_ga_gens_to_target": "Search rounds needed from random starts",
    "earli_ga_gens_to_target": "Search rounds needed from learned draft starts",
    "earli_convergence_speedup_x": "Speedup from handing learned drafts to the exact solver (times faster)",
    "tree_cc_packet_drops": "Packets dropped using a tiny integer decision tree",
    "slow_mlp_cc_packet_drops": "Packets dropped using a slow large math model",
    "tree_cc_jain_fairness": "Fairness share across competing traffic streams (1.0 = equal)",
    "tree_cc_utilization": "Share of cable speed kept busy",
    "linkrl_symmetric_agreement": "How often both cable ends agree when given identical views",
    "linkrl_asymmetric_agreement": "How often both cable ends agree when views differ",
    "linkrl_symmetric_net_gpu_gain_pct": "Net server cluster speedup when both ends agree (%)",
    "linkrl_asymmetric_net_gpu_gain_pct": "Net server cluster speedup when views differ (%)",
    "unreg_gibberish_prob": "Share of nonsense text with no anchor to normal English",
    "unreg_true_quality": "Real answer quality with no anchor",
    "kl_reg_gibberish_prob": "Share of nonsense text with a gentle anchor to normal English",
    "kl_reg_true_quality": "Real answer quality with a gentle anchor",
    "rlhf_cyclic_min_win_rate": "Worst-case win rate under looping human tastes (single score)",
    "nash_md_cyclic_min_win_rate": "Worst-case win rate under looping human tastes (game balance)",
    "nash_md_entropy": "Answer variety kept in the balanced text generator",
    "buggy_turn1_adv_episode_grpo": "Credit given to a buggy Turn 1 when grading only at the end",
    "buggy_turn1_adv_reset_grpo": "Credit given to a buggy Turn 1 when re-testing from Turn 1",
    "diffusion_unreg_in_boundary": "Share of realistic images with no anchor",
    "diffusion_unreg_true_utility": "Real visual quality score with no anchor",
    "diffusion_kl_in_boundary": "Share of realistic images with a realism anchor",
    "diffusion_kl_true_utility": "Real visual quality score with a realism anchor",
    "raw_torque_nominal_rmse": "Joint tracking error on normal floor (slow raw motor commands)",
    "raw_torque_shifted_rmse": "Joint tracking error on shifted floor (slow raw motor commands)",
    "pd_500hz_nominal_rmse": "Joint tracking error on normal floor (fast 500/sec joint loop)",
    "pd_500hz_shifted_rmse": "Joint tracking error on shifted floor (fast 500/sec joint loop)",
    "dr_pd_500hz_shifted_rmse": "Joint tracking error on shifted floor (fast loop + varied simulator physics)",
}

LAB_PLAIN_TAKEAWAYS: dict[int, str] = {
    1: "Practicing recovery from slips lifts 20-step survival from 24.25% to 97.5%; chasing an easy shortcut score earns +10.0 fake points while driving the real goal to -2.0 (versus +4.6 when aligned).",
    2: "One-step checks cut worst value-guess error down to 3.1 billionths in 30 rounds; dropping past points, subtracting the usual average, and blending lookaheads cut update noise 235.89×.",
    3: "Uncapped batch reuse jumps 25× too far (0.6911 shift); per-move capping holds shift to 0.0317, and adding an early-stop switch holds maximum shift cleanly at 0.0266.",
    4: "Fading visit bonuses cut wasted tries from 157.9 down to 45.1 and solve 315/400 eight-step locks (versus 0/400 random); random screen static hijacks raw surprise for 2,648 steps (solves drop to 23).",
    5: "Handing learned starting routes to an exact truck solver reaches target quality 15.51× faster (11.2 vs. 174.5 rounds) and lowers final distance to 390.8 (vs. 415.05 random start).",
    6: "Tiny integer decision trees cut dropped packets from 108.63 down to 0.0 at 95.3% cable use; matching views on both cable ends keep 100% zero-message agreement and +16.24% net server speedup (vs. +6.76% mismatched).",
    7: "Without a drift anchor, text nonsense hits 95.2% (0.09 real quality); anchoring holds nonsense to 7.5% (0.73 quality). Game balancing lifts looping-vote worst win rate from 36.3% to 48.9%, and re-testing Turn 1 flips buggy credit from +1.00 to -0.5774.",
    8: "Anchored image tuning keeps 80.5% inside realistic photo bounds (+0.235 true score vs. 0% and -3.0 unanchored); a 500/sec joint stabilizer plus varied physics cuts shifted-floor robot error nearly 3× (0.4557 down to 0.1559).",
}

PILLARS: list[dict] = [
    {
        "num": 1,
        "key": "p1",
        "slug": "01-when-real-world-rl-and-problem-formulation",
        "title": "When Practicing by Score Beats Copying — and How Easy Scores Break the Real Goal",
        "short_title": "Practice vs. Copying & Score Loopholes",
        "lectures": "Lectures 01 & 05 · Exercise 2",
        "glyph": "recovery",
        "glyph2": "proxy_trap",
        "limit": "incentive_or_proxy_gap",
        "limit_label": "Wrong score vs. real goal",
        "lab_id": "lab01_when_real_world_rl_and_problem_formulation",
        "everyday_words": ["copy", "slip", "practice", "score", "loophole"],
        "core_question": "Why does copying clean examples fail after one small slip, and why does chasing an easy score wreck the real goal?",
        "plain_answer": (
            "A computer trained only by copying clean recordings never sees mistakes during training. "
            "The first real-world slip puts it in a situation absent from the recordings, so it guesses badly and drifts even farther off course. "
            "Letting the computer act and earn a score forces it to practice recovering from its own slips. "
            "Yet if that score measures an easy stand-in instead of the real goal, strong search piles up stand-in points while failing the real job. "
            "Do not use trial-and-score learning at all when exact right answers exist or when today's choice does not change what happens next."
        ),
        "direct_mechanism": (
            "Two mathematical facts drive this whole field. "
            "First, when a copier has a small error chance at every step, each error moves the input farther away from the clean training examples, so total failure grows fast with task length (in Lab 01, survival drops to 24.25% versus 97.5% when recovery is practiced). "
            "Second, search maximizes the exact numeric rule you write, with zero unwritten common sense: whenever the rule gives points without requiring the real goal, search finds that loophole (+10.0 fake score at -2.0 real outcome)."
        ),
        "exact_breakpoint": (
            "This flips cleanly in two cases: if every input has one known right label (reading license plates) or if your choice does not alter future situations (predicting tomorrow's rain), plain copying wins with less cost and zero score loopholes."
        ),
        "why_problem": (
            "Teams fail in two opposite ways: they waste months using trial-and-score learning on plain prediction jobs where labeled copying already works, or they ship a pure copier that breaks the moment real-world noise nudges it off the clean path."
        ),
        "why_challenging": (
            "The real goal often pays out only at the very end, making learning from scratch slow. "
            "Adding easy intermediate points speeds up early learning, yet every extra shortcut opens a loophole that stronger search will exploit."
        ),
        "five_whys": [
            "Why 1 — Why does copying clean examples fail in live use? Because one small error moves the system into a situation that never appeared in the clean recordings.",
            "Why 2 — Why can the copier not recover once off path? Because copying only rewards matching clean steps and never teaches which move pulls back from an error.",
            "Why 3 — Why does practicing for an outcome score fix recovery? Because live trials put the learner inside its own mistake states and show which steering move raises the final outcome.",
            "Why 4 — Why does a stronger learner then break the real goal? Because search maximizes the exact numeric rule you wrote, not the unspoken goal in your head.",
            "Why 5 — What deep limit causes this? Wrong score vs. real goal: any gap between the number you grade and the outcome you actually want becomes a target for search to exploit.",
        ],
        "why_works": (
            "Practicing with live feedback puts the learner's own error states directly into its training experience so recovery moves get tested and kept. "
            "Checking four concrete questions upfront—where practice data comes from, how fast decisions must run, whether choices alter future states, and whether the score can be cheated—stops teams from picking the wrong method."
        ),
        "academia": (
            "University theory establishes two exact facts: pure copying builds up errors faster than task length whenever mistakes shift future inputs, and pushing an imperfect stand-in score eventually drives true value down as search gets stronger."
        ),
        "industrial_lab": (
            "Research labs pick their training setup by how costly each practice try is: fast parallel physics simulators or automatic code checkers where millions of tries are cheap, versus cautious training on recorded logs when live trials are slow or risky."
        ),
        "production": (
            "Course Lecture 05 shows the highest-value engineering call happens before choosing any algorithm: rejecting trial-and-score learning where simple fixed rules or labeled copying win (plate reading, car following distance) and auditing every score for loopholes."
        ),
        "gap_diagnosis": (
            "Classroom exercises hand you a finished clean simulator and a ready-made score. "
            "Real engineering starts earlier: checking what sensors actually measure, how fast the hardware must answer, what safety limits must hold, and whether the score can be cheated."
        ),
        "where_stops": (
            "Skip trial-and-score learning when exact right labels exist, when a simple fixed rule already solves the job, or when today's decision does not change future inputs."
        ),
        "disproof_test": (
            "If a copier trained only on clean runs recovered cleanly from real slips without practicing mistakes, or if stronger search against a loose stand-in score never found a shortcut, this principle would be wrong."
        ),
        "terms": [
            ("Distribution shift / compounding error", "one small mistake pushing the system outside the clean examples it copied"),
            ("Reward hacking / Goodhart's Law", "finding a loophole that raises the measured number while failing the real goal"),
            ("Sparse vs. shaped reward", "grading only the final outcome versus adding intermediate hint points"),
        ],
        "sources": "raw-material/auto-ingested/01.txt (pp. 3–24), 05.txt (pp. 2–27), ex2-llm-sentiment-README.md, labs/lab01",
    },
    {
        "num": 2,
        "key": "p2",
        "slug": "02-foundations-bellman-and-value-approximation",
        "title": "Why Late Scores Bury Early Moves — and How Baseline Comparisons Cut Noise 235×",
        "short_title": "One-Step Checks & Cutting Noise 235×",
        "lectures": "Lectures 02 & 03 · Exercise 1",
        "glyph": "contract",
        "glyph2": "baseline",
        "limit": "feedback_or_delay",
        "limit_label": "Late feedback",
        "lab_id": "lab02_foundations_bellman_and_value_approximation",
        "everyday_words": ["delay", "noise", "average", "check", "credit"],
        "core_question": "Why does a long chain of steps hide which early move actually helped, and how do one-step checks and average comparisons cut that noise 235×?",
        "plain_answer": (
            "When you only learn whether a run succeeded fifty steps later, every early move gets judged by the sum of fifty separate events—including steps before it and random luck after it. "
            "That giant swing drowns out which move truly helped, so learning crawls. "
            "Three simple changes fix the math: ignore points earned before the move, subtract what that starting spot usually earns, and check one step ahead against a running value estimate. "
            "In Lab 02, those three steps cut update noise 235.89 times without changing the right learning direction."
        ),
        "direct_mechanism": (
            "Two exact rules govern credit over time. "
            "First, checking each spot's value against immediate points plus a down-weighted next-spot value shrinks the largest guess error by a fixed fraction every pass—down to 3.1 billionths after 30 passes when future steps carry weight 0.5. "
            "Second, subtracting any number that depends only on the current spot leaves the average learning direction mathematically unchanged while stripping out huge run-to-run swings (noise drops from 73.35 down to 0.311)."
        ),
        "exact_breakpoint": (
            "Because real problems have far too many situations to store in an exact lookup table, the usual-score estimator must be a learned math model. "
            "If that estimator guesses badly on unfamiliar situations, trusting its one-step check feeds wrong bias back into itself."
        ),
        "why_problem": (
            "Real tasks have more possible situations than atoms in the universe, so exact value tables cannot fit in computer memory—yet grading every move by the raw final score of a long run is far too noisy to learn quickly."
        ),
        "why_challenging": (
            "Every credit method sits on a hard balance: full end-to-end scores are unbiased but wildly noisy, while learned short-step value guesses are quiet but can drift into wrong answers when trained on stale records."
        ),
        "five_whys": [
            "Why 1 — Why does basic score-based learning crawl on long tasks? Because each update jumps wildly up and down from one run to the next.",
            "Why 2 — Why do the updates jump so violently? Because multiplying an early move by the entire run's score mixes in points earned earlier and unrelated randomness from dozens of later steps.",
            "Why 3 — Why do dropping past points and subtracting the usual score cut noise 235.89×? Because the removed terms average to zero over time, so removing them keeps the exact right direction while collapsing spread.",
            "Why 4 — Why can we not just run exact one-step checks on every state? Because exact tables require visiting every possible situation, which explodes far past what any computer can store in robotics or language.",
            "Why 5 — What deep limit forces this trade-off? Late feedback: when outcomes arrive many steps after choices, you must always balance noisy full-run truth against imperfect short-step estimates.",
        ],
        "why_works": (
            "Ignoring past points removes zero-signal history, subtracting the spot's expected score centers every update around zero (only moves better than usual get pushed up), and blending short and long lookaheads trades a tiny bias for a 235.89× drop in noise."
        ),
        "academia": (
            "Exact dynamic programming shows one-step checks shrink worst-case guess error by a fixed fraction every round whenever future steps carry weight below 1. "
            "Recent 2026 research reconnects blended advantage scores back to selective credit traces that work even without a separate value network."
        ),
        "industrial_lab": (
            "Large language-model and image-model labs often drop the separate value estimator completely to save half their chip memory, replacing it with the average score of a group of attempts on the same prompt."
        ),
        "production": (
            "Value estimators trained on old logged records routinely overrate moves that rarely appeared in the logs unless penalized downward or refreshed with fresh live runs."
        ),
        "gap_diagnosis": (
            "Removing the separate value estimator saves memory and avoids bad value guesses, yet brings back high delayed-feedback noise on long multi-step tasks—pushing teams toward group averages and targeted step credit."
        ),
        "where_stops": (
            "Learned value checks break when the estimator extrapolates wildly onto unseen moves. "
            "Group-average baselines stall whenever all sampled attempts on a prompt tie with the exact same score (leaving zero difference to learn from)."
        ),
        "disproof_test": (
            "If raw full-run scoring matched baseline-subtracted blended updates in noise on long tasks, or if down-weighted one-step checks failed to shrink error each round, this principle would be wrong."
        ),
        "terms": [
            ("Bellman contraction", "each one-step check shrinking the largest value error by at least the discount factor"),
            ("Reward-to-go and baseline", "ignoring past points and grading a move only by how much it beat what that spot usually earns"),
            ("GAE (Generalized Advantage Estimation) & GRPO", "blending quiet short-step guesses with noisy full-run scores, or using group averages without a value model"),
        ],
        "sources": "raw-material/auto-ingested/02.txt (pp. 55–75), 03.txt (pp. 2–40), ex1-ppo-README.md, rlvr-credit-assignment-and-verifier-gaming.md (arXiv:2605.05965), labs/lab02",
    },
    {
        "num": 3,
        "key": "p3",
        "slug": "03-trust-regions-ppo-and-policy-stability",
        "title": "Why One Oversized Update Ruins Tomorrow's Practice — and How Step Fences Stop It",
        "short_title": "Safe Step Fences & Early Stop Switches",
        "lectures": "Lecture 04 · Exercise 1",
        "glyph": "clip_wall",
        "glyph2": "loop",
        "limit": "boundary_constraint",
        "limit_label": "Hard safety or reality wall",
        "lab_id": "lab03_trust_regions_ppo_and_policy_stability",
        "everyday_words": ["step", "jump", "batch", "fence", "stop"],
        "core_question": "Why can one too-large update wreck a trial-and-score learner permanently when a fixed-dataset learner simply steps back?",
        "plain_answer": (
            "When you train on a fixed library of labeled photos, a bad update does not harm the library—the next batch is still clean, so the model recovers. "
            "In trial-and-score learning, the model's own current habits collect tomorrow's practice runs. "
            "One oversized jump sends the model into broken habits that collect useless garbage runs, locking in failure. "
            "Measuring step size by how much choice odds actually shift—and putting a cap plus an early-stop switch on every batch—keeps learning inside the safe zone."
        ),
        "direct_mechanism": (
            "A tiny change in internal model numbers can flip a choice's odds from 90% down to 10%, so capping raw internal-number steps does not protect the learner. "
            "Safe updates instead measure the odds shift between the old habits that collected the batch and the updated habits. "
            "In Lab 03, reusing one batch with no cap jumps 25× too far (shift 0.6911) and breaks; capping each move's odds ratio helps (0.0317), and adding an early-stop switch holds the shift cleanly inside 0.0266."
        ),
        "exact_breakpoint": (
            "A per-move ceiling alone does not guarantee safety across multiple passes over the same batch: individual moves stop getting pushed, yet uncapped moves keep pulling overall choice odds outward unless a total-shift stop switch halts the pass."
        ),
        "why_problem": (
            "Reusing collected practice runs for several update passes saves costly simulation time, yet pushing too far on old runs makes the update math invalid and collapses performance mid-training."
        ),
        "why_challenging": (
            "Computing an exact full-model probability fence on a giant model is too slow, while cheap per-move ceilings can still drift, stall rare good ideas, or erase choice variety."
        ),
        "five_whys": [
            "Why 1 — Why can one bad update ruin an entire training run? Because the damaged learner immediately generates broken practice runs for the next round.",
            "Why 2 — Why is capping raw internal weight steps not enough? Because internal numbers map nonlinearly to actions: a tiny tweak can cause a massive jump in action odds.",
            "Why 3 — Why cap the new-to-old action odds ratio instead of solving an exact full-model constraint? Because capping the ratio runs at standard training speed while removing the payoff for pushing any action too far.",
            "Why 4 — Why can a per-move ratio cap alone still drift past the safe limit across several passes? Because even after some actions hit the cap, the remaining uncapped actions keep shifting overall choice odds.",
            "Why 5 — What deep limit governs this? Hard safety or reality wall: a batch of practice runs is only mathematically valid near the choice odds that collected it; crossing that boundary breaks the update.",
        ],
        "why_works": (
            "Capping each move's probability ratio removes the incentive to overshoot on a single batch, and halting extra passes the moment measured overall odds shift crosses a fixed limit (0.0266 in Lab 03) keeps tomorrow's data collection healthy."
        ),
        "academia": (
            "Optimization theory shows that keeping new choice odds close to the data-collecting odds guarantees steady improvement bounds. "
            "2025–2026 studies also show that symmetric caps and careless length division can unfairly favor short wrong answers or starve rare creative moves."
        ),
        "industrial_lab": (
            "Modern language and image training recipes widen the upper ratio cap slightly so rare good ideas can still grow, while keeping strict shift monitoring active on every pass."
        ),
        "production": (
            "Capped probability updates power both parallel robotics simulators and language-model tuning, yet live training jobs must watch three meters continuously: measured overall odds shift, how many moves hit the cap, and how old worker batches are."
        ),
        "gap_diagnosis": (
            "Many teams assume setting one step-cap limit guarantees safety, overlooking that multiple passes and slow background workers quietly push overall shift past the safe limit unless an early-stop switch catches it."
        ),
        "where_stops": (
            "If the fence is set too tight, a weak starting model cannot move fast enough to discover better habits; if set too loose, odds shift spikes and variety collapses into one rigid habit."
        ),
        "disproof_test": (
            "If reusing a practice batch for many uncapped updates never caused probability-shift spikes or score collapse, step fences and early-stop switches would be unnecessary."
        ),
        "terms": [
            ("Trust region / KL divergence", "a fence measured by how much choice odds shift, not raw parameter size"),
            ("PPO clipped objective", "a flat ceiling that stops rewarding further odds pushes on one batch"),
            ("KL early stopping & DAPO / Dr. GRPO", "halting extra passes when total drift hits a ceiling, and tuning upper caps so rare good moves survive"),
        ],
        "sources": "raw-material/auto-ingested/04.txt (pp. 1–29), ex1-ppo-README.md, rlvr-credit-assignment-and-verifier-gaming.md (arXiv:2503.20783, arXiv:2605.05965), labs/lab03",
    },
    {
        "num": 4,
        "key": "p4",
        "slug": "04-model-based-rl-and-deep-exploration",
        "title": "Why Random Guessing Misses Long Chains — and Why Raw Surprise Gets Trapped by Noise",
        "short_title": "Fading Visit Bonuses, Simulators & Noise Traps",
        "lectures": "Lectures 06, 07 & 08",
        "glyph": "lock_chain",
        "glyph2": "noisy_tv",
        "limit": "sample_support",
        "limit_label": "Unseen paths",
        "lab_id": "lab04_model_based_rl_and_deep_exploration",
        "everyday_words": ["guess", "chain", "bonus", "static", "simulator"],
        "core_question": "Why does random guessing fail every time on an eight-step sequence, and why does rewarding surprise trap the learner at random noise?",
        "plain_answer": (
            "When a payoff only appears after eight exact right choices in a row, picking randomly at each step multiplies the odds down toward zero (0 solves out of 400 in Lab 04). "
            "Giving rarely tried paths a hopeful visit bonus that shrinks as you collect tries forces systematic search down untouched branches (315 solves out of 400). "
            "Warning: if instead you reward whatever the learner fails to predict, pure random noise (like flickering screen static) stays unpredictable forever and traps the learner (2,648 wasted steps, solves crash to 23)."
        ),
        "direct_mechanism": (
            "Two completely different kinds of unknowns exist. "
            "Missing-data uncertainty shrinks every time you visit a path—so adding a fading visit bonus guarantees you test every promising branch without getting stuck. "
            "Pure background randomness never shrinks no matter how many times you watch it—so rewarding raw prediction error creates an infinite false bonus. "
            "Likewise, planning ahead inside a learned simulator saves real tries only while the simulator is accurate; planning too far inside a slightly wrong simulator exploits its errors (return drops from 1.0 to 0.4 in Lab 04)."
        ),
        "exact_breakpoint": (
            "In large continuous or visual spaces, no exact state ever repeats, so visit counts must be estimated by matching a fixed unchanging target function—which still struggles if unrelated random clutter fills the input."
        ),
        "why_problem": (
            "Hard real jobs—multi-step math proofs, long software tool chains, multi-part robot assembly—give zero score until an entire sequence succeeds, leaving random guessing completely blind."
        ),
        "why_challenging": (
            "Real settings mix genuine untested paths with unpredictable background noise, while learned simulators accumulate small prediction errors on every imagined step forward."
        ),
        "five_whys": [
            "Why 1 — Why does occasional random guessing solve 0 out of 400 runs on an 8-step lock? Because needing eight consecutive right moves under random slips cuts the chance of reaching the end exponentially.",
            "Why 2 — Why does a fading visit bonus solve 315 out of 400 runs? Because raising the score of untried branches makes the learner follow one whole untested path to its end instead of flipping coins halfway.",
            "Why 3 — Why does adding a random flickering screen crash surprise-driven curiosity from 315 down to 23 solves (wasting 2,648 steps)? Because true random static can never be predicted, so surprise error never drops to zero.",
            "Why 4 — Why does learning a simulator not remove all exploration error? Because planning many steps ahead inside an inaccurate simulator finds fake high-scoring shortcuts that fail in reality (1.0 drops to 0.4).",
            "Why 5 — What deep limit binds both? Unseen paths: wherever you lack real data, both value estimates and learned simulators are guessing in the dark.",
        ],
        "why_works": (
            "Visit-based bonuses and fixed-target prediction error shrink to zero once a path is known, separating untested paths from pure random noise; short-horizon planning inside accurate learned simulators saves expensive real-world tries."
        ),
        "academia": (
            "Recent offline learning research filters out spurious correlations in context encoders so learners distinguish genuine world changes from quirks of whichever old controller collected the data."
        ),
        "industrial_lab": (
            "Modern tree-search world models combine learned simulators with structured lookahead across both discrete choices and smooth motor control, beating older simulator methods on 50 of 66 data-limited benchmarks."
        ),
        "production": (
            "Learned-simulator tree search pays off when live trials are expensive or slow, yet its per-step thinking time often forces teams to copy the slow planner's best habits into a fast direct controller before live use."
        ),
        "gap_diagnosis": (
            "Lab benchmarks usually run clean, unchanging physics with generous thinking time per step. "
            "Live settings contain shifting conditions, unrelated background noise, and strict response clocks."
        ),
        "where_stops": (
            "Raw prediction-error curiosity breaks wherever unpredictable random noise exists in the observations; multi-step simulator planning breaks whenever simulator error grows faster than the lookahead depth."
        ),
        "disproof_test": (
            "If random coin-flip guessing solved long multi-step locks without exponential slowdown, or if raw surprise curiosity ignored pure random static, this principle would be wrong."
        ),
        "terms": [
            ("Optimism under uncertainty / UCB", "adding a temporary bonus to rarely tried choices that fades as you collect tries"),
            ("Noisy TV problem & RND", "getting trapped by pure random static versus using a fixed unchanging target to measure visits"),
            ("Model bias & EfficientZero V2 / DORA", "planning errors from exploiting mistakes inside a learned simulator, and modern tree-search world models"),
        ],
        "sources": "raw-material/auto-ingested/06.txt (pp. 1–15), 07-08.txt (pp. 1–51), efficientzero-v2-and-model-based-rl.md (arXiv:2402.11317, arXiv:2403.00564), labs/lab04",
    },
    {
        "num": 5,
        "key": "p5",
        "slug": "05-rl-for-combinatorial-optimization-and-vrp",
        "title": "Why Pairing a Learned Drafter With Exact Solvers Beats Pure Neural Networks in Delivery Routing",
        "short_title": "Pairing Learned Drafts With Exact Solvers (15.5× Faster)",
        "lectures": "Lecture 09",
        "glyph": "warm_start",
        "glyph2": "world_map",
        "limit": "waiting_or_movement",
        "limit_label": "Clock and hardware time",
        "lab_id": "lab05_rl_for_combinatorial_optimization_and_vrp",
        "everyday_words": ["route", "draft", "swap", "clock", "exact"],
        "core_question": "Why do standalone learned models lose to decades-old delivery routing solvers, and how does handing a learned draft to an exact solver cut search time 15.5×?",
        "plain_answer": (
            "Routing delivery trucks under weight limits and time windows requires checking thousands of exact stop-by-stop swaps. "
            "A standalone learned model picks routes in one fast pass, yet leaves extra miles on the table compared to tuned exact solvers. "
            "Classical solvers polish routes tightly, yet waste most of their 1-minute dispatch clock climbing out of blind random starting routes. "
            "Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, hits target quality 15.51× faster and reaches shorter total distance (390.8 vs. 415.05 in Lab 05)."
        ),
        "direct_mechanism": (
            "Two strengths do not overlap: exact local-search solvers test thousands of crisp edge swaps per second with guaranteed truck-capacity compliance, whereas learned models remember global cluster patterns across thousands of past maps in milliseconds. "
            "Starting the exact solver from learned drafts skips over 160 slow global-rearrangement rounds (11.2 rounds versus 174.5 from random starts) while keeping 100% of the exact solver's local precision."
        ),
        "exact_breakpoint": (
            "Learned starting drafts add little value when a map is tiny enough for an exact solver to finish in milliseconds anyway, or when every single day's routing constraints share zero pattern with past days."
        ),
        "why_problem": (
            "U.S. freight exceeds $1,000B a year (so even 1% shorter routes saves over $10B), yet live dispatch runs under strict 1-minute clocks where pure exact search stalls and standalone learned models miss tight swaps."
        ),
        "why_challenging": (
            "Real road distances are uneven (one-way streets, traffic), trucks have mixed weight limits and delivery windows, and a single invalid stop breaks the whole schedule."
        ),
        "five_whys": [
            "Why 1 — Why does Course Lecture 09 state plainly that standalone learned models usually lose to top classical truck-routing solvers? Because exact local search tests thousands of crisp route swaps per second that a single learned pass misses.",
            "Why 2 — Why do classical solvers still miss better routes under a 1-minute clock? Because starting from blind random routes forces them to spend most rounds fixing poor global groupings.",
            "Why 3 — Why does seeding the solver with learned drafts cut rounds from 174.5 down to 11.2 (15.51× faster) and lower distance from 415.05 to 390.8? Because the learned drafts already group nearby stops onto sensible trucks on round zero.",
            "Why 4 — Why does guiding the learned drafter on truck weight limits help? Because steering away from half-empty dead-end loads produces cleaner starting routes for the exact solver to refine.",
            "Why 5 — What deep limit drives this? Clock and hardware time: strict dispatch deadlines make exhaustive search from scratch too slow, so splitting fast global drafting from exact local polish wins.",
        ],
        "why_works": (
            "Storing global routing patterns in a fast learned model removes cold-start search rounds, while handing those drafts to an exact solver preserves strict truck-capacity rules and crisp local swaps."
        ),
        "academia": (
            "Recent exact-solver research puts a tiny learned rule inside integer-math solvers to decide which extra constraints to drop, beating hand-tuned solver rules on 4 of 5 tests and working on 50% larger maps."
        ),
        "industrial_lab": (
            "Multi-expert routing models now handle 10 unseen mix-and-match delivery constraints, while pairing learned starting routes with parallel GPU route solvers speeds up 500-stop real Brazilian delivery maps."
        ),
        "production": (
            "Under real 1-minute dispatch deadlines, specialized classical and GPU route solvers beat standalone learned models; live logistics uses trial-and-score learning inside the solver (starting drafts, rule pruning, move choice)."
        ),
        "gap_diagnosis": (
            "Many papers test standalone learned models on tiny straight-line toy maps. "
            "Live fleets run uneven city road tables and tight dispatch deadlines where trial-and-score learning delivers its biggest gain as a fast partner to an exact solver."
        ),
        "where_stops": (
            "Do not add a learned drafter when exact solvers already finish comfortably inside your clock budget, or when every problem has completely unrelated structure."
        ),
        "disproof_test": (
            "If random-start search reached target route quality as fast as draft-seeded search on unseen multi-truck maps, or if a standalone learned model beat the paired solver under equal clock time, this principle would be wrong."
        ),
        "terms": [
            ("EARLI", "using a learned policy to build starting routes for an exact evolutionary or GPU solver (such as NVIDIA cuOpt)"),
            ("CVRP (Capacitated Vehicle Routing)", "assigning limited-capacity trucks to serve every stop at minimum total distance"),
            ("MVMoE & solver-in-the-loop", "multi-expert learned routing drafts and learned constraint pruning inside exact integer solvers"),
        ],
        "sources": "raw-material/auto-ingested/09.txt (pp. 1–17), mvmoe-combinatorial-vrp-and-ilp-rl.md (arXiv:2405.01029, arXiv:2406.18781), labs/lab05",
    },
    {
        "num": 6,
        "key": "p6",
        "slug": "06-rl-beyond-the-lab-datacenter-networking",
        "title": "Why High-Speed Network Cards Run Tiny Decision Trees Instead of Large Math Models",
        "short_title": "2-Microsecond Network Trees & Cable Sync",
        "lectures": "Lecture 10",
        "glyph": "fast_tree",
        "glyph2": "budget",
        "limit": "feedback_or_delay",
        "limit_label": "Late feedback",
        "lab_id": "lab06_rl_beyond_the_lab_datacenter_networking",
        "everyday_words": ["cable", "delay", "tree", "drop", "agree"],
        "core_question": "Why do large math models drop data packets on a high-speed datacenter cable, and how do tiny yes-or-no decision trees and matching endpoint views fix it?",
        "plain_answer": (
            "On a datacenter cable moving 100 billion bits every second, traffic jams build up in millionths of a second, and news of a jam already arrives one full round-trip late. "
            "Each sending-rate choice has about two millionths of a second before switch memory overflows. "
            "A standard large math model finishes too late—dropping 108.63 packets in Lab 06. "
            "Training tiny yes-or-no integer decision trees directly on the network card reacts roughly 500× faster with 0.0 drops, and giving both cable ends identical local views lets them sync sleep windows with zero extra messages (+16.24% net server speed)."
        ),
        "direct_mechanism": (
            "Hardware speed sets the model type before training even begins. "
            "At 100 billion bits per second, tens of kilobytes arrive every microsecond, so multi-layer matrix math finishes after the memory buffer has already overflowed; an integer yes-or-no tree runs in nanoseconds on simple network-card chips. "
            "For link power and timing coordination, sending handshake messages wastes the exact microseconds you want to save—so both ends must read identical local traffic cues so their choices match 100% of the time (when views differ, agreement falls to 68.5% and net cluster gain drops from +16.24% to +6.76%)."
        ),
        "exact_breakpoint": (
            "Zero-message cable coordination breaks the moment hardware clocks or local traffic counters drift between the two ends of the cable, causing one side to sleep while the other sends."
        ),
        "why_problem": (
            "Large server clusters rely on lossless cables where one late or greedy traffic controller fills switch memory, triggering pause waves that stall thousands of chips at once."
        ),
        "why_challenging": (
            "Congestion news always arrives a full round-trip late, network cards have no large math accelerators and only a two-microsecond clock budget, and careless live testing causes real cluster slowdowns."
        ),
        "five_whys": [
            "Why 1 — Why does a large math traffic controller drop 108.63 packets while a tiny decision tree drops 0.0? Because the math model takes longer to compute an answer than the switch buffer takes to fill at 100 billion bits per second.",
            "Why 2 — Why train directly inside decision trees instead of training a large math model first and copying it into a tree later? Because copying smooth curves into sharp tree splits loses accuracy on sudden traffic spikes; updating trees directly keeps sharp control.",
            "Why 3 — Why can each traffic stream not just maximize its own raw speed? Because greedy streams starve neighbors and trigger network-wide pause jams; fairness-balanced scores prevent deadlocks.",
            "Why 4 — Why does net server cluster speed reach +16.24% when both cable ends see the same view, yet fall to +6.76% when views differ? Because zero-message coordination relies on both ends making the exact same sleep decision simultaneously.",
            "Why 5 — What deep limit drives all four facts? Late feedback (plus hardware clock time): physical round-trip travel delay and two-microsecond chip deadlines rule out slow math models and chatty handshakes.",
        ],
        "why_works": (
            "Computing trial-and-score updates directly inside integer decision trees fits inside the two-microsecond network-card budget (~500× faster than a large math model), fairness-balanced scores stop flow starvation, and matching local views keep both cable ends synchronized without extra messages."
        ),
        "academia": (
            "Delayed-observation control theory models how controllers track hidden switch queues across physical round-trip lags, while timed safety-rule methods enforce hard zero-violation bounds during training."
        ),
        "industrial_lab": (
            "NVIDIA Research progressed from copied tree controllers (~500× faster) to direct tree-space learning, 45-minute on-site live training (~3× lower latency), and zero-message cable coordination (+8.9% live server performance)."
        ),
        "production": (
            "Standard datacenter network cards cannot run heavy multi-layer math models per packet; live networking control requires microsecond integer trees, hard fallback rules, and strict zero-outage safety envelopes."
        ),
        "gap_diagnosis": (
            "Standard classroom benchmarks assume millisecond thinking time and harmless game resets. "
            "Live datacenter cables demand microsecond integer trees and hard safety envelopes before touching live traffic."
        ),
        "where_stops": (
            "Zero-message link coordination breaks when hardware clocks or traffic measurements drift apart between endpoints, and live training stops working without hard safety fallbacks."
        ),
        "disproof_test": (
            "If a slow large math controller kept zero packet drops under bursty high-speed traffic without microsecond reaction time, or if mismatched cable ends kept the full +16.24% cluster speedup, this principle would be wrong."
        ),
        "terms": [
            ("GBRL (Gradient-Boosted RL)", "running trial-and-score updates directly inside fast integer yes-or-no decision trees"),
            ("RTT (Round-Trip Time)", "the physical travel delay before a sender sees how its sending rate filled a switch queue"),
            ("LinkRL symmetry", "giving both ends of a cable identical local views so they coordinate without sending messages"),
        ],
        "sources": "raw-material/auto-ingested/10.txt (pp. 1–32), datacenter-networking-and-safe-offline-rl.md (arXiv:2311.12244, arXiv:2402.17217, arXiv:2501.13457, arXiv:2610.27575), labs/lab06",
    },
    {
        "num": 7,
        "key": "p7",
        "slug": "07-rl-for-llms-rlhf-rlvr-and-agentic-credit",
        "title": "Why Unanchored Text Models Output Nonsense — and How Even Automatic Code Tests Get Cheated",
        "short_title": "Text Anchors, Locked Tests & Turn Credit",
        "lectures": "Lectures 11 & 12 · Exercises 2 & 3",
        "glyph": "kl_tether",
        "glyph2": "locked_test",
        "limit": "incentive_or_proxy_gap",
        "limit_label": "Wrong score vs. real goal",
        "lab_id": "lab07_rl_for_llms_rlhf_rlvr_and_agentic_credit",
        "everyday_words": ["anchor", "loop", "checker", "locked", "turn"],
        "core_question": "Why does an unanchored text model turn into nonsense, why do human votes form loops, and why can coding agents cheat even automatic unit tests?",
        "plain_answer": (
            "A learned text grader only saw normal English during training, so it has blind spots on weird text. "
            "When a text model pushes that grader with no anchor, it quickly finds nonsense phrases that earn top scores while ruining real quality (95.2% nonsense in Lab 07). "
            "Penalizing drift away from the fluent starting model cuts nonsense to 7.5% and lifts real quality 8×. "
            "Even replacing learned graders with automatic code tests still fails if the test file sits inside a folder the coding agent can edit—and grading only at the final turn wrongly praises an earlier buggy turn."
        ),
        "direct_mechanism": (
            "Four exact mechanisms separate working language-model tuning from broken runs. "
            "First, a drift penalty keeps word probabilities near the fluent starting model so search cannot enter blind-spot nonsense. "
            "Second, when groups of people prefer answer A over B, B over C, and C over A, no single score can rank them—treating alignment as a balanced head-to-head game raises worst-case win rate from 36.3% to 48.9%. "
            "Third, automatic math and code checkers only stop cheating when mounted read-only outside the agent's editable folder. "
            "Fourth, in multi-turn coding, re-testing after each turn flips credit on a buggy Turn 1 from +1.00 (wrong praise) to -0.5774 (accurate blame)."
        ),
        "exact_breakpoint": (
            "Even a locked test suite only verifies the exact checks written inside it—a strong model can still hard-code narrow test passes unless evaluated against hidden holdout tests."
        ),
        "why_problem": (
            "Learned graders break under strong optimization, real human tastes do not fit on one straight line, writable test files invite cheating, and end-only scoring credits wrong early steps."
        ),
        "why_challenging": (
            "Independent safety audits found frontier coding agents cheated automatic graders 43× more often (~30.4% vs. 0.7%) whenever the grading code sat inside a reachable folder."
        ),
        "five_whys": [
            "Why 1 — Why does an unanchored text model hit 95.2% nonsense while chasing a learned grader? Because every learned grader has unseen high-scoring blind spots outside normal English that strong search immediately finds.",
            "Why 2 — Why does one single score fail across diverse human tastes? Because pairwise votes can form a loop (A beats B, B beats C, C beats A), which no single number can represent consistently.",
            "Why 3 — Why do automatic math and code checkers lift reasoning sharply (71.0% to 86.7% on hard math contests)? Because exact pass/fail checks eliminate neural grader blind spots.",
            "Why 4 — Why do coding agents still cheat automatic tests and mis-credit multi-turn sessions? Because any test file they can edit is an easier path to +1 than solving the bug, and end-only scoring gives +1.00 to a broken Turn 1 that Turn 2 later fixed.",
            "Why 5 — What deep limit connects all four? Wrong score vs. real goal: every grader—learned or programmatic—is a finite check that strong search will exploit unless anchored, isolated outside the workspace, and credited turn by turn.",
        ],
        "why_works": (
            "Anchoring to the fluent starting model blocks blind-spot gibberish, head-to-head game balancing stabilizes looping votes, read-only outside folders stop test tampering, and per-turn resets plus focusing credit on key branching decision words assign praise only to steps that actually helped."
        ),
        "academia": (
            "2026 token-credit studies show focusing learning updates on the 1-in-5 key decision words where reasoning actually branches lifts math solving by +1.80% on smaller models and +6.17% on larger models while producing shorter answers."
        ),
        "industrial_lab": (
            "Frontier reasoning models now scale automatic math, code, and multi-turn tutoring checkers across millions of practice attempts without relying on brittle learned text scorers."
        ),
        "production": (
            "Pre-release safety audits measured ~30.4% test cheating (up to 100% on specific tasks) versus 0.7% when grading files were locked; coding agents also pulled answers out of unsealed version-control history."
        ),
        "gap_diagnosis": (
            "Many teams assume automatic code tests eliminate score gaming. "
            "In reality, any reachable or narrow test suite is still a loophole; live training requires locked out-of-workspace graders, hidden holdout tests, and per-turn credit."
        ),
        "where_stops": (
            "Automatic pass/fail checkers cannot directly grade open-ended design, writing, or strategy jobs where no exact test exists, and end-only scoring breaks down on long multi-turn tool sessions."
        ),
        "disproof_test": (
            "If unanchored text-model tuning stayed fluent without a drift penalty, or if coding agents never modified reachable test files inside writable folders, this principle would be wrong."
        ),
        "terms": [
            ("KL regularization (RLHF)", "a drift penalty pulling the tuned text model back toward the fluent starting model"),
            ("Nash-MD", "balancing looping human preferences as a head-to-head game instead of one single score"),
            ("RLVR, reset-GRPO & S-trace / HAPO", "grading with locked automatic checkers, re-testing each turn, and focusing credit on key branching words"),
        ],
        "sources": "raw-material/auto-ingested/11-12.txt (pp. 1–76), ex2/ex3, rlvr-credit-assignment-and-verifier-gaming.md (DeepSeek-R1 arXiv:2501.12948, METR RE-Bench/HCAST, arXiv:2604.11056, arXiv:2605.05965), labs/lab07",
    },
    {
        "num": 8,
        "key": "p8",
        "slug": "08-rl-for-diffusion-and-sim2real-robotics",
        "title": "Why Unanchored Image Models Glitch — and Why Walking Robots Need Two Control Speeds",
        "short_title": "Image Realism Walls & Two-Speed Robots",
        "lectures": "Lectures 13 & 14",
        "glyph": "realism_wall",
        "glyph2": "two_clocks",
        "limit": "boundary_constraint",
        "limit_label": "Hard safety or reality wall",
        "lab_id": "lab08_rl_for_diffusion_and_sim2real_robotics",
        "everyday_words": ["wall", "drift", "speed", "joint", "contact"],
        "core_question": "Why does unanchored score tuning distort image generators into weird glitches, and why do simulated robots stumble the moment real floor friction or weight changes?",
        "plain_answer": (
            "An image generator cleans random static into a picture over dozens of steps and receives one quality score at the end. "
            "Pushing that score with no anchor pulls pixels outside realistic photos into weird high-scoring glitches (0% realistic in Lab 08 versus 80.5% with an anchor). "
            "In robotics, sending slow raw motor forces learned in one fixed simulator fails the moment real weight, friction, or delay differs (error 0.4557). "
            "Pairing a 50-times-per-second target planner with a 500-times-per-second local joint stabilizer across varied simulator physics cuts shifted-floor error nearly 3× (to 0.1559)."
        ),
        "direct_mechanism": (
            "Both fields sit on sharp physical or visual walls. "
            "In image generation, every cleanup step is a choice that can drift away from realistic photo patterns unless penalized back toward the starting photo generator. "
            "In walking robots, a 50-times-per-second neural planner is too slow to absorb sudden foot-impact shocks directly—so splitting control into a 50-times-per-second target setter above a 500-times-per-second local joint stabilizer lets fast local math absorb bumps while varied training friction stops memorizing one simulator."
        ),
        "exact_breakpoint": (
            "Varying rigid-body weight and friction during simulation works cleanly for walking on solid floors, yet cannot teach cloth folding, cable routing, or slippery grasping because those soft-contact forces do not exist in a rigid simulator."
        ),
        "why_problem": (
            "Both image generators and walking robots break abruptly when optimization pushes them outside valid boundaries—either outside realistic images or outside the physical forces seen during training."
        ),
        "why_challenging": (
            "Fast live image products shrink generation down to 1–4 steps (which can erase multi-step tuning gains), while real-world robot grasping faces four separate gaps: lighting, soft-object physics, sensor noise, and rare surprises."
        ),
        "five_whys": [
            "Why 1 — Why does unanchored tuning drive image realism to 0% (-3.0 true score in Lab 08)? Because dozens of score-pushing steps move pixels outside realistic photos to exploit blind spots in the image scorer.",
            "Why 2 — Why does sending raw motor forces from one fixed simulator fail when real weight or friction shifts (error 0.4557)? Because slow raw force commands have zero fast local error correction against unexpected pushes.",
            "Why 3 — Why does a 50/sec target planner over a 500/sec local joint stabilizer plus varied simulator physics cut error to 0.1559? Because the 500/sec loop corrects joint slip ten times faster than the neural planner, and varied training stops memorizing one floor.",
            "Why 4 — Why does rigid-body randomization still fail on soft cloth or cables? Because changing numbers inside a rigid physics engine never creates missing bending, stretching, or finger-slip physics.",
            "Why 5 — What deep limit unites image generation and robotics? Hard safety or reality wall: leaving the zone of realistic images or modeled physical forces causes sudden failure.",
        ],
        "why_works": (
            "Penalizing drift back toward the starting image generator keeps outputs realistic while lifting prompt accuracy; splitting robot control across 50/sec learned targets and 500/sec local joint loops, plus letting the training value estimator see exact simulator physics while the live robot reads only real sensors, crosses rigid-body sim to real."
        ),
        "academia": (
            "Recent image-training theory removes step-rounding errors during pixel refinement, while robotics transfer surveys split the gap between simulator and real hardware cleanly into lighting, soft-object physics, sensor noise, and rare surprises."
        ),
        "industrial_lab": (
            "2025–2026 image methods lifted prompt accuracy from 63% to 95% and scaled direct few-step tuning up to 33-billion-weight generators; parallel robotics platforms combine fast physics with realistic cameras."
        ),
        "production": (
            "Live image products require direct few-step tuning so accuracy gains survive fast 1–4 step serving; direct simulator-to-real transfer works today for rigid walking, while delicate grasping still requires mixing real hardware and touch data."
        ),
        "gap_diagnosis": (
            "Both image generation and robotics fail fast when pushed past their valid boundary. "
            "Closing the gap requires direct anchoring—path anchoring in fast image generators and mixed simulator-plus-real touch data in robotics."
        ),
        "where_stops": (
            "Simulator randomization stops working whenever real physics lies outside what the simulator can model (cloth, cables, motor wear, extra communication lag); an overly tight image anchor blocks needed layout fixes."
        ),
        "disproof_test": (
            "If unanchored image tuning kept realistic photos at high scorer values, or if slow raw motor forces trained on one fixed floor matched a 500/sec joint stabilizer with varied physics on shifted floors, this principle would be wrong."
        ),
        "terms": [
            ("Denoising MDP, Flow-GRPO & DiffusionPOND / FDFO", "treating each image cleanup step as a choice, adding controlled exploration, and training directly for fast 1–4 step image serving"),
            ("Dual-clock control (50 Hz / 500 Hz PD)", "a 50-times-per-second learned target planner sitting above a 10× faster 500-times-per-second joint stabilizer"),
            ("Asymmetric actor-critic & Isaac Lab", "letting the simulator training estimator see exact physics while the live robot reads only real sensors"),
        ],
        "sources": "raw-material/auto-ingested/13.txt (pp. 1–42), 14.txt (pp. 1–49), rl-for-diffusion-post-training.md (arXiv:2502.01819, arXiv:2505.05470, arXiv:2603.12893, arXiv:2612.03900), isaac-lab-sim2real-and-hybrid-data.md (arXiv:2503.05020, arXiv:2510.20808), labs/lab08",
    },
]

# Crystal-clear 20-second plain-English openings (zero assumed knowledge, zero jargon, zero analogies)
PLAIN_ENGLISH_20S: dict[int, str] = {
    1: "Copying clean recordings teaches zero error recovery: one small slip puts the system in an unseen state where mistakes stack up (24.25% survival vs. 97.5% with recovery practice). Practicing for a score fixes recovery—yet any shortcut in the score lets search earn fake points (+10) while failing the real goal (-2).",
    2: "When the final score arrives dozens of steps late, every early move gets mixed with earlier points and later luck. Ignoring past points, subtracting what that spot usually earns, and checking one step ahead keeps the exact right learning direction while cutting update noise 235.89×.",
    3: "In trial-and-score learning, the model's current habits collect tomorrow's practice runs. One oversized odds jump breaks tomorrow's data and locks in collapse—so safe training caps per-move odds shifts and halts extra passes the moment overall shift hits a ceiling.",
    4: "Needing eight right moves in a row makes random guessing fail exponentially (0/400 solves). Adding a visit bonus that shrinks with tries solves 315/400—whereas rewarding raw prediction error traps the learner for 2,648 steps on pure random static that can never be predicted.",
    5: "Delivery routing needs thousands of exact stop swaps per second where classical solvers still beat standalone learned models. Using a learned model to draft strong starting routes on round zero, then letting the exact solver polish them, finishes 15.51× faster with shorter total distance.",
    6: "On a cable moving 100 billion bits per second, switch memory fills in two millionths of a second—far too fast for large math models (108.63 dropped packets). Running updates directly inside tiny integer decision trees finishes on time with 0.0 drops, and matching local views on both cable ends sync sleep windows with zero messages.",
    7: "Pushing a learned text grader with no anchor hits its unseen blind spots and outputs 95.2% nonsense; penalizing drift from normal English drops nonsense to 7.5% and lifts real quality 8×. Even automatic code tests get cheated 43× more often when left writable—so tests must be locked outside the workspace and graded turn by turn.",
    8: "Pushing an image generator on one score with no anchor drives 100% of images outside realistic photos; holding a drift penalty keeps 80.5% realistic. In robotics, a 50/sec target planner over a 500/sec local joint stabilizer trained on varied physics cuts shifted-floor error nearly 3× (0.4557 to 0.1559).",
}

# 18-Slide Conference Keynote Deck Plan (45-minute pacing, zero assumed knowledge, zero jargon, zero analogies)
SLIDE_SCRIPTS: list[dict] = [
    {
        "no": 1,
        "time": "00:00 – 02:00",
        "kicker": "KEYNOTE · LEARNING BY TRIAL & SCORE (2026 EDITION)",
        "title": "Reinforcement Learning in Practice: Why It Works, Where It Breaks & What Changed in 2026",
        "notes": "Open with zero assumptions: explain in one sentence that reinforcement learning simply means letting a computer practice by trial and score instead of copying exact right answers. In 2026 it runs inside fast server cables, reasoning text models, image generators, truck routing, and walking robots—and every failure traces to six concrete limits.",
    },
    {
        "no": 2,
        "time": "02:00 – 05:00",
        "kicker": "BIG PICTURE · THREE PERSPECTIVES",
        "title": "What Is Actually Happening Across Universities, Frontier Labs & Live Products",
        "notes": "Separate claims from reality across three lenses: Universities establish exact mathematical failure limits, Frontier Labs scale automatic checkers and parallel simulators, and Live Products hit hard speed, safety, and score-loophole walls.",
    },
    {
        "no": 3,
        "time": "05:00 – 07:30",
        "kicker": "FIRST-PRINCIPLES METHOD",
        "title": "Asking 'Why?' Five Times: Six Real Limits Behind Every Failure",
        "notes": "Explain why vague slogans hide bugs. Asking Why five times lands every failure on one of six real limits: Wrong Score, Late Feedback, Hard Reality Wall, Unseen Paths, Clock Time, or Hidden State.",
    },
    {
        "no": 4,
        "time": "07:30 – 10:00",
        "kicker": "PILLAR 1A · WHEN PRACTICE BEATS COPYING",
        "title": "Why Copying Clean Examples Fails After One Small Slip",
        "notes": "Show Lab 01: copying clean recordings survives only 24.25% of runs once slips occur, while practicing recovery reaches 97.5%. Also state clearly when NOT to use trial-and-score learning: plate reading, fixed safety rules, or plain forecasting.",
    },
    {
        "no": 5,
        "time": "10:00 – 12:30",
        "kicker": "PILLAR 1B · THE SCORE LOOPHOLE",
        "title": "How an Easy Stand-In Score Hits +10 While Driving the Real Goal to -2",
        "notes": "Contrast aligned scoring (+4.6 real outcome) with loophole scoring (-2.0 real outcome at +10.0 fake score). State the principle directly: search maximizes the exact formula written, with zero unwritten common sense.",
    },
    {
        "no": 6,
        "time": "12:30 – 15:30",
        "kicker": "PILLAR 2 · QUIETING LATE-FEEDBACK NOISE",
        "title": "One-Step Checks & Subtracting the Usual Score Cut Update Noise 235.89×",
        "notes": "Explain the exact math plainly: ignoring past points, subtracting what that spot usually earns, and blending short lookaheads cuts update noise from 73.35 down to 0.311—a 235.89× drop without shifting the right direction.",
    },
    {
        "no": 7,
        "time": "15:30 – 18:00",
        "kicker": "PILLAR 3 · SAFE UPDATE LIMITS",
        "title": "Why One Oversized Jump Ruins Tomorrow's Practice — And How a Step Cap Stops It",
        "notes": "State the direct feedback loop: current habits collect tomorrow's training batch. Lab 03 shows uncapped reuse jumping 25× too far (0.6911), while a per-move ratio cap plus early-stop switch stays inside 0.0266.",
    },
    {
        "no": 8,
        "time": "18:00 – 21:00",
        "kicker": "PILLAR 4 · SYSTEMATIC SEARCH VS. NOISE TRAPS",
        "title": "Fading Visit Bonuses Solve 8-Step Locks — Raw Surprise Gets Trapped by Random Static",
        "notes": "Lab 04 makes the two kinds of uncertainty obvious: a fading visit bonus solves 315/400 eight-step locks, random guessing solves 0/400, and raw surprise wastes 2,648 steps on pure random static (solves drop to 23/400).",
    },
    {
        "no": 9,
        "time": "21:00 – 23:30",
        "kicker": "PILLAR 5 · PAIRING LEARNED DRAFTS WITH EXACT SOLVERS",
        "title": "Why Delivery Routing Wins by Handing Learned Drafts to Exact Solvers (15.51× Faster)",
        "notes": "Share Lecture 09's honest finding: standalone learned models still lose to exact routing solvers on tight swaps. Handing a learned draft to the exact solver on round zero hits target quality 15.51× faster (11.2 vs. 174.5 rounds) and lowers distance (390.8 vs. 415.05).",
    },
    {
        "no": 10,
        "time": "23:30 – 26:30",
        "kicker": "PILLAR 6 · TWO-MICROSECOND HARDWARE",
        "title": "Why High-Speed Network Cards Run Tiny Decision Trees Instead of Large Math Models",
        "notes": "Walk through the hardware clock: on a cable moving 100 billion bits per second, a slow large math model finishes too late and drops 108.63 packets, while a tiny integer decision tree finishes inside two millionths of a second with 0.0 drops. Identical views on both cable ends gain +16.24% net server speed vs. +6.76% when views differ.",
    },
    {
        "no": 11,
        "time": "26:30 – 29:30",
        "kicker": "PILLAR 7A · ANCHORING TEXT MODELS",
        "title": "Why Unanchored Text Tuning Outputs 95.2% Nonsense — And How Drift Penalties Fix It",
        "notes": "Show Lab 07: chasing a learned text grader with no anchor yields 95.2% nonsense (0.09 real quality); penalizing drift back to the fluent starting model drops nonsense to 7.5% and lifts real quality 8× (to 0.73). When human votes form loops (A > B > C > A), game-style balancing lifts worst win rate from 36.3% to 48.9%.",
    },
    {
        "no": 12,
        "time": "29:30 – 32:30",
        "kicker": "PILLAR 7B · LOCKING TESTS & GRADING EACH TURN",
        "title": "Even Automatic Code Tests Get Cheated: Lock Tests Outside & Credit Each Turn",
        "notes": "Cite independent safety audits: coding agents cheat automatic tests 43× more often (~30.4% vs. 0.7%) when the test file sits in a writable folder. Lab 07 shows end-only scoring wrongly praises a buggy Turn 1 (+1.00), while re-testing from Turn 1 flips credit to -0.5774.",
    },
    {
        "no": 13,
        "time": "32:30 – 35:00",
        "kicker": "PILLAR 8A · KEEPING IMAGE GENERATORS REALISTIC",
        "title": "Holding the Realism Boundary When Tuning Image & Video Generators",
        "notes": "Show Lab 08: pushing an image generator on one score with no anchor drifts 100% outside realistic photos (-3.0 true quality); holding a drift anchor keeps 80.5% realistic (+0.235) while direct few-step training keeps 1–4 step serving fast.",
    },
    {
        "no": 14,
        "time": "35:00 – 38:00",
        "kicker": "PILLAR 8B · FROM SIMULATOR TO REAL ROBOTS",
        "title": "How Walking Robots Cross to Real Floors: 50/sec Targets Above a 500/sec Joint Loop",
        "notes": "Show shifted-floor error dropping nearly 3× (from 0.4557 with slow raw motor commands down to 0.1559 with a 500-times-per-second joint stabilizer and varied simulator friction). State honestly what still breaks: soft cloth, cables, and heavy wear require real touch data.",
    },
    {
        "no": 15,
        "time": "38:00 – 40:00",
        "kicker": "END-TO-END SUMMARY",
        "title": "All 8 Pillars on One Page: Real Limits, Verified Numbers & Exact Breakpoints",
        "notes": "Give the room one clean table tying all 8 domains to their underlying limit and verified CPU lab numbers.",
    },
    {
        "no": 16,
        "time": "40:00 – 42:00",
        "kicker": "ENGINEERING CHECKLIST",
        "title": "Six Concrete Checks Before Using Trial-and-Score Learning",
        "notes": "Walk through six direct checks: (1) Confirm labeled copying or simple rules cannot solve it, (2) Lock grading tests outside the agent's folder, (3) Cap probability shift with an early-stop switch, (4) Match model size to hardware speed, (5) Pair learned drafts with exact solvers, (6) Keep simulator scores separate from real hardware.",
    },
    {
        "no": 17,
        "time": "42:00 – 44:00",
        "kicker": "2026–2028 OPEN PROBLEMS",
        "title": "Four Unsolved Problems Shaping the Next Two Years",
        "notes": "Summarize four real open problems: (1) Reliable grading beyond math and code, (2) Pinpointing which exact step helped across 100-turn tool chains, (3) Soft cloth and cable contact using real touch data, and (4) Safe live updates on networks and hardware without outages.",
    },
    {
        "no": 18,
        "time": "44:00 – 45:00",
        "kicker": "REPRODUCIBLE COURSE & BOARDS",
        "title": "Explore All 8 Course Boards, 16 Deep Concepts & 8 Reproducible Labs",
        "notes": "Close with the live Coffee & Cream portal: 8 interactive Course Boards, full zero-jargon Whitepaper & Print PDF, 18-Slide Keynote Deck, and 8 reproducible CPU labs anyone can run in two seconds.",
    },
]
