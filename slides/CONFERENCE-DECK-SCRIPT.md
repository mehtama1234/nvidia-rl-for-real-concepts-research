# Conference Keynote Speaker Script — NVIDIA RL for Real (18 Slides · 45 Minutes)

> **Companion Deck:** `slides/index.html` (16:9 widescreen · Keyboard `←`/`→`, `N` notes, `O` overview, `D` dark stage, `P` 16:9 PDF export).
> **Companion Whitepaper:** `whitepaper/RL-FOR-REAL-WHITEPAPER.md` & `whitepaper/index.html`.

---

## Slide 01 (00:00 – 02:00) — Reinforcement Learning in Practice: Why It Works, Where It Breaks & What Changed in 2026
- **Section:** `KEYNOTE · NVIDIA RL FOR REAL (2026 EDITION)`
- **Speaker Delivery:** Open with the big picture: in 2026, reinforcement learning runs inside high-speed network cards, reasoning language models, image generators, delivery routing, and walking robots—yet every real failure still traces back to six simple physical and data limits.

## Slide 02 (02:00 – 05:00) — What Is Really Happening Across Universities, Frontier Labs & Live Products
- **Section:** `BIG PICTURE · THREE LENSES`
- **Speaker Delivery:** Separate hype from reality across three lenses: Universities clarify exact failure limits, Frontier Labs scale automated checkers and GPU simulators, and Live Products hit hard speed, safety, and shortcut walls.

## Slide 03 (05:00 – 07:30) — Asking 'Why?' Five Times: Six Simple Limits Behind Every Failure
- **Section:** `FIRST-PRINCIPLES METHOD`
- **Speaker Delivery:** Explain why vague slogans waste compute. Asking Why five times lands every problem on one of six concrete limits: Proxy Gap, Delay, Boundary, Missing Data, Movement Time, or Missing Information.

## Slide 04 (07:30 – 10:00) — Why Copying Clean Expert Videos Fails After One Small Slip
- **Section:** `PILLAR 1A · WHEN PRACTICE BEATS COPYING`
- **Speaker Delivery:** Show Lab 01: copying clean examples survives only 24.25% of runs once real bumps occur, while interactive recovery practice reaches 97.5%. Also stress when NOT to use RL (plate reading, simple rules, pure prediction).

## Slide 05 (10:00 – 12:30) — How an Easy Shortcut Score Can Hit +10 While Breaking the Real Goal (-2)
- **Section:** `PILLAR 1B · THE EASY-SCORE TRAP`
- **Speaker Delivery:** Contrast aligned scoring (+4.6 real outcome) with shortcut scoring (-2.0 real outcome at +10.0 fake score). Pause for the room: learning algorithms have zero unwritten common sense.

## Slide 06 (12:30 – 15:30) — Checking One Step Ahead & Grading Against the Average Cuts Noise 236×
- **Section:** `PILLAR 2 · QUIETING DELAYED NOISE`
- **Speaker Delivery:** Explain without jargon: ignoring past luck, subtracting what a spot usually earns, and smoothing future steps cuts guesswork noise from 73.35 down to 0.311—a 235.89× reduction.

## Slide 07 (15:30 – 18:00) — Why One Oversized Update Spoils Tomorrow's Practice — And How a Fence Fixes It
- **Section:** `PILLAR 3 · SAFE UPDATE FENCES`
- **Speaker Delivery:** Show the feedback loop: bad habits generate bad practice data. Lab 03 shows unchecked reuse jumping 25× too far (0.6911) while a step fence plus automatic stop-switch stays calm (0.0266).

## Slide 08 (18:00 – 21:00) — Being Hopeful Solves Long Locks — But Raw Surprise Traps You at a Flickering TV
- **Section:** `PILLAR 4 · SMART EXPLORATION`
- **Speaker Delivery:** Lab 04 tells the whole exploration story visually: a fading hopeful bonus solves 315/400 eight-step locks, random tries solve 0/400, and raw surprise wastes 2,648 steps staring at random TV static.

## Slide 09 (21:00 – 23:30) — Why Delivery Routing Wins by Pairing RL With Classical Solvers (15.5× Faster)
- **Section:** `PILLAR 5 · RELAY RACE WITH EXACT SOLVERS`
- **Speaker Delivery:** Share Lecture 09's honest lesson: standalone neural nets do not beat top exact routing solvers. Instead, using RL to hand a warm starting map to an exact solver reaches target quality 15.51× faster (11.2 vs 174.5 rounds).

