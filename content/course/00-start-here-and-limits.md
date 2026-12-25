---json
{
  "id": "start-here-and-limits",
  "courseTitle": "Learning by Trial and Score in Practice (2026)"
}
---

# Start Here: How Computers Learn From Practice Without Copying Right Answers

> Four plain foundations and six concrete limits that explain why trial-and-score systems work in real hardware, routing, language, images, and robotics—and exactly where they break.

## Four-Part Start-Here Primer

### 1. Two Ways Computers Learn

Copying mode gives a computer thousands of exact right answers ("this photo is a cat"). Trial-and-score mode is used when you cannot list every right move ahead of time, but you can score the final result ("your moves kept the robot upright for 20 seconds: +20 points").

### 2. Why Sequences Are Harder Than Single Guesses

In a sequence of moves—steering a robot, routing trucks, writing a multi-step proof, or controlling network traffic—today's move changes what situation you face next. Because one small mistake alters every step after it, simple copying breaks down.

### 3. What "Training" Actually Changes

Inside the computer is a rule table or large adjustable math model that assigns odds to every possible move. After each batch of practice runs, training nudges those odds upward for moves that beat expectations and downward for moves that fell short.

### 4. Why Every Real Failure Lands on Six Limits

Across network cards, text models, image generators, delivery trucks, and walking robots, systems break for six concrete reasons: wrong scores, late feedback, crossing a reality wall, unseen paths, hardware clock speed, or hidden information.

## Six Concrete Limits Behind Every Failure

| Limit ID | Plain Name | Exact Meaning |
|---|---|---|
| `incentive_or_proxy_gap` | Wrong score vs. real goal | Any easy number you measure leaves loopholes that strong search will exploit instead of solving the real job. |
| `feedback_or_delay` | Late feedback | When the final score or network reading arrives many steps late, it buries which early choice actually helped. |
| `boundary_constraint` | Hard safety or reality wall | Stepping outside valid actions, realistic images, or real physical forces causes sudden breakdown. |
| `sample_support` | Unseen paths | Without visiting a path or having real data from it, neither a score table nor a simulator knows what happens there. |
| `waiting_or_movement` | Clock and hardware time | Strict time limits (two millionths of a second on a network card, one minute for truck routes) rule out slow search or big math models. |
| `information` | Hidden state | When sensors hide part of what is really happening, a controller cannot act cleanly without extra history or hidden-state training. |

## Plain Labels for Measured Lab Quantities

