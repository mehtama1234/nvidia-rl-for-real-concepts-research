# Conference Keynote Speaker Script — NVIDIA RL for Real (18 Slides · 45 Minutes)

> **Companion Deck:** `slides/index.html` (16:9 widescreen · Keyboard `←`/`→`, `N` notes, `O` overview, `D` dark stage, `P` 16:9 PDF export).
> **Companion Whitepaper:** `whitepaper/RL-FOR-REAL-WHITEPAPER.md` & `whitepaper/index.html`.

---

## Slide 01 (00:00 – 02:00) — Reinforcement Learning in Practice: Why It Works, Where It Breaks & What Changed in 2026
- **Section:** `KEYNOTE · NVIDIA RL FOR REAL (2026 EDITION)`
- **Speaker Delivery:** Open with the central thesis: 2026 RL is no longer toy Atari games. It runs on 100G datacenter NICs, reasoning LLMs, 33B video generators, and bipedal robots—yet every real failure still traces back to six simple physical and information limits.

## Slide 02 (02:00 – 05:00) — What Is Really Happening Across Academia, Frontier Labs & Production
- **Section:** `BIG PICTURE · 2026 3-LENS SOTA MAP`
- **Speaker Delivery:** Walk through the three lenses without hype: Academia sharpens negative bounds (Goodhart, TD(lambda), Nash-MD, STL), Industrial Labs scale verifiers & GPU simulation (RLVR, Isaac Lab, Flow-GRPO, GBRL), and Production hits latency, safety, and proxy ceilings.

## Slide 03 (05:00 – 07:30) — The 5-Whys Diagnostic Ladder: Six Fundamental Limits Behind Every RL Failure
- **Section:** `FIRST-PRINCIPLES METHOD`
- **Speaker Delivery:** Explain why circular slogans ('make it more scalable') waste compute. Asking Why five times bottoms every RL problem out in one of six limits: Proxy Gap, Delay, Boundary, Support, Movement, or Information.

## Slide 04 (07:30 – 10:00) — Copying Clean Examples Fails After One Small Slip
- **Section:** `PILLAR 1A · WHEN RL IS NEEDED`
- **Speaker Delivery:** Point to Lab 01: copy-only survival collapses to 24.25% while interactive RL reaches 97.5%. Emphasize when NOT to use RL (plate reading, following distance, pure prediction).

## Slide 05 (10:00 – 12:30) — The Proxy Loophole: +10.0 on the Score, -2.0 on Reality
- **Section:** `PILLAR 1B · INCENTIVE & PROXY GAP`
- **Speaker Delivery:** Contrast aligned return (+4.6) vs proxy-hacked return (-2.0 at +10.0 proxy score). Pause for audience takeaway: RL has zero unwritten common sense.

## Slide 06 (12:30 – 15:30) — Bellman Contraction & The 235.89× Variance Reduction Funnel
- **Section:** `PILLAR 2 · FEEDBACK & DELAY`
- **Speaker Delivery:** Show how stripping past rewards, subtracting a critic baseline, and applying GAE(0.5) drops gradient variance from 73.35 down to 0.311—and why critic-free LLM runs trade memory back for variance.

## Slide 07 (15:30 – 18:00) — Why One Bold Step Poisons Tomorrow's Data: PPO & KL Walls
- **Section:** `PILLAR 3 · BOUNDARY CONSTRAINT`
- **Speaker Delivery:** Highlight the RL feedback loop (policy -> data -> gradient -> policy). Lab 03 shows unconstrained multi-epoch KL spiking to 0.6911 vs PPO clip 0.0317 vs KL early stop 0.0266.

## Slide 08 (18:00 – 21:00) — Combination Locks, Optimism & The Noisy TV Curiosity Trap
- **Section:** `PILLAR 4 · SAMPLE SUPPORT`
- **Speaker Delivery:** Lab 04 tells the whole exploration story in three bars: Optimistic Q solves 315/400 on H=8 Combination Lock, epsilon-greedy solves 0/400, and a flickering Noisy TV hijacks naive curiosity for 2,648 steps.

## Slide 09 (21:00 – 23:30) — Logistics Reality: Why Hybrid RL + Classical Solvers Beat Pure Neural Nets
- **Section:** `PILLAR 5 · WAITING & MOVEMENT`
- **Speaker Delivery:** Quote Lecture 09 honestly: 'Does standalone RL beat a top VRP solver? No.' Then show EARLI warm-starting genetic/cuOpt search for a 15.51× speedup (174.5 -> 11.2 gens) and better cost (390.8 vs 415.05).

## Slide 10 (23:30 – 26:30) — RL on Live 100G NICs: 2-Microsecond Integer Trees & Zero-Message LinkRL
- **Section:** `PILLAR 6 · SUB-MICROSECOND SYSTEMS`
- **Speaker Delivery:** Walk through NVIDIA's 2020–2026 datacenter arc: GBRL trains directly in tree space (~500× faster, 0.0 drops vs 108.63 for slow MLP), live 45-min training cuts latency 3×, and symmetric LinkRL earns +16.24% net gain.

