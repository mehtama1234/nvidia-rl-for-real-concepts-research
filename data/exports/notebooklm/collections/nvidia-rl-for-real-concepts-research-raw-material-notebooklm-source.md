# nvidia-rl-for-real-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 23

## Source: `raw-material/auto-ingested/01.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/01.pdf

=== PAGE 1/24 ===
Introduction to
Real-World Reinforcement Learning
Ido Greenberg
2026

=== PAGE 2/24 ===


=== PAGE 3/24 ===
Go with Supervised Learning
• Classification: learn to choose the “right action”
• Input = board state
• Output = action probabilities
• Need data of “right actions” (e.g. professional games records)
𝑝1 𝑝2 𝑝3 𝑝4

=== PAGE 4/24 ===
Supervised Learning: Limitations
• Can’t learn without supervision
• Can’t beat the supervision
2016: AlphaGo uses RL to beat Lee Sedol

=== PAGE 5/24 ===
Supervised Learning is not enough
Often we can’t provide the right choice,
but we can measure how good a choice is
Supervised Learning
“You did A; you should’ve done B”
Reinforcement Learning
“You did A; your score is R”

=== PAGE 6/24 ===
How to Go beyond supervision?
• On training:
• Which actions to try?   (Exploration)
• How to measure success?
• Which action caused the success?
• Which opponent actions to simulate?
• On inference:
• How to use compute to look ahead?   (Planning / Search)

=== PAGE 7/24 ===
Reinforcement Learning (RL)
Learn from data / experience
to make decisions under uncertainty

=== PAGE 8/24 ===
Reinforcement Learning (RL)
State 𝑠𝑡
Reward 𝑟𝑡
Action
𝑎𝑡~𝜋 ⋅ |𝑠𝑡
Policy 𝜋 𝑎|𝑠
learned by Agent
Environment

=== PAGE 9/24 ===
Reinforcement Learning (RL)
• Episode: 𝑠𝑡, 𝑎𝑡, 𝑟𝑡 𝑡=0 𝑇
• Return: 𝑅 ≔ σ𝑡 𝑟𝑡
• Goal: max
𝜋
𝐸𝜋 𝑅
State 𝑠𝑡
Reward 𝑟𝑡
Action
𝑎𝑡~𝜋 ⋅ |𝑠𝑡
Policy 𝜋 𝑎|𝑠
learned by Agent
Environment

=== PAGE 10/24 ===
RL   vs.   Supervised
State 𝑠𝑡
Reward 𝑟𝑡
Action
𝑎𝑡~𝜋 ⋅ |𝑠𝑡
Policy 𝜋 𝑎|𝑠
learned by Agent
Environment • Episode: 𝑠𝑡, 𝑎𝑡, 𝑟𝑡 𝑡=0 𝑇
• Return: 𝑅 ≔ σ𝑡 𝑟𝑡
• Goal: max
𝜋
𝐸𝜋 𝑅
RLSupervised
Output’s rewardOutput you should’ve chosenFeedback

=== PAGE 11/24 ===
RL   vs.   Supervised
State 𝑠𝑡
Reward 𝑟𝑡
Action
𝑎𝑡~𝜋 ⋅ |𝑠𝑡
Policy 𝜋 𝑎|𝑠
learned by Agent
Environment
RLSupervised
Output’s rewardOutput you should’ve chosenFeedback
Yes: output (action) 
affects next input 
(state)
No: inputs are 
independent of 
previous outputs
Interactive?
• Episode: 𝑠𝑡, 𝑎𝑡, 𝑟𝑡 𝑡=0 𝑇
• Return: 𝑅 ≔ σ𝑡 𝑟𝑡
• Goal: max
𝜋
𝐸𝜋 𝑅

=== PAGE 12/24 ===
RL: some applications
Board games
Medical devices / treatment
Driving
Strategy
Robotics
LLMs

=== PAGE 13/24 ===
Example: RL for LLMs
• State = text so far
• Action = next token (word)
• Reward = feedback at the end of answer

=== PAGE 14/24 ===
Example: RL for LLMs
• State = text so far
• Action = next token (word)
• Reward = feedback at the end of answer
• Why RL?
• Go beyond mimic text
• Alignment with preferences (sentiment / privacy / harmfulness)
• Distribution shifts (train for different situations from data)
• Coding & reasoning (new math proofs, reasoning behind the scenes)

=== PAGE 15/24 ===
Example: RL prevents LLM hallucinations
Supervised fine-tuning (SFT)
Katie Kang et al. (Berkeley & DeepMind), Unfamiliar Finetuning Examples Control How Language Models Hallucinate, 2024
RL with a conservative reward model
(reward can be adjusted to our needs)

=== PAGE 16/24 ===
Example: RL improves Cursor’s code suggestions
Jacob Jackson et al., Online RL for Cursor Tab, Cursor’s blog, 2025

=== PAGE 17/24 ===
When to use RL – even when having supervision
• Example: mimic motion from examples (supervised)
Tessler et al., MaskedMimic, SIGGRAPH 2024

=== PAGE 18/24 ===
When to use RL – even when having supervision
• Example: mimic motion from examples (supervised)
• Small motion errors  → out-of-distribution (e.g. fall)
Tessler et al., MaskedMimic, SIGGRAPH 2024

=== PAGE 19/24 ===
When to use RL – even when having supervision
• Example: mimic motion from examples (supervised)
• Small motion errors  → out-of-distribution (e.g. fall)
• Supervised: no examples of falling  → can’t learn to recover
Tessler et al., MaskedMimic, SIGGRAPH 2024

=== PAGE 20/24 ===
When to use RL – even when having supervision
• Example: mimic motion from examples (supervised)
• Small motion errors  → out-of-distribution (e.g. fall)
• Supervised: no examples of falling  → can’t learn to recover
• RL: learn reward  → can train beyond original data
Tessler et al., MaskedMimic, SIGGRAPH 2024