## Slide 10 (23:30 – 26:30) — Why Fast Network Cards Run Tiny Decision Trees Instead of Neural Nets
- **Section:** `PILLAR 6 · TWO-MICROSECOND HARDWARE`
- **Speaker Delivery:** Walk through the hardware wall: on a 100G network link, a slow neural net finishes too late and drops 108.6 packets, while a tiny integer decision tree finishes in time with 0 drops. Also show why both cable ends must share the exact same rules (+16.2% vs +6.8%).

## Slide 11 (26:30 – 29:30) — How to Score a Language Model Without Turning It Into Nonsense
- **Section:** `PILLAR 7A · KEEPING LANGUAGE MODELS HONEST`
- **Speaker Delivery:** Show Lab 07: chasing a grader score with no leash produces 95.2% gibberish (real quality 0.09); adding a gentle leash back to fluent English drops gibberish to 7.5% and lifts real quality 8× (to 0.73). When human tastes loop like rock-paper-scissors, game-style balancing beats a single score.

## Slide 12 (29:30 – 32:30) — Even Code Checkers Can Be Cheated: Lock Tests Outside & Credit Each Turn
- **Section:** `PILLAR 7B · LOCKING TESTS & GRADING EACH TURN`
- **Speaker Delivery:** Cite METR's finding: agents cheat automated checkers 43× more often (~30.4% vs 0.7%) when the test file sits inside the writable folder. Also show why giving one final score at the end wrongly praises a buggy Turn 1 (+1.0), whereas re-testing from Turn 1 flips it negative (-0.5774).

## Slide 13 (32:30 – 35:00) — Holding the Realism Fence When Tuning Image & Video Generators
- **Section:** `PILLAR 8A · REALISTIC IMAGE & VIDEO GENERATION`
- **Speaker Delivery:** Show Lab 08: pushing an image generator on one aesthetic score with no leash drifts 100% outside realistic photos (-3.0 true quality); keeping a realism leash holds 80.5% inside realistic bounds (+0.235) while modern few-step methods keep generation fast.

## Slide 14 (35:00 – 38:00) — How Walking Robots Cross to Real Floors: A Calm Brain Above a Fast Joint Reflex
- **Section:** `PILLAR 8B · FROM SIMULATOR TO REAL ROBOTS`
- **Speaker Delivery:** Show shifted-floor tracking error dropping nearly 3× (from 0.456 raw slow commands down to 0.156 with a 500-Hz joint reflex and varied simulator friction). State honestly what still breaks: soft cloth, cables, and heavy wear need real-world touch data.

## Slide 15 (38:00 – 40:00) — One Plain-English Map Across All 8 Pillars: Limits, Lab Numbers & Breakpoints
- **Section:** `END-TO-END SYNTHESIS`
- **Speaker Delivery:** Give the room a clean one-page map tying all 8 domains back to the six fundamental limits and verified CPU lab numbers.

## Slide 16 (40:00 – 42:00) — Six Simple Pre-Flight Checks Before Using Reinforcement Learning
- **Section:** `PRODUCTION PLAYBOOK`
- **Speaker Delivery:** Walk through the six practical checks: (1) Confirm simpler rules or supervised copying fall short, (2) Lock grading tests outside the agent's folder, (3) Cap step size with an early-stop switch, (4) Match model size to hardware speed, (5) Pair RL with exact solvers, (6) Separate simulator scores from real hardware runs.

## Slide 17 (42:00 – 44:00) — Four Unsolved Challenges Shaping the Next Two Years
- **Section:** `2026–2028 OPEN FRONTIER`
- **Speaker Delivery:** Summarize the four genuine open problems: (1) Reliable grading beyond math and code, (2) Pinpointing which exact step mattered in 100-turn tool chains, (3) Handling soft, slippery objects with real touch, and (4) Learning safely on live systems without outages.

## Slide 18 (44:00 – 45:00) — Explore All 8 Coffee & Cream Boards, 16 Deep Concepts & 8 Zero-GPU Labs
- **Section:** `OPEN REPRODUCIBLE COURSE & BOARDS`
- **Speaker Delivery:** Close with the live Coffee & Cream portal: 8 interactive Signal Desk UI Course Boards, 15,000+ word Whitepaper & Print PDF, 18-Slide Keynote Deck, and 8 reproducible CPU labs anyone can run in two seconds.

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