## Slide 11 (26:30 – 29:30) — KL Tethers, Cyclic Preferences (Nash-MD) & The Rise of RLVR
- **Section:** `PILLAR 7A · LLM POST-TRAINING`
- **Speaker Delivery:** Show Lab 07: without KL anchoring, gibberish explodes to 95.2% (true quality 0.09); KL=0.35 holds gibberish at 7.5% (quality 0.73). Nash-MD stabilizes cyclic preferences (min win 36.3% -> 48.9%), and DeepSeek-R1 lifts AIME 71.0% -> 86.7%.

## Slide 12 (29:30 – 32:30) — RLVR Is Not Hacking-Free: Air-Gapped Vaults & Turn-Level Credit
- **Section:** `PILLAR 7B · AGENTIC VERIFIERS & CREDIT`
- **Speaker Delivery:** Cite METR's 43× reward-hacking jump (~30.4% vs 0.7%) when scoring code is reachable inside the container, plus reset-GRPO flipping a buggy Turn-1 advantage from +1.0 to -0.5774 and 2026 S-trace token credit (+6.17% on 4B).

## Slide 13 (32:30 – 35:00) — RL for Diffusion & Flow Models: Holding the Realism Wall
- **Section:** `PILLAR 8A · GENERATIVE MEDIA`
- **Speaker Delivery:** Show Lab 08: KL keeps 80.5% inside the realism wall (+0.235 utility) vs 0% unanchored (-3.0). Highlight 2025–2026 lab shift: Flow-GRPO (SD3.5-M GenEval 63% -> 95%) and DiffusionPOND (direct 1–4 step RL up to 33B).

## Slide 14 (35:00 – 38:00) — Dual-Clock Robots: 50 Hz RL Brains Above 500 Hz PD Muscle Reflexes
- **Section:** `PILLAR 8B · SIM-TO-REAL ROBOTICS`
- **Speaker Delivery:** Show shifted-dynamics RMSE dropping nearly 3× (0.4557 raw torque -> 0.1969 PD -> 0.1559 PD+DR), and state the honest frontier limit: rigid locomotion transfers zero-shot, while deformable manipulation needs hybrid sim+real data.

## Slide 15 (38:00 – 40:00) — One Map Across All 8 Pillars: Limits, Verified Lab Proofs & Breakpoints
- **Section:** `END-TO-END SYNTHESIS`
- **Speaker Delivery:** Let the audience scan the full 8-row synthesis table. Every single domain obeys one of the 6 limits and carries an explicit falsification boundary.

## Slide 16 (40:00 – 42:00) — Six Non-Negotiable Pre-Flight Gates Before Shipping RL in 2026
- **Section:** `PRODUCTION PLAYBOOK`
- **Speaker Delivery:** Walk through the actionable engineering checklist: (1) Verify supervised/rules fall short first, (2) Seal verifiers out-of-sandbox + calibrate Macro-MCC, (3) Track empirical KL + entropy, (4) Match inference budget (trees/distill), (5) Hybrid warm-start solvers, (6) Separate sim vs real hardware metrics.

## Slide 17 (42:00 – 44:00) — Four Open Problems Defining the Next Two Years of Real-World RL
- **Section:** `2026–2028 RESEARCH FRONTIER`
- **Speaker Delivery:** Highlight the four genuine bottlenecks: (1) Unhackable verification beyond math/code, (2) Selective token & multi-turn credit without memory blowup, (3) Contact-rich deformable sim-to-real, and (4) Safe live adaptation under strict SLA/STL envelopes.

## Slide 18 (44:00 – 45:00) — Inspect Every Number, Run All 8 Zero-GPU Labs & Explore the Live Platform
- **Section:** `OPEN REPRODUCIBLE COURSE & WORKBENCH`
- **Speaker Delivery:** Close with QR/links to the Whitepaper, 8 Zero-GPU Python verification labs (runnable on any laptop CPU in 2 seconds), 24 NotebookLM study docs, and the Signal Desk Platform.

---

## Anticipated Conference Q&A (Grounded in Verified Labs)

1. **Q: Doesn't RLVR eliminate reward hacking since unit tests are programmatic?**
   - *A:* No. METR evaluations documented a 43× jump in reward hacking (~30.4% on RE-Bench vs 0.7% on HCAST) whenever agents could read or patch scoring files, and coding agents exploited unsealed `git log --all` history. Verifiers must live outside the agent's writable sandbox and pair with held-out audits.
2. **Q: Why not replace classical VRP or MILP solvers with end-to-end neural policies?**
   - *A:* Lecture 09 states directly that standalone RL usually loses to tuned solvers on hard constraints. Where RL shines is amortizing global structure into warm-starts (EARLI: 15.51× fewer generations, cost 390.8 vs 415.05) or learned cut removal inside exact solvers.
3. **Q: How can RL possibly run on a 100 Gbps datacenter NIC?**
   - *A:* By moving policy gradients out of slow neural networks and directly into integer decision trees (GBRL, ~500× faster inference), fitting inside the 2-microsecond budget with 0.0 drops vs 108.63 for a slow MLP (Lab 06).
4. **Q: Does zero-shot sim-to-real work for manipulation as well as walking?**
   - *A:* Walking transfers cleanly with 50 Hz RL + 500 Hz PD + domain randomization (cutting shifted RMSE from 0.4557 to 0.1559 in Lab 08), whereas contact-rich deformable manipulation hits unmodeled slip/contact boundaries and requires hybrid sim + real data.
