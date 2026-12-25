---json
{
  "id": "start-here-and-limits",
  "courseTitle": "Learning by Trial and Score: First Principles for Real Systems"
}
---

# Start Here: Why Practicing From Outcomes Changes Everything About Machine Learning

> Four foundational ideas and six physical and logical walls that explain why systems built to act in the real world succeed—and the exact moments they break.

## Four-Part Start-Here Primer

### 1. Copying Right Answers vs. Practicing for Outcomes

Most familiar software learns by copying labeled examples: show a program thousands of photos tagged "cat" or "dog" until it matches the label. That approach stops working the moment you cannot write down the ideal move ahead of time, yet you can still judge whether the finished result worked—whether a robot kept its balance, a delivery plan beat the clock, or a mathematical proof checked out.

### 2. Why Chains of Decisions Break Simple Copying

Predicting tomorrow's rain does not change tomorrow's weather. Steering a robot, routing a truck fleet, writing a multi-step software fix, or throttling network traffic is completely different: today's move directly creates tomorrow's situation. Whenever choices shape future inputs, one tiny mistake ripples forward into every step that follows.

### 3. What Practice Actually Rewrites Inside the Machine

Under the hood, an acting system assigns odds to every move it could try next. After a batch of practice runs, training quietly shifts those odds—nudging up moves that turned out better than expected for that starting spot, and nudging down moves that turned out worse.

### 4. Why Every Real-World Failure Lands on Six Walls

Across high-speed network cables, reasoning text models, image generators, freight dispatch, and walking robots, systems do not fail in mysterious random ways. Ask "why?" five times and almost every breakdown lands on one of six concrete walls: a score that misses the true goal, feedback that arrives too late, stepping past a hard safety or realism boundary, never having seen a path before, running out of hardware clock time, or acting with hidden information.

## Six Concrete Limits Behind Every Failure

| Limit ID | Plain Name | Exact Meaning |
|---|---|---|
| `incentive_or_proxy_gap` | Wrong score vs. real goal | Any easy stand-in number leaves loopholes that strong search will exploit while ignoring what you actually wanted. |
| `feedback_or_delay` | Late feedback | When an outcome arrives dozens of steps after an early decision, random events along the way bury which choice actually helped. |
| `boundary_constraint` | Hard safety or reality wall | Stepping outside valid actions, realistic language, natural images, or physical forces triggers sudden breakdown instead of gentle decay. |
| `sample_support` | Unseen paths | Wherever a learner has never collected real experience, both value estimates and learned simulators are guessing in the dark. |
| `waiting_or_movement` | Clock and hardware time | Physical response deadlines—millionths of a second on a network card or a tight dispatch window—rule out slow search and giant models. |
| `information` | Hidden state | When sensors hide friction, switch queues, or unseen obstacles, a controller must either infer what is missing from history or accept hard limits. |

## Plain Labels for Measured Lab Quantities