=== PAGE 21/24 ===
When NOT to use RL
• True supervision available
• Example: car plate identification

=== PAGE 22/24 ===
When NOT to use RL
• True supervision available
• Example: car plate identification
• Policy derived from perception
• Example: limited driving (e.g. keep distance)

=== PAGE 23/24 ===
When NOT to use RL
• True supervision available
• Exam

## Source: `raw-material/auto-ingested/02.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/02.pdf

=== PAGE 1/77 ===
Foundationsof Reinforcement 
Learning
Shie Mannor, NVR TLV/ECE @ 
Technion
2026
1

=== PAGE 2/77 ===
RLfrom Bird’s eye view
•Our RL book 
Preprint
https://sites.google.com/view/rlfound
ations/home
Amazon
https://www.amazon.com/Reinforce
ment-Learning-Foundations-Shie-
Mannor/dp/1009711105
2

=== PAGE 3/77 ===
Playing Board Games
3
Gerald Tesauro, 
TD-gammon 1992
AlphaGo, DeepMind  2015-17

=== PAGE 4/77 ===
Other notable board games
4
Arthur Samuel 1962
Deep Blue1996

=== PAGE 5/77 ===
Playing Atari Games
5

=== PAGE 6/77 ===
Controlling Robots
6

=== PAGE 7/77 ===
Self Driving Cars
7

=== PAGE 8/77 ===
Today Outline: Overview
•Basics
–Goal of Reinforcement 
Learning
–Mathematical Model 
(MDP)
•Planning
–Value iteration
–Policy iteration
•Learning Algorithms
–Model based
–Model Free
•Large state space
–Function approx
8

=== PAGE 9/77 ===
Goal of Reinforcement Learning
Goal oriented learning through interaction
Control of large-scale stochasticenvironments with
partialknowledge.
Supervised / Unsupervised Learning
Learn from labeled / unlabeled examples
9

=== PAGE 10/77 ===
10

