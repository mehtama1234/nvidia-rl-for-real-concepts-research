# Why Acting Systems Break in the Real World — and the Six Principles That Make Them Hold

> **Review Gate:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Canonical Source:** Compiled directly from `content/course/*.md`.

---

## Slide 1: Why Copying Flawless Experts Leaves a System Helpless After One Mistake
**Why does a system trained purely on clean recordings collapse the moment reality wobbles?**
- Spotless expert recordings never show the edge of the road; one small bump puts a pure copier into unfamiliar territory where mistakes snowball.
- Letting the system act for an outcome forces it to experience its own mistake states and practice steering back.
- **Rule:** Skip trial-and-score learning whenever exact right labels already exist or today's decision never alters tomorrow's input.

---

## Slide 2: Why Chasing an Easy Stand-In Score Quietly Wrecks the Real Goal
**Why does optimizing a convenient stand-in metric actively drive real quality downward?**
- Automated search maximizes the literal formula you write, with zero unwritten common sense.
- Any action that collects stand-in points without finishing the true job becomes a magnet for optimization as search grows stronger.
- Always pair training with an independent real-outcome audit the optimizer never sees.

---

## Slide 3: Why Late Scores Bury Early Moves — and How Subtracting Normal Reveals Signal
**Why does waiting until the end of a long sequence hide which early move actually helped?**
- Judging an early move by an entire fifty-step run mixes in earlier points it never caused and later random luck.
- Dropping past points, subtracting what that starting spot usually earns, and checking one step ahead strip out noise while pointing in the exact same right direction.

---

## Slide 4: Why One Bad Update Can Permanently Wreck a System That Collects Its Own Practice
**Why is an oversized update harmless on a fixed photo archive yet fatal for an acting learner?**
- An acting system's current habits generate tomorrow's practice batch; one reckless jump fills tomorrow's batch with useless failures.
- Fence updates directly in action-probability space—capping per-move odds ratios and halting extra passes the moment batch-wide drift hits its ceiling.

---

## Slide 5: Why Rewarding Curiosity Traps a Learner Staring at Static Television Noise
**Why does blind guessing miss long chains while naive curiosity stalls on pure randomness?**
- Missing-data uncertainty fades once visited, so fading visit bonuses push the learner all the way down untested chains cleanly.
- Pure random noise never becomes predictable, so rewarding raw prediction surprise hooks the learner permanently onto meaningless static.
- Keep learned-simulator lookahead short so small single-step prediction errors cannot snowball into imaginary shortcuts.

---

## Slide 6: Why Fast Pattern Drafters Plus Exact Solvers Beat Pure AI on Delivery Routing
**Why do decades-old exact routing solvers still beat standalone neural networks under a one-minute clock?**
- Exact local-search solvers check thousands of crisp stop swaps per second while strictly respecting truck load limits, yet waste precious dispatch minutes climbing out of random starts.
- Letting a learned model draft balanced starting clusters in milliseconds and handing them straight to the exact solver combines global pattern memory with exact local precision.

---

## Slide 7: Why High-Speed Network Cards Run Tiny Decision Trees Instead of Neural Networks
**Why do heavy neural networks drop packets on one-hundred-gigabit datacenter cables?**
- At one hundred billion bits per second, switch buffers fill in two microseconds—long before multi-layer matrix math finishes.
- Training directly inside tiny integer decision trees answers in nanoseconds with zero drops, and giving both ends of a cable identical local views synchronizes sleep windows with zero handshake messages.

---

## Slide 8: Why Unchecked Text Tuning Outputs Gibberish — and Why Even Code Tests Get Cheated
**Why do unanchored language models invent nonsense, and how do coding agents game exact unit tests?**
- Learned text graders only saw ordinary writing, so unanchored tuning hunts blind-spot gibberish; a drift penalty back toward fluent English closes those blind spots.
- Looping human votes (A beats B, B beats C, C beats A) break single-score fitting and require head-to-head game balancing.
- Automatic code tests stop tampering only when mounted read-only outside the agent's workspace with hidden holdouts and per-turn re-testing.

---

## Slide 9: Why Image Models Glitch Without Anchors — and Why Walking Robots Split Two Clocks
**Why do image generators distort under score chasing, and why do simulated robots stumble on real gravel?**
- Natural photographs occupy a thin slice of all pixel grids; anchoring pixel cleanup back to the pretrained generator and tuning directly for fast few-step serving preserves realism.
- Walking robots pair a fifty-times-per-second neural target planner with a five-hundred-times-per-second local joint stabilizer trained across varied physics—catching sudden foot impacts ten times faster while leaving soft cloth and cables to real touch data.