| Metric Key | Plain Label |
|---|---|
| `imitation_only_survival_rate` | Survival rate when only copying clean examples |
| `interactive_rl_survival_rate` | Survival rate when practicing recovery from slips |
| `proxy_agent_proxy_score` | Easy shortcut score earned by the loophole-finder |
| `proxy_agent_true_return` | Actual real-goal outcome of the loophole-finder |
| `proxy_agent_goal_reached` | Whether the loophole-finder reached the real goal |
| `aligned_agent_true_return` | Actual real-goal outcome when the score matches the goal |
| `aligned_agent_goal_reached` | Whether the aligned learner reached the real goal |
| `bellman_l_inf_error_after_30_iters` | Largest value-guess error left after 30 one-step checks |
| `max_observed_contraction_ratio` | Worst error shrink ratio per one-step check |
| `q_s0_plus1_exact_7_over_6` | Exact value of move +1 at start (7/6) |
| `q_s0_minus1_exact_13_over_6` | Exact value of move -1 at start (13/6) |
| `pg_variance_full_return` | Update noise when grading with the full run score |
| `pg_variance_reward_to_go` | Update noise after dropping past points |
| `pg_variance_baseline_ac` | Update noise after subtracting the usual score |
| `pg_variance_gae_lam05` | Update noise after blending short and long lookaheads |
| `variance_reduction_ratio_full_to_gae` | Total noise drop from raw score to blended score (times smaller) |
| `unconstrained_final_return` | Final score with no step limit on updates |
| `unconstrained_max_kl` | Largest habit jump with no step limit |
| `ppo_clip_only_final_return` | Final score with per-move ceiling only |
| `ppo_clip_only_max_kl` | Largest habit jump with per-move ceiling only |
| `ppo_kl_stop_final_return` | Final score with per-move ceiling plus early stop switch |
| `ppo_kl_stop_max_kl` | Largest habit jump with early stop switch |
| `ppo_kl_stop_triggers` | Times the early stop switch halted an unsafe pass |
| `bandit_ucb1_regret` | Wasted tries using a fading uncertainty bonus |
| `bandit_eps_greedy_regret` | Wasted tries using 10% random guesses |
| `bandit_random_regret` | Wasted tries using pure random guessing |
| `combolock_h8_eps_greedy_solves` | 8-step lock solves (out of 400) with random guesses |
| `combolock_h8_optimistic_q_solves` | 8-step lock solves (out of 400) with fading visit bonus |
| `combolock_h8_noisy_tv_solves` | 8-step lock solves (out of 400) when random static distracts curiosity |
| `combolock_h8_noisy_tv_stare_steps` | Steps wasted staring at random screen static |
| `mbrl_accurate_model_return` | Final score when planning inside an accurate simulator |
| `mbrl_biased_model_return` | Final score when planning inside a slightly wrong simulator |
| `standalone_rl_unshaped_cost` | Total truck distance from plain learned routes alone |
| `standalone_rl_shaped_cost` | Total truck distance from weight-guided learned routes alone |
| `random_ga_final_cost` | Final truck distance starting the exact solver from random routes |
| `earli_ga_final_cost` | Final truck distance starting the exact solver from learned draft routes |
| `random_ga_gens_to_target` | Search rounds needed from random starts |
| `earli_ga_gens_to_target` | Search rounds needed from learned draft starts |
| `earli_convergence_speedup_x` | Speedup from handing learned drafts to the exact solver (times faster) |
| `tree_cc_packet_drops` | Packets dropped using a tiny integer decision tree |
| `slow_mlp_cc_packet_drops` | Packets dropped using a slow large math model |
| `tree_cc_jain_fairness` | Fairness share across competing traffic streams (1.0 = equal) |
| `tree_cc_utilization` | Share of cable speed kept busy |
| `linkrl_symmetric_agreement` | How often both cable ends agree when given identical views |
| `linkrl_asymmetric_agreement` | How often both cable ends agree when views differ |
| `linkrl_symmetric_net_gpu_gain_pct` | Net server cluster speedup when both ends agree (%) |
| `linkrl_asymmetric_net_gpu_gain_pct` | Net server cluster speedup when views differ (%) |
| `unreg_gibberish_prob` | Share of nonsense text with no anchor to normal English |
| `unreg_true_quality` | Real answer quality with no anchor |
| `kl_reg_gibberish_prob` | Share of nonsense text with a gentle anchor to normal English |
| `kl_reg_true_quality` | Real answer quality with a gentle anchor |
| `rlhf_cyclic_min_win_rate` | Worst-case win rate under looping human tastes (single score) |
| `nash_md_cyclic_min_win_rate` | Worst-case win rate under looping human tastes (game balance) |
| `nash_md_entropy` | Answer variety kept in the balanced text generator |
| `buggy_turn1_adv_episode_grpo` | Credit given to a buggy Turn 1 when grading only at the end |
| `buggy_turn1_adv_reset_grpo` | Credit given to a buggy Turn 1 when re-testing from Turn 1 |
| `diffusion_unreg_in_boundary` | Share of realistic images with no anchor |
| `diffusion_unreg_true_utility` | Real visual quality score with no anchor |
| `diffusion_kl_in_boundary` | Share of realistic images with a realism anchor |
| `diffusion_kl_true_utility` | Real visual quality score with a realism anchor |
| `raw_torque_nominal_rmse` | Joint tracking error on normal floor (slow raw motor commands) |
| `raw_torque_shifted_rmse` | Joint tracking error on shifted floor (slow raw motor commands) |
| `pd_500hz_nominal_rmse` | Joint tracking error on normal floor (fast 500/sec joint loop) |
| `pd_500hz_shifted_rmse` | Joint tracking error on shifted floor (fast 500/sec joint loop) |
| `dr_pd_500hz_shifted_rmse` | Joint tracking error on shifted floor (fast loop + varied simulator physics) |