=== PAGE 11/77 ===
Mathematical Model -Motivation
Model of uncertainty:
Environment, actions, our knowledge.
Focus on decision making.
Maximize long term reward (but where is it coming 
from?
Markov Decision Process (MDP) 11

=== PAGE 12/77 ===
Contrast with Supervised Learning
The system has a “state”.
The algorithm influences the state distribution and 
dynamics
Inherent Tradeoff: Exploration versus Exploitation.
* There is a cost to discover information !
12

=== PAGE 13/77 ===
Mathematical Model -MDP
Markov Decision Processes 
S-set of states
A-set of actions
P-Transition probability
R -Reward function
13

=== PAGE 14/77 ===
MDP model -states and actions
Actions = transitions
action a
Environment = states
0.3
0.7
14

=== PAGE 15/77 ===
MDP model -rewards
R(s,a)= reward at state s
for doing action a
(a random variable).
Example:
R(s,a)=    -1 with probability 0.5
+10 with probability 0.35
+20 with probability 0.15 15

=== PAGE 16/77 ===
MDP model -trajectories
trajectory:
s0 a0 r0 s1 a1 r1 s2 a2 r2
16

=== PAGE 17/77 ===
MDP -Return function.
Combining all the  immediate rewards to a single value.
Modeling issues: 
Are early rewards more valuable than later rewards?
Is the system “terminating” or continuous?
Usuallythe return is linear in the immediate rewards. 
17

=== PAGE 18/77 ===
MDP model -return functions
Finite Horizon -parameter H !"# $ ! "! !#$%&’()&* !"" =
Infinite Horizon 
discounted -parameter  g<1. !"#$%&!’()*’+ ,,
,
,
!
"
=
=
!
undiscounted !"#$!%&’()*+, --
,
!!"!#"
$
=
% !
"
#$
"
Terminating MDP
18

=== PAGE 19/77 ===
MDP Example: Inventory 
19
𝑥!
𝑎! 𝑑!
𝑥!"#=
𝑥!+𝑎!−𝑑!"
𝑅!=𝑃𝑑!−𝐽𝑎!−𝐶𝑥!"#
P=	Price/item,	
J(.)=order	cost
C(.)=inventory	cost
𝑠!=min(𝑥!+𝑎!,𝑑!)

=== PAGE 20/77 ===
MDP model -action selection
Policy -mapping from states to actions
Fully Observable-can “see” the “exact” “state”.
AIM:Maximize the expected return.
This talk: discounted return 
Optimal policy: optimal from any start state.
THEOREM: There exists a deterministic optimal policy
20

=== PAGE 21/77 ===
MDP model -summary
-set of states, |S|=n.
-set of kactions, |A|=k.
-transition function.
-immediate reward function.
-policy.
-discounted cumulative return.
!"!
!"!
R(s,a)
!"!!"
!
!
!"! "
=!
#
21
P(s,a,s’)

=== PAGE 22/77 ===
Contrast with Supervised Learning
Supervised Learning:
Fixed distribution on examples.
Reinforcement Learning:
The state distribution is policy dependent
A smalllocal change in the policy can make a huge
global change in the return.
22

=== PAGE 23/77 ===
Simple setting: 
Multi-armed bandit (the 
strawman)
Single state.
a1
a2
a3
s
Goal: Maximize sum of 
immediate rewards.
Difficulty: 
unknown rewards.
Given the model: 
Greedy action.
23

=== PAGE 24/77 ===
N-Armed Bandit: Models
•Stochastic/i.i.d. per action/Finite Horizon
•Upper Confidence Bound (UCB)  [A-CB-F]
•Stochastic/Markov per action/Discounted
•Gittins Index [G]
•Adversarial
•Exponential weights EXP3  [A-CB-F-S]
•Uses importance sampling
–Unbiased estimate
–Bounded 2ndmoment
24

=== PAGE 25/77 ===
Stochastic bandit: Model 
•Model:
–K actions
–Each action a has 
reward distribution Za
•Bounded in [0,1]
•μa= E[Za]
–rewards
•Optimal action
–a*=argmaxaμa
–𝜇∗=max𝜇"
•Δ!=𝜇∗−𝜇!
•Online Algorithm
–Selects distxt
–Reward:  rt= <xt,μt>
–Cumulative:
𝑅*=∑!+# * 𝑟!
•Regret:
𝑇𝜇∗−𝑅*
25

=== PAGE 26/77 ===
Upper Confi

## Source: `raw-material/auto-ingested/03.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/03.pdf

=== PAGE 1/40 ===
Scaling up:
Deep Reinforcement Learning
Ido Greenberg
2026

=== PAGE 2/40 ===
Tabular RL: Overview
Unknown model
Known model:
PlanningEnvironment Model-free Model-based
Policy-basedValue-based
Policy searchQ-learning, SARSA, Temporal DifferencesDyna Dynamic Programming, Value Iteration, Policy Iteration Tabular
Policy gradient / 
Actor-critic
REINFORCE, PPO
DQN,
QR-DQN
World models
MuZero,
Dreamer
Approx planning 
MCTS
Simulated-RL (→)
Deep RL
• Large / continuous
• Function 
approximation
1960s-
1990s

=== PAGE 3/40 ===
Tabular RL: Limitation
• Tabular RL:
• Consider each state 𝑠 ∈ 𝑆 individually
• Propagate values across states
• Complexity ≥ 𝑶 𝑺
• What if 𝑆 = 1080?
• What if 𝑆 = ∞?

=== PAGE 4/40 ===
And if the problem is small?
• Example: optimize 2 elevators for 10 floors
• Actions: next elevator stops
• State space (simplified):
• Location & dest. per elevator: ~ 𝑛𝑓𝑙𝑜𝑜𝑟𝑠
2⋅𝑛𝑙𝑖𝑓𝑡𝑠
= 104
• Location & dest. per user: ~ 𝑛𝑓𝑙𝑜𝑜𝑟𝑠 2⋅𝑛𝑢𝑠𝑒𝑟𝑠 ≈ 106
𝑺 ≈ 𝟏𝟎𝟏𝟎
בהשראת אלחנן אילת
1932-2025

=== PAGE 5/40 ===
Deep RL
• Function approximation: generalize over states
• Value-based: 𝑉𝜃 𝑠 or 𝑄𝜃 𝑠, 𝑎
• Policy-based: 𝜋𝜃 𝑎 𝑠

=== PAGE 6/40 ===
Unknown model
Known model:
PlanningEnvironment Model-freeModel-based: Learn model, 
then plan Policy-basedValue-based
Policy searchQ-learning, SARSA, Temporal DifferencesDyna Dynamic Programming, Value Iteration, Policy Iteration Tabular
Policy gradient / 
Actor-critic
REINFORCE, PPO
DQN,
QR-DQN
World models
MuZero,
Dreamer
Approx planning 
MCTS
Simulated-RL (→)
Deep RL
RL: Algorithm Overview

=== PAGE 7/40 ===
Unknown model
Known model:
PlanningEnvironment Model-freeModel-based: Learn model, 
then plan Policy-basedValue-based
Policy searchQ-learning, SARSA, Temporal DifferencesDyna Dynamic Programming, Value Iteration, Policy Iteration Tabular
Policy gradient / 
Actor-critic
REINFORCE, PPODQN, QR-DQN World models MuZero, Dreamer
Approx planning 
MCTS
Deep RL
RL: Algorithm Overview
Approximate Planning
(separate talk)
• Propagate rewards over states
• Deep RL: can’t iterate all states
• Learn Policy:    which actions to sample
• Learn Value:     choose over sampled actions

=== PAGE 8/40 ===
Unknown model
Known model:
PlanningEnvironment Model-freeModel-based: Learn model, 
then plan Policy-basedValue-based
Policy searchQ-learning, SARSA, Temporal DifferencesDyna Dynamic Programming, Value Iteration, Policy Iteration Tabular
Policy gradient / 
Actor-critic
REINFORCE, PPODQN, QR-DQN World models MuZero, Dreamer
Approx planning 
MCTS
Deep RL
RL: Algorithm Overview
Q-learning
𝑄 𝑠, 𝑎 += 𝛼 𝑟 + max
𝑎′ 𝑄 𝑠′, 𝑎′ − 𝑄 𝑠, 𝑎
• Propagate next → current
DQN
argmin𝜃 𝐸 𝑟 + max 𝑎′ 𝑄𝜃 𝑠′, 𝑎′ − 𝑄𝜃 𝑠, 𝑎 2
Detach grads Keep grads
Curr value𝒓 + next valueCurr value

=== PAGE 9/40 ===
Value-based
• “How good is this state/action?”

=== PAGE 10/40 ===
Value-based
• “How good is this state/action?” 
– hard to learn value
DeepSeek-R1, Nature, 2025

=== PAGE 11/40 ===
Value-based   vs.   Policy-based
• “How good is this state/action?” 
– hard to learn value
• “Which action is better?”              
– often easier
• Even when model is known

=== PAGE 12/40 ===
Unknown model
Known model:
PlanningEnvironment Model-freeModel-based: Learn model, 
then plan Policy-basedValue-based
Policy searchQ-learning, SARSA, Temporal DifferencesDyna Dynamic Programming, Value Iteration, Policy Iteration Tabular
Policy gradient / 
Actor-critic
REINFORCE, PPODQN, QR-DQN World models MuZero, Dreamer
Approx planning 
MCTS
Deep RL
RL: Algorithm Overview

=== PAGE 13/40 ===
Deep RL
• Policy-based: 𝜋𝜃 𝑎 𝑠
• Representation:
• Discrete actions: 𝜋𝜃 ⋅ 𝑠 = vector with softmax
• Continuous actions: parametric, e.g.   𝜋𝜃 ⋅ 𝑠 = 𝑁 𝜇𝜃 𝑠 , 𝜎𝜃 𝑠

=== PAGE 14/40 ===
Policy Gradient (PG)
• Goal:
𝐦𝐚𝐱
𝜽
𝑬𝝅𝜽 𝑹
• Method:
• Play 𝜋𝜃 𝑎 𝑠 Play 𝜋𝜃 for 𝑁
episodes

=== PAGE 15/40 ===
Policy Gradient (PG)
• Goal:
𝐦𝐚𝐱
𝜽
𝑬𝝅𝜽 𝑹
• Method:
• Play 𝜋𝜃 𝑎 𝑠
• Good/bad outcome
• Increase/decrease 𝜋𝜃 𝑎 𝑠
Play 𝜋𝜃 for 𝑁
episodes Update 𝜋𝜃

=== PAGE 16/40 ===
Policy Gradient (PG)
• Goal:
𝐦𝐚𝐱
𝜽
𝑬𝝅𝜽 𝑹
• Method: move 𝜃 with 𝛁𝜽𝑬 𝑹
• Like Gradient Descent
∇𝜃𝐸 𝑅 𝜃 ∈ ℝ𝑑
𝐸 𝑅 ∈ ℝ
𝜃0

=== PAGE 17/40 ===
Policy Gradient (PG)
• 𝛁𝜽𝑬 𝑹 from data:

=== PAGE 18/40 ===
Policy Gradient (PG)
• 𝛁𝜽𝑬 𝑹 from data:
• Write as 𝑬 𝒀 = ∫ 𝑷𝒀 𝒚 ⋅ 𝒚
• Law of large numbers: 𝐸 𝑌 ≈
1
𝑁 σ𝑖=1 𝑁 𝑌𝑖

=== PAGE 19/40 ===
Policy Gradient (PG)
• 𝛁𝜽𝑬 𝑹 from data:
• Write as 𝑬 𝒀 = ∫ 𝑷𝒀 𝒚 ⋅ 𝒚
𝛁𝜽𝑬𝝉~𝝅𝜽 𝑹 = ∇𝜃 ∫𝜏 𝑃 𝜏|𝜃 𝑅 𝜏 expectation def.
= ∫𝜏 ∇𝜃𝑃 𝜏|𝜃

## Source: `raw-material/auto-ingested/04.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/04.pdf

=== PAGE 1/29 ===
R L  F O R  R E A L   ·   D E E P  R L  I I
Don't Move
Too Far
Trust regions, PPO, and policy gradients today
Gal Dalal ·   NVIDIA Research   ·   Oct 11, 2026

=== PAGE 2/29 ===
REC A P
Where we left off
Deep RL II  ·  Gal Dalal  ·  RL for Real 2
∇ log π which way to push each action Â how much — critic + GAE (Ido)
Today:  how big a step can we safely take?

=== PAGE 3/29 ===
01
Why step size is everything
In RL, one bad update ruins the next batch of data

=== PAGE 4/29 ===
S TEP  S I Z E
In RL, your data comes from your policy
Deep RL II  ·  Gal Dalal  ·  RL for Real 4
Supervised learning
Fixed dataset.
A bad step costs one step.
Reinforcement learning
π → data → gradient → π
A bad step poisons the next batch.

=== PAGE 5/29 ===
S TEP  S I Z E
A small step in θ can be a huge step in π
Deep RL II  ·  Gal Dalal  ·  RL for Real 5
Just lower the LR?
Too slow where π is flat
Still unsafe where π is steep
Measure the step in policy space, 
not parameter space

=== PAGE 6/29 ===
S TEP  S I Z E
Measure steps by KL, not by ‖Δθ‖
Deep RL II  ·  Gal Dalal  ·  RL for Real 6
mean KL = KL averaged over visited states
F = Fisher information = Hessian of the mean KL
→ the natural gradient (Kakade, 2001)

=== PAGE 7/29 ===
S TEP  S I Z E
The surrogate L(θ): score a new policy on old data
Deep RL II  ·  Gal Dalal  ·  RL for Real 7
Old-policy data
reuse states & actions sampled by π_old
Probability ratio r_θ
how much likelier a becomes under π_θ
Advantage Â
was a better or worse than expected?
L(θ_old) = 0 (exact A): L measures improvement, not return
First order: J(θ) ≈ J(θ_old) + κ·L(θ),   κ = 1/(1−γ)
Far from θ_old: values diverge, trust only nearby
d^π_old: normalized discounted state occupancy of π_old.  With estimated Â, these identities hold only 
approximately.

=== PAGE 8/29 ===
02
TRPO
Turn “stay close” into a constraint

=== PAGE 9/29 ===
TR P O
A guarantee: maximize a lower bound
Deep RL II  ·  Gal Dalal  ·  RL for Real 9
Tight at θ_old  (L = 0, KL = 0)
Raise the bound → J can only go up
Monotonic improvement, in theory
Needs exact A and max-state KL. Practical TRPO (estimated Â, mean 
KL) has no exact guarantee.
Kakade & Langford, 2002;  Schulman et al., 2015 (Thm. 1)

=== PAGE 10/29 ===
TR P O
TRPO: a KL-constrained step
Deep RL II  ·  Gal Dalal  ·  RL for Real 10
max KL  →  mean KL
estimable from samples
penalty C  →  constraint δ
δ is in KL units: one value (≈ 0.01)
works across tasks

=== PAGE 11/29 ===
TR P O
Solving it in practice
Deep RL II  ·  Gal Dalal  ·  RL for Real 11
1
Rollout
collect data with π_old,
estimate the gradient
2
Conjugate gradient
iteratively solve F x = g
each iteration: one F·v by
autodiff; F is never formed
~10 iterations
 3
Scale
make the quadratic KL
model exactly δ
4
Line search
check actual mean KL ≤ δ
and L improves; else 
shrink
Δθ, ½Δθ, ¼Δθ, …
CG is an inner solver, not training: the policy changes once per update, after the line search.
Schulman et al., 2015

=== PAGE 12/29 ===
TR P O
Why the field moved on
Deep RL II  ·  Gal Dalal  ·  RL for Real 12
Expensive
CG + line search
on every update
Rigid
awkward with shared
actor-critic nets, dropout
Off the SGD path
doesn't fit minibatch
Adam training
Can we get TRPO's stability with plain first-order SGD?   → PPO

=== PAGE 13/29 ===
03
PPO
TRPO's idea at first-order prices

=== PAGE 14/29 ===
PPO
Option A: back to a penalty, with β tuned to hit δ
Deep RL II  ·  Gal Dalal  ·  RL for Real 14
Adaptive β
KL > 1.5 δ
 β × 2
KL < δ / 1.5
 β ÷ 2
β = the constraint's multiplier, found by trial instead of CG.
Same target δ, first-order only.
Keep this form in mind
A similar KL-regularized objective returns in RLHF, 
with KL to a frozen π_ref, not π_old.
DPO is derived from that RLHF objective.

=== PAGE 15/29 ===
PPO
Option B: clip the ratio
Deep RL II  ·  Gal Dalal  ·  RL for Real 15

=== PAGE 16/29 ===
PPO
Clipping is not a true trust region
Deep RL II  ·  Gal Dalal  ·  RL for Real 16
Outside the clip: zero gradient
…but nothing pulls r back
Over K epochs, ratios and KL drift
Fix: watch KL, stop early
Wang et al., 2019;  Engstrom et al., 2020

=== PAGE 17/29 ===
PPO
The whole algorithm
Deep RL II  ·  Gal Dalal  ·  RL for Real 17
for it in range(100):
rollout = collect(policy, N=4096)
A, R = gae(rollout, γ, λ)
A = (A - A.mean()) / A.std()
for epoch in range(10): # reuse!
for mb in minibatches(256):
loss = ppo_loss(old_logp, logp, A)
+ 0.5 * value_loss(V, R)
loss.backw

## Source: `raw-material/auto-ingested/05.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/05.pdf

=== PAGE 1/27 ===
Practical RL:
How applications drive algorithm design
Ido Greenberg
2026

=== PAGE 2/27 ===
Agenda
• Yesterday:     Tabular RL   → Deep RL   → PPO   → cute GIFs
• What else? Real application   → different setup   → modified algo
• This talk: Notice setup aspects & terminology
• Next talks: Solve some of them

=== PAGE 3/27 ===
Train framework: where does data come from?
Play 𝜋𝑏 for 𝑁
episodes Update 𝜋𝜃

=== PAGE 4/27 ===
Train framework: where does data come from?
Behavior policy = 
Learned policy?
YesOn-policy
No
E.g. older / explorativeOff-policy
Play 𝜋𝑏 for 𝑁
episodes Update 𝜋𝜃

=== PAGE 5/27 ===
Train framework: where does data come from?
Interactive?Behavior policy = Learned policy?
Yes
YesOn-policy
No
E.g. older / explorativeOff-policy
NoNoOffline
Examples: learn how to trade
• Offline: learn from blue data
• On/off-policy: learn from simulation based on blue data

=== PAGE 6/27 ===
Train framework: where does data come from?
Train before 
inferenceInteractive?Behavior policy = Learned policy?
Train = inference
⇒ exploration / 
exploitation tradeoff
YesOnline
Yes
Yes
YesOn-policy
No
E.g. older / explorativeOff-policy
NoNoOffline
Examples: learn how to trade
• Offline: learn from blue data
• On/off-policy: learn from simulation based on blue data
• Online learning: learn from red data as you trade

=== PAGE 7/27 ===
Training bottleneck:   data vs. processing
• Processing bottleneck: time / compute
• Common case: fast simulator
• Example: TSP solver (Traveling Salesman)
• Prioritize data simulation & scaling
• Use fast optimizer
• Parallelize
• Strong GPU
RL algorithm Agent

=== PAGE 8/27 ===
Training bottleneck:   data vs. processing
• Processing bottleneck: time / compute
• Data bottleneck: interaction with environment
• Example: physical robots
• Prioritize sample-efficiency, do more planning / optimization
• World models

=== PAGE 9/27 ===
Inference bottleneck:   time vs. complexity
• Bottleneck: time
• Bottleneck: complexity

=== PAGE 10/27 ===
Inference bottleneck:   time vs. complexity
• Bottleneck: time
• Example: real-time Switch configuration – micro-sec decisions
• Minimize input & model
• Simplify settings   (e.g. 1-step multi-arm bandits)
• Bottleneck: complexity

=== PAGE 11/27 ===
Inference bottleneck:   time vs. complexity
• Bottleneck: time
• Example: real-time Switch configuration – micro-sec decisions
• Minimize input & model
• Simplify settings   (e.g. 1-step multi-arm bandits)
• Bottleneck: complexity
• Example: board games
• Leverage inference time for better decisions
• E.g. simulate different actions and choose by predicted outcome
• Training  inference protocol
 ?
??
?

=== PAGE 12/27 ===
Exploration
• Local optimum in RL
• Any slight change only hurts     (∇𝜃𝐸 𝑅 = 0)
Goal: get close to target

=== PAGE 13/27 ===
Exploration
• Local optimum in RL
• Any slight change only hurts
Goal: get close to target
 Goal: run fast

=== PAGE 14/27 ===
Exploration
• Local optimum in RL
• Any slight change only hurts
• How to force looking for new behaviors?
• Add randomness (𝜖-greedy, entropy bonus)

=== PAGE 15/27 ===
Exploration
• Local optimum in RL
• Any slight change only hurts
• How to force looking for new behaviors?
• Add randomness (𝜖-greedy, entropy bonus)
• Bonus for new observations (RND)
Montezuma’s Revenge (Atari)

=== PAGE 16/27 ===
Exploration
• Local optimum in RL
• Any slight change only hurts
• How to force looking for new behaviors?
• Add randomness (𝜖-greedy, entropy bonus)
• Bonus for new observations (RND)
• Optimism under uncertainty (Rmax, UCB)
30/100 
clicks
17/50 
clicks
10/40 
clicks
0/2 
clicks
Little data, high 
uncertainty

=== PAGE 17/27 ===
Exploration
• Local optimum in RL
• Any slight change only hurts
• How to force looking for new behaviors?
• Add randomness (𝜖-greedy, entropy bonus)
• Bonus for new observations (RND)
• Optimism under uncertainty (Rmax, UCB)
• Use domain knowledge (reward shaping)
Goal: run fast

=== PAGE 18/27 ===
Exploration
• Local optimum in RL
• Any slight change only hurts
• How to force looking for new behaviors?
• Add randomness (𝜖-greedy, entropy bonus)
• Bonus for new observations (RND)
• Optimism under uncertainty (Rmax, UCB)
• Use domain knowledge (reward shaping)
• Start from a good initial policy (start with supervised / curriculum)

=== PAGE 19/27 ===
Reward design
• Wrong reward ⇒ Reward Hacking
• Reward = user score   ⇒ learning to tell (wrong) fun fac

## Source: `raw-material/auto-ingested/06.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/06.pdf

=== PAGE 1/15 ===
Model-Based
Reinforcement Learning
Applied RL course
Assaf Hallak · NVIDIA

=== PAGE 2/15 ===
02
Policy Gradients
MODEL-BASED RL 2
• PG methods learn a direct mapping from state to action
• Assume (almost) nothing about the environment
• No Markov assumption
• No full observability assumption
• PG methods use the same computation regardless of difficulty
They are the ultimate hammer, but at what cost?
• Requires massive amounts of data
• Often stochastic and noisy
• Limited by policy network expressivity
• Hard to verify and debug
sₜ πθ aₜ
direct mapping

=== PAGE 3/15 ===
03
Thought experiment: chess
MODEL-BASED RL 3
• Playing chess with PG means waiting to lose at the 
end of the game, only then learning that something 
was suboptimal along the way
• How do humans play chess?
• We learn the rules
• We plan several moves ahead, considering the 
opponent’s possible moves
• We know how to estimate positions along the 
way

=== PAGE 4/15 ===
04
Inductive bias
MODEL-BASED RL 4
• Assumptions about the structure of the world
• More assumptions:
✓ Higher data efficiency
✓ Better generalization under these assumptions
✓ Better performance
Wrong assumptions lead to systematic bias
A useful assumption helps as long as it matches the world.

=== PAGE 5/15 ===
05
   approaches
MODEL-BASED RL 5
RL has 3 archetypes of inductive bias levels:
• Policy search - assumes almost nothing (REINFORCE, TRPO)
• Learning the solution directly
• Value-based - assumes full observability (Q-learning, DQN)
• Learning - optimizing iterative process
• Enables convergence to a single point
• Model-based - assumes the Markov property (MCTS, MuZero)
• Enables simulation and planning
• In simple environments - analytical solution
• Learning once, then optimize
*Actor-critic methods are hybrid policy-value approaches (SAC, PPO)
POLICY
VALUE
  D  
more inductive bias

=== PAGE 6/15 ===
06
What is a model?
MODEL-BASED RL 6
A model predicts the consequence of an action
CURRENT STATE
sₜ
 CTI N
aₜ
WORLD
MODEL
p̂(sₜ₊₁, rₜ | sₜ, aₜ)
NEXT STATE
sₜ₊₁
REWARD
rₜ
→
→
→
→
KNOWN MODEL Rules, simulator, physics LEARNED MODEL Fit predictive structure from data

=== PAGE 7/15 ===
07
What is planning?
MODEL-BASED RL 7
• Planning is simulating future trajectories and choosing the action 
that is likely to result in the best outcome
• Simulating requires a model
• Best outcome requires evaluating a state with a value or Q-function
• The knobs:
• More trajectories: more possible futures. We usually focus on the 
more likely or beneficial ones. This also reduces the effect of bad 
modeling.
• Lookahead: reduces the effect of a bad value estimate by shifting 
toward actual rewards
sₜ
simulate futures

=== PAGE 8/15 ===
08
Model predictive control
MODEL-BASED RL 8
Plan, act once, observe, then plan again
1  OBSERVE
current state
2  IMAGINE
candidate action 
sequences
3  SCORE
predicted returns
4  ACT ONCE
execute only the first 
action
→ → →
←  N W  B     TI N C      TH     P
MPC continuously corrects the plan as the real world reveals new information.

=== PAGE 9/15 ===
09
Monte Carlo Tree Search
  D  -B   D   9
• Repeat:
• Select the most promising state
• Expand
• Simulate
• Backpropagate value

=== PAGE 10/15 ===
10
MCTS properties
MODEL-BASED RL 10
• Focuses computation on promising trajectories using 
value estimates and an exploration bonus
• Classical MCTS may evaluate a leaf with a rollout. 
Neural MCTS often uses a learned value function
• More simulations expand the tree and improve value 
estimates
• More compute usually produces better decisions
    CH   P ND  P   I IN  B  NCH

=== PAGE 11/15 ===
11
AlphaZero
  D  -B   D   11
• Keep MCTS, but:
• A value network replaces random rollouts
• A policy network supplies action priors; PUCT 
balances priors, value, and exploration
• Improve through self-play
• At each state:
• Run hundreds of MCTS simulations
• Record each action’s visit count N(s,a)
• Choose an action from π(a|s) ∝ N(s,a)¹/ᵀ and 
continue until the game ends
• Train the policy on MCTS visit counts and the value 
on the final game outcome
GO
CHESS
SHOGI
Known game 
rules = the mo el

=== PAGE 12/15 ===
12
 uZero
MODEL-BASED RL 12
AlphaZero needs a simulator. MuZero instead learns the three mappings that planning needs.
  P    NT TI N  hθ
observation history  →  
latent state
DYN  IC   gθ
latent state + action  →
next latent state + reward
P  DICTI N  fθ
latent state  →  pol

## Source: `raw-material/auto-ingested/07-08.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/07-08.pdf

=== PAGE 1/51 ===
Exploration in Reinforcement Learning
From Bandits to Deep Exploration
RL for Real
Yonathan Efroni Claude
Tel Aviv University, DoubleAI Anthropic
1 / 46

=== PAGE 2/51 ===
Outline
Part I — Foundations
1 Motivation & Intuition
2 Multi-Armed Bandits — Offline Setting
3 Multi-Armed Bandits — Online Setting: Optimism & UCB
Part II — From Theory to Practice
4 From UCB to Deep Exploration
5 Random Network Distillation (RND)
6 Prediction Error ≈ Counts
7 Experiments
8 Limitations: The Noisy TV
9 Exploration in LLMs
10 Summary & References
2 / 46

=== PAGE 3/51 ===
Part I
Foundations
3 / 46

=== PAGE 4/51 ===
Choosing an AI Agent
You need the best AI model for your task. There are many options:
OpenAI (GPT) Anthropic (Claude) Google (Gemini) Meta (Muse)
Mistral Cohere xAI (Grok) DeepSeek
How do you decide which is best?
4 / 46

=== PAGE 5/51 ===
The Experiment
Be methodical: each day, pick one model, use it, score its quality.
Each model has an unknown average quality µi (plus noise)
You have a limited budget of T days
Day 1
GPT
7/10
Day 2
Claude
8/10
Day 3
Gemini
6/10
Day 4
Claude
9/10
Day 5
Muse
5/10
Day 6
GPT
8/10
Day 7
Claude
7/10
Day 8
? · · ·
Day T
Goal: get the highest total quality over the T days.
This is a variation of the canonical multi-armed bandit problem.
5 / 46

=== PAGE 6/51 ===
The Multi-Armed Bandit Problem
A slot machine is a one-armed bandit. Many machines: a multi-armed bandit.
? ? ?
Arm 1
µ1 = ?
? ? ?
Arm 2
µ2 = ?
? ? ?
Arm K
µK = ?
· · ·
Model = arm, day = pull, quality score = reward.
Robbins (1952); see Lattimore & Szepesv´ari (2020) for a modern treatment.
6 / 46

=== PAGE 7/51 ===
How Should You Choose?
Random Sampling
Try models uniformly
at random
Wastes many days on bad models
Greedy
Always pick the
current best
Might miss a better model you
tried only once
ε-Greedy
Usually pick the best,
sometimes try random
Better, but still undirected
None of these uses uncertainty to direct exploration.
Can we do better?
7 / 46

=== PAGE 8/51 ===
Before tackling many arms —
let’s simplify. What if there are only two?
Start offline: assume we have n samples from each arm.
8 / 46

=== PAGE 9/51 ===
Setup: Two-Armed Bandit
Simplest identification problem:
Two arms with means µ1, µ2
Gap: ∆ = |µ1 − µ2|
Rewards bounded in [0, 1]
We have n samples per arm
Goal: identify the best arm from the data.
0
1
Arm 1
µ1
Arm 2
µ2
0
1
∆
9 / 46

=== PAGE 10/51 ===
When Can We Identify the Best Arm?
By Hoeffding’s inequality and a union bound, with probability ≥ 1 − δ, for both arms:
ˆµi ∈
[
µi −
√
log(4/δ)
2n , µi +
√
log(4/δ)
2n
]
Case 1: Enough samples — CIs don’t overlap ⇒ we can tell the arms apart!
reward
Arm 1
ˆµ1 CIµ1
Arm 2
ˆµ2 CIµ2
∆
CIs separated — pick Arm 1!
The empirical best arm ˆa = argmaxi ˆµi is the optimal arm — zero suboptimality!
10 / 46

=== PAGE 11/51 ===
When Can We Identify the Best Arm?
By Hoeffding’s inequality and a union bound, with probability ≥ 1 − δ, for both arms:
ˆµi ∈
[
µi −
√
log(4/δ)
2n , µi +
√
log(4/δ)
2n
]
Case 1: Enough samples — CIs don’t overlap ⇒ we can tell the arms apart!
reward
Arm 1
ˆµ1 CIµ1
Arm 2
ˆµ2 CIµ2
∆
CIs separated — pick Arm 1!
The empirical best arm ˆa = argmaxi ˆµi is the optimal arm — zero suboptimality!
10 / 46

=== PAGE 12/51 ===
When Identification Fails
Not enough samples: CIs overlap.
reward
Arm 1
ˆµ1 CIµ1
Arm 2
ˆµ2 CIµ2 ∆overlap
CIs overlap — but we can still act!
Pick ˆa = argmaxi ˆµi . The suboptimality is bounded by the CI width:
µ∗ − µˆa ≤ 2
√
log(4/δ)
2n = O
( 1√n )
11 / 46

=== PAGE 13/51 ===
Offline Identification: Summary
Pick the empirical best arm: ˆa = argmaxi ˆµi . How well does it perform?
µ∗ − µˆa =



0 if n > 2 log(4/δ) ∆2 (CIs separated)
O
( 1√n ) otherwise (CIs overlap)
Next question: what if we get to choose which arm to sample?
12 / 46

=== PAGE 14/51 ===
Online Setting
So far the data was given to us. Now we choose which model to try each day.
Protocol: at each round t = 1, 2, . . . , T :
1 Pick a model (arm) at ∈ {1, . . . , K }
2 Use it and observe a score rt ∼ νat
3 Update your estimates and strategy
Day 1
GPT
7/10
Day 2
Claude
8/10
Day 3
Gemini
6/10
Day 4
Claude
9/10
Day 5
Muse
5/10
Day 6
GPT
8/10
Day 7
Claude
7/10
Day 8
? · · ·
Day T
13 / 46

=== PAGE 15/51 ===
Regret: Measuring Online Performance
Performance measure — Regret:
RT =
T∑
t=1
µ∗ − µat where µ∗ = max i µi
The exploration–exploitation tradeoff:
Exploit
Pick the model that looks best so 

## Source: `raw-material/auto-ingested/09.txt`

SOURCE_URL: https://nvlabs.github.io/rl-for-real/slides/09.pdf

=== PAGE 1/17 ===
RL & Optimization

=== PAGE 2/17 ===
Motivation
ML solves an optimization problem
Now invert the question
Given an optimization problem, can we learn to solve it?
2
Why ML

=== PAGE 3/17 ===
• Choose order of visits
• Goal: minimize distance
• NP-hard problem
Traveling Salesman Problem (TSP)
3
Why ML

=== PAGE 4/17 ===
Why bring learning into a solver?
4
Why ML Why SL
Classical Algorithms
Genetic algorithms, local search… - SOTA
Solve each problem from scratch.
Supervised learning
Learn from solver-generated examples.
Generative models
Energy-based and diffusion models 
propose candidates; decoding enforces a 
tour.
DIFUSCO · Gaussian edge diffusion · Sun & Yang, NeurIPS 2023

=== PAGE 5/17 ===
Why optimize the policy with RL?
5
Why ML Why SL Why RL
• Imitation learns from a teacher. Exceeding it needs additional exploration.
• labelled solutions can be costly to obtain.
Why RL can help What makes RL expensive
No labels
Optimize route cost directly - improvement over 
a teacher is possible.
Match the sequential nature of route 
construction.
Adapt variants through the environment
Data-hungry and compute-intensive.
Long-horizon credit assignment and high-
variance gradients complicate learning.
Training can be unstable.

=== PAGE 6/17 ===
Which RL approach
6
Why ML Why SL Why RL Which RL
Value-based approach
Learning an exact optimal value function = Solve an NP hard problem in polynomial-time.
Q-value-based approaches are sensitive to argmax instability when action values are close.
Small value errors along a long trajectory can compound and destabilize training.
Policy-gradient approach
Learn the next decision directly
May still need value approximation (critic)
Critic-free workaround: a sampled (group-relative) rollout baseline (GRPO)
Other workarounds…

=== PAGE 7/17 ===
• TSP + limited vehicle capacity
• Need multiple vehicles
• Goal: first minimize #vehicles, then minimize distance
  
  
  
  
   
    
    
    
 
  
 
 
  
  
   
    
  
  
 
 
  
 
  
  
  
  
  
  
  
  
Capacitated Vehicle Routing Problem (CVRP)
7

=== PAGE 8/17 ===
• TSP + limited vehicle capacity
• U.S. freight transportation costs > $1,000B
• 1% saving is worth over $10B
• Addressed by NVIDIA’s cuOpt
  
  
  
  
   
    
    
    
 
  
 
 
  
  
   
    
  
  
 
 
  
 
  
  
  
  
  
  
  
  
Vehicle Routing Problem (VRP)
8

=== PAGE 9/17 ===
• Reward:
• − Distance traveled
• − Penalty on every new vehicle (depot visit)
Nazari et al., Reinforcement Learning for Solving the Vehicle Routing Problem, NeurIPS 2018
RL for VRP: · Problem Formulation
9

=== PAGE 10/17 ===
• Data:
• Generate problem instances for training
• Test on new instances
• Model:   Graph Neural Network   /   Attention Model
• RL algorithm:   Policy Gradient (REINFORCE / PPO)
𝜃𝑘+1 ← 𝜃𝑘 + 𝛼 ⋅ 𝛻 𝑙𝑜𝑔 𝜋𝜃𝑘 𝑠, 𝑎 ⋅ 𝑅𝑡:𝑇 − 𝑉𝜙𝑘 𝑠
learning 
rate
probability to 
choose 𝑎
Return from 𝑠 Predicted return 
from 𝑠
Model update: Policy Gradient
•  𝑅 > 𝑉 𝑠  ⇒ 𝑎 was beneficial ⇒  increase 𝜋𝜃 𝑠, 𝑎  next timed:3
demand:4
d:1 d:9
demand:6
d:5
Depot
d:7d:4
Route 
1
Route 2
RL for VRP: · Algorithm
12

=== PAGE 11/17 ===
Does a trained RL model beat a SOTA solver?
13
No. But sometimes it does.
Why?
Smaller problems
Shorter runtime
Exotic setups
Long trajectories (Reward 
association problem)
Poor critic / baseline 
& Small gaps
A single decision can ruin a 
whole solution

=== PAGE 12/17 ===
• Current SOTA: Genetic Algorithms (GA)
• Start with random solutions and improve them iteratively
• Solve every instance from scratch
RL for VRP: · How to actually improve SOTA?
14

=== PAGE 13/17 ===
• Current SOTA: Genetic Algorithms (GA)
• Start with random solutions and improve them iteratively
• Solve every instance from scratch
• EARLI: Evolutionary Algorithm with RL Initialization
• Use RL to generate initial solutions  (leverage data)
• Use GA to improve solutions  (leverage compute)
Greenberg et al., Accelerating Vehicle 
Routing via AI-Initialized Genetic 
Algorithms, 2025
RL for VRP: · How to actually improve SOTA?
15

=== PAGE 14/17 ===
• On-policy RL: how to simulate data?
• Simulation is different from real problems
• Solution: derive problems from real delivery data
• Data bottleneck: compute
• Solution: efficient data collection
• Parallelize both environment (VRP simulation) & policy (neural network)
• Reward shaping
• Vehicle penalty = sparse reward
• Penalty may come hundreds of steps later
• Solution: penaliz