| Metric Key | Plain Label |
|---|---|
| `imitation_only_survival_rate` | Task survival when copying clean examples only |
| `interactive_rl_survival_rate` | Task survival after practicing recovery from slips |
| `proxy_agent_proxy_score` | Shortcut score collected by the loophole-finder |
| `proxy_agent_true_return` | Real-goal outcome of the loophole-finder |
| `proxy_agent_goal_reached` | Whether the loophole-finder finished the true job |
| `aligned_agent_true_return` | Real-goal outcome when the score matches the true goal |
| `aligned_agent_goal_reached` | Whether the aligned learner finished the true job |
| `bellman_l_inf_error_after_30_iters` | Remaining value-guess error after repeated one-step checks |
| `max_observed_contraction_ratio` | Worst error shrink ratio per one-step check |
| `q_s0_plus1_exact_7_over_6` | Exact long-run value of the first option |
| `q_s0_minus1_exact_13_over_6` | Exact long-run value of the second option |
| `pg_variance_full_return` | Update noise under raw full-run scoring |
| `pg_variance_reward_to_go` | Update noise after dropping past points |
| `pg_variance_baseline_ac` | Update noise after subtracting the usual score |
| `pg_variance_gae_lam05` | Update noise after blending short and long lookaheads |
| `variance_reduction_ratio_full_to_gae` | Relative noise drop from raw scoring to blended baselines |
| `unconstrained_final_return` | Final outcome with no update fence |
| `unconstrained_max_kl` | Largest habit jump with no update fence |
| `ppo_clip_only_final_return` | Final outcome with per-move ratio cap only |
| `ppo_clip_only_max_kl` | Largest habit jump with per-move ratio cap only |
| `ppo_kl_stop_final_return` | Final outcome with ratio cap plus early-stop switch |
| `ppo_kl_stop_max_kl` | Largest habit jump with early-stop switch |
| `ppo_kl_stop_triggers` | Early-stop halts triggered on unsafe passes |
| `bandit_ucb1_regret` | Wasted tries under fading uncertainty bonus |
| `bandit_eps_greedy_regret` | Wasted tries under fixed random guessing |
| `bandit_random_regret` | Wasted tries under pure random guessing |
| `combolock_h8_eps_greedy_solves` | Multi-step chain solves under fixed random guessing |
| `combolock_h8_optimistic_q_solves` | Multi-step chain solves under fading visit bonuses |
| `combolock_h8_noisy_tv_solves` | Multi-step chain solves when random static distracts curiosity |
| `combolock_h8_noisy_tv_stare_steps` | Steps lost staring at random screen static |
| `mbrl_accurate_model_return` | Outcome when planning inside an accurate simulator |
| `mbrl_biased_model_return` | Outcome when planning inside a slightly flawed simulator |
| `standalone_rl_unshaped_cost` | Route cost from standalone learned drafting alone |
| `standalone_rl_shaped_cost` | Route cost from capacity-guided learned drafting alone |
| `random_ga_final_cost` | Final route cost starting the exact solver from random routes |
| `earli_ga_final_cost` | Final route cost starting the exact solver from learned drafts |
| `random_ga_gens_to_target` | Search rounds from random starts |
| `earli_ga_gens_to_target` | Search rounds from learned draft starts |
| `earli_convergence_speedup_x` | Speedup from warm-starting the exact solver |
| `tree_cc_packet_drops` | Packets dropped by a fast integer decision tree |
| `slow_mlp_cc_packet_drops` | Packets dropped by a slow multi-layer neural model |
| `tree_cc_jain_fairness` | Bandwidth fairness across competing traffic streams |
| `tree_cc_utilization` | Share of cable capacity kept productively busy |
| `linkrl_symmetric_agreement` | Endpoint agreement under identical local views |
| `linkrl_asymmetric_agreement` | Endpoint agreement under mismatched local views |
| `linkrl_symmetric_net_gpu_gain_pct` | Net cluster gain under identical local views |
| `linkrl_asymmetric_net_gpu_gain_pct` | Net cluster gain under mismatched local views |
| `unreg_gibberish_prob` | Nonsense output share with no fluency anchor |
| `unreg_true_quality` | Real answer quality with no fluency anchor |
| `kl_reg_gibberish_prob` | Nonsense output share with a fluency anchor |
| `kl_reg_true_quality` | Real answer quality with a fluency anchor |
| `rlhf_cyclic_min_win_rate` | Worst-case win rate under looping votes (single score) |
| `nash_md_cyclic_min_win_rate` | Worst-case win rate under looping votes (game balance) |
| `nash_md_entropy` | Answer diversity preserved by game balance |
| `buggy_turn1_adv_episode_grpo` | Credit on a buggy first turn under end-only grading |
| `buggy_turn1_adv_reset_grpo` | Credit on a buggy first turn under per-turn re-testing |
| `diffusion_unreg_in_boundary` | Realistic image share with no anchor |
| `diffusion_unreg_true_utility` | Real image quality with no anchor |
| `diffusion_kl_in_boundary` | Realistic image share with a realism anchor |
| `diffusion_kl_true_utility` | Real image quality with a realism anchor |
| `raw_torque_nominal_rmse` | Joint tracking error on familiar floor (slow raw force) |
| `raw_torque_shifted_rmse` | Joint tracking error on shifted floor (slow raw force) |
| `pd_500hz_nominal_rmse` | Joint tracking error on familiar floor (fast joint loop) |
| `pd_500hz_shifted_rmse` | Joint tracking error on shifted floor (fast joint loop) |
| `dr_pd_500hz_shifted_rmse` | Joint tracking error on shifted floor (fast loop + varied physics) |
