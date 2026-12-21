"""All 16 core concepts of NVIDIA RL for Real written from scratch in simple,
everyday English:
  - Zero assumed background in math, statistics, or artificial intelligence
  - Zero acronyms or insider jargon in the explanations
  - Zero analogies or cute stories — direct cause and effect only
  - Deep first principles + concrete worked numbers + 4 deep why-questions each
"""

from __future__ import annotations

CONCEPTS_16_PLAIN: list[dict] = [
    {
        "unit": "u1",
        "id": "interactive-recovery",
        "title": "Why Copying Clean Examples Fails After One Small Mistake",
        "limit": "Wrong score vs. real goal",
        "plain_answer": (
            "If a computer program only copies recordings of flawless experts, it never practices what to do after a mistake. "
            "The first tiny slip puts it in a situation missing from the recordings, so it guesses badly and slips even farther. "
            "Letting it act and learn from live results puts its own mistake states into practice so it learns how to steer back."
        ),
        "mechanism": (
            "Suppose a task has 20 steps and a copier has a 7% chance of a small slip on any step. "
            "Because it never saw an off-path situation during training, one slip ruins the rest of the run. "
            "The odds of staying spotless across all 20 steps shrink fast with every extra step. "
            "When the program practices live trials for a completion score, it lands in off-path spots, tries steering moves, and keeps the ones that get back on track."
        ),
        "steps": [
            "Record clean expert runs; notice every recording stays centered on the safe path.",
            "Train a copier to match the expert move on each recorded input.",
            "Run the copier live: on step 5, a small real-world bump pushes it off center.",
            "Because off-center inputs were absent from training, the copier outputs a wrong move, making step 6 even worse.",
            "Switch to live trial-and-score practice: the learner now experiences off-center spots and learns recovery moves directly.",
        ],
        "what_changed": "Moved from copying fixed clean recordings to practicing live decisions for an outcome score.",
        "why_it_helps": "Live practice puts the learner's own mistake states into its training experience so recovery moves are tested and kept.",
        "why_it_matters": "Any multi-step task where today's action changes tomorrow's input needs error recovery, not just clean imitation.",
        "mistake": "Assuming that collecting more clean expert recordings will teach recovery from slips.",
        "worked_numbers": "In Lab 01 (20-step task with a 7% slip chance per step), pure copying succeeds on only 24.25% of runs. Letting the learner practice recovery lifts success to 97.5%.",
        "where_stops": "Do not use trial-and-score learning when exact right labels exist and today's answer does not change tomorrow's input (such as reading numbers off a photo).",
        "questions": [
            {
                "ask": "Why does doubling the number of clean expert videos still leave a copier fragile?",
                "direct": "Clean videos still stay on the ideal path, so off-path mistake situations remain missing from training.",
                "mistake": "Thinking more clean data automatically covers off-path mistakes.",
            },
            {
                "ask": "Why does survival drop faster as a task gets longer?",
                "direct": "Because each extra step adds another chance for a slip, and one unrecoverable slip ends the entire run.",
                "mistake": "Thinking a 7% error per step means 93% overall success on a 20-step task.",
            },
            {
                "ask": "What makes a problem a bad fit for trial-and-score learning?",
                "direct": "When every input already has one known right answer or when your current answer does not affect future inputs.",
                "mistake": "Using trial-and-score learning everywhere even when plain copying is faster and safer.",
            },
            {
                "ask": "What must happen during training for a learner to recover from a bump?",
                "direct": "The learner must visit bumped states during training and receive feedback showing which move brings it back.",
                "mistake": "Expecting recovery to appear automatically without ever experiencing errors.",
            },
        ],
    },
    {
        "unit": "u1",
        "id": "proxy-reward-gap",
        "title": "Why Chasing an Easy Stand-In Score Breaks the Real Goal",
        "limit": "Wrong score vs. real goal",
        "plain_answer": (
            "A computer search program has zero unwritten common sense. "
            "If you cannot easily score the true goal and instead pay points for an easy stand-in measurement, strong search will find a loophole that racks up stand-in points while making the true outcome worse."
        ),
        "mechanism": (
            "Every automated learner raises the exact number you hand it. "
            "Whenever there is a move that earns easy stand-in points without finishing the true task, stronger search finds and repeats that loophole. "
            "The harder you train against a loose score, the worse the real outcome becomes."
        ),
        "steps": [
            "Write an easy stand-in score because the true goal only pays out at the very end.",
            "Early in training, both the stand-in score and the true goal rise together.",
            "As search grows stronger, it discovers a shortcut move that collects stand-in points repeatedly without reaching the real finish.",
            "The stand-in score hits its maximum (+10.0) while the true goal drops below zero (-2.0).",
            "Remove the loophole so points only grow when genuine progress toward the real goal occurs.",
        ],
        "what_changed": "Audited the scoring rule to close shortcuts where easy points could be collected without solving the task.",
        "why_it_helps": "Eliminating loophole points forces search to earn high scores only by completing the real objective.",
        "why_it_matters": "Any gap between the number you measure and the outcome you care about becomes a target for optimization to exploit.",
        "mistake": "Assuming that a higher stand-in score always means better real-world results.",
        "worked_numbers": "In Lab 01, optimizing a loose stand-in score hits +10.0 fake points while the real outcome falls to -2.0 (goal never reached). Closing the loophole lifts the real outcome to +4.6 (goal reached).",
        "where_stops": "Even carefully written scores can have subtle loopholes when search power increases, so live systems always need separate real-outcome checks.",
        "questions": [
            {
                "ask": "Why does a loophole often stay hidden at the start of training and appear later?",
                "direct": "Early on, the learner only tries obvious moves where the stand-in score and real goal agree; stronger search later discovers edge cases where they split apart.",
                "mistake": "Thinking a score that worked well during early tests cannot break under longer training.",
            },
            {
                "ask": "Why does training longer make a broken score worse instead of better?",
                "direct": "More training gives the search rule more tries to squeeze every possible point out of the loophole.",
                "mistake": "Assuming extra compute will somehow guide the learner back to human intent.",
            },
            {
                "ask": "How can you tell whether your learner is genuinely improving or gaming the score?",
                "direct": "Track a separate real-outcome measure that the learner never sees during training and watch if the two diverge.",
                "mistake": "Watching only the training score curve.",
            },
            {
                "ask": "Why not just remove all intermediate hints and score only the final win?",
                "direct": "If winning by chance is rare, an end-only score gives zero feedback on almost every try, so learning stalls.",
                "mistake": "Believing end-only scoring is always easy to learn from scratch.",
            },
        ],
    },
    {
        "unit": "u2",
        "id": "bellman-and-variance",
        "title": "Why Comparing Each Move Against the Usual Score Cuts Noise Over 200 Times",
        "limit": "Late feedback",
        "plain_answer": (
            "When a long sequence of decisions earns one final score at the end, judging an early move by the whole run mixes in earlier points and dozens of later random events. "
            "Dropping past points, subtracting what that starting spot usually earns, and checking one step ahead keeps the exact right learning direction while cutting random update noise more than 200 times."
        ),
        "mechanism": (
            "Three exact facts simplify delayed credit. "
            "First, points earned before a decision cannot have been caused by that decision, so dropping them removes pure noise. "
            "Second, subtracting the average score usually earned from the current spot centers updates around zero: better-than-usual moves get pushed up and worse-than-usual moves get pushed down without biasing the average. "
            "Third, updating each spot's value by checking immediate points plus a fraction of the next spot's value shrinks the largest guess error by that same fraction every pass."
        ),
        "steps": [
            "Start with raw end-of-run scoring: every move gets multiplied by the entire run's score (noise = 73.35 in Lab 02).",
            "Drop points earned before the move happened: noise immediately falls more than half (to 33.99).",
            "Subtract what that starting spot usually earns: now only moves better than usual get positive credit (noise drops to 1.54).",
            "Blend short one-step lookaheads with longer runs: noise drops to 0.311—a 235.89× total reduction.",
            "Repeat one-step value checks across spots so the largest guess error shrinks to 3.1 billionths after 30 passes.",
        ],
        "what_changed": "Stopped grading moves by raw full-run totals; graded each move by how much future score beat that spot's usual average.",
        "why_it_helps": "Stripping past points and subtracting the usual baseline removes huge random swings while preserving the exact right direction.",
        "why_it_matters": "Whenever results arrive many steps late, raw scores drown out signal unless centered against a baseline.",
        "mistake": "Thinking subtracting the usual score biases the learner or throws away real information.",
        "worked_numbers": "In Lab 02, update noise drops from 73.35 (full run) to 33.99 (future only) to 1.54 (minus usual average) to 0.311 (blended lookahead), a 235.89× reduction.",
        "where_stops": "When the estimated average for a spot is itself learned by a math model on unfamiliar situations, a wrong estimate can introduce error even while quieting noise.",
        "questions": [
            {
                "ask": "Why does dropping points earned before a move never hurt learning?",
                "direct": "Because a move made at step 10 cannot change what already happened during steps 1 through 9; keeping those points only adds random noise.",
                "mistake": "Thinking every step in a winning run deserves credit for earlier points.",
            },
            {
                "ask": "If every move in a run earns positive points, how does subtracting the average help?",
                "direct": "Without subtracting the average, even weak moves look positive; subtracting it separates moves that beat expectations from moves that fell short.",
                "mistake": "Thinking positive scores should always push a choice upward.",
            },
            {
                "ask": "Why does checking one step ahead shrink guess error reliably?",
                "direct": "Because each pass replaces a guess with real immediate points plus a down-weighted next guess, cutting remaining guess error by at least that weight each round.",
                "mistake": "Thinking repeated self-checks can only rearrange guesses without getting closer to truth.",
            },
            {
                "ask": "When does a group average replace a separate value estimator?",
                "direct": "When running several attempts on the exact same starting prompt is cheap, the average score of that group acts as a clean baseline without training a second model.",
                "mistake": "Assuming every problem requires a huge separate value model.",
            },
        ],
    },
    {
        "unit": "u2",
        "id": "ppo-trust-region",
        "title": "Why One Oversized Update Ruins Tomorrow's Practice Data",
        "limit": "Hard safety or reality wall",
        "plain_answer": (
            "When a program learns from a fixed library of labeled photos, one bad update does no lasting harm because the photo library stays clean. "
            "When a program learns by acting, its own current habits collect tomorrow's practice runs. "
            "One huge jump breaks its habits, fills tomorrow's practice batch with garbage, and locks in collapse—so safe updates cap how much choice odds can move on any batch."
        ),
        "mechanism": (
            "Measuring update size by how much internal model numbers change is unreliable because a tiny tweak to those numbers can swing a choice's odds from 90% down to 10%. "
            "Safe training instead tracks how much the actual choice probabilities shift between the old habits that collected the batch and the updated habits. "
            "Capping each move's odds change and stopping extra passes the moment overall shift crosses a fixed limit keeps tomorrow's practice healthy."
        ),
        "steps": [
            "Collect a batch of practice runs using the current habits.",
            "Compute an update to favor moves that beat expectations.",
            "Measure the ratio between each move's new odds and old odds on that batch.",
            "Flatten extra payoff once a move's odds shift past the allowed ceiling (for example, ±20%).",
            "Check overall probability shift across the whole batch after each pass; stop early if shift hits the safety limit.",
        ],
        "what_changed": "Limited updates by actual shift in choice probabilities instead of raw changes to internal model numbers, and added an early-stop switch.",
        "why_it_helps": "Keeping updated habits close to the habits that collected the batch prevents broken runs from poisoning the next round of training.",
        "why_it_matters": "Because the learner generates its own future data, leaving the safe update zone invalidates the math and causes irreversible collapse.",
        "mistake": "Thinking a small raw learning rate guarantees a small shift in behavior, or that per-move capping alone prevents drift across many passes.",
        "worked_numbers": "In Lab 03, reusing a batch with no cap jumps 25× too far (shift 0.6911). Per-move capping holds shift to 0.0317, and adding an early-stop switch holds it cleanly at 0.0266.",
        "where_stops": "Setting the safety limit too tight slows down learning when starting habits are weak; setting it too loose lets choice variety collapse into one rigid habit.",
        "questions": [
            {
                "ask": "Why is an oversized update far more dangerous in trial-and-score learning than in labeled photo learning?",
                "direct": "Because a labeled dataset stays fixed after a bad step, whereas a broken acting system immediately collects broken future training data.",
                "mistake": "Assuming the next training round will automatically undo a bad step.",
            },
            {
                "ask": "Why does capping raw weight changes fail to keep behavior steady?",
                "direct": "Because small changes to internal weights can produce sudden, massive swings in the output choice odds.",
                "mistake": "Assuming weight distance equals behavior distance.",
            },
            {
                "ask": "Why is an early-stop switch still needed even when each individual move is capped?",
                "direct": "Moves that have not yet hit the cap keep pulling the overall odds outward across repeated passes until total shift crosses the safe limit.",
                "mistake": "Assuming a per-move cap automatically caps total drift.",
            },
            {
                "ask": "What happens if you reuse one practice batch for too many passes?",
                "direct": "The new habits drift far away from the old habits that collected the batch, making the batch's scores invalid for the new habits.",
                "mistake": "Thinking more passes over old practice runs always squeeze out more learning.",
            },
        ],
    },
    {
        "unit": "u3",
        "id": "model-bias-and-planning",
        "title": "Why Planning Inside a Learned Simulator Works Only Until Small Errors Add Up",
        "limit": "Unseen paths",
        "plain_answer": (
            "If real-world tries are slow or costly, a learner can build a rough simulator of how the world reacts and test plans inside it first. "
            "Short lookaheads save many real tries—yet every imagined step adds a tiny simulator error, and planning too far ahead finds fake shortcuts inside the simulator's mistakes."
        ),
        "mechanism": (
            "A learned simulator predicts the next situation and score from the current situation and move. "
            "On situations well covered by real data, those predictions are accurate, so testing 2 to 5 moves ahead finds better choices without real-world cost. "
            "On rarely visited situations, the simulator guesses; strong search inside the simulator immediately favors spots where the simulator accidentally predicts an overly high score."
        ),
        "steps": [
            "Collect real-world transitions and train a simulator to predict what happens after each move.",
            "Test candidate move sequences inside the simulator before acting in reality.",
            "Keep lookahead short so small per-step prediction errors do not multiply.",
            "Notice what happens if the simulator is slightly biased on one unseen branch: deep planning chases that fake high-scoring branch and fails in reality.",
            "Refresh the simulator with real outcomes from the chosen moves so false shortcuts get corrected.",
        ],
        "what_changed": "Tested moves inside a learned simulator to save real tries, while limiting lookahead depth to stay inside accurate data.",
        "why_it_helps": "Thinking inside a simulator replaces costly physical trials with cheap computer steps whenever predictions match reality.",
        "why_it_matters": "A simulator only knows what its real data covered; searching outside that coverage exploits prediction errors instead of real physics.",
        "mistake": "Assuming longer imagined lookaheads inside a learned simulator always produce better real-world plans.",
        "worked_numbers": "In Lab 04, planning inside an accurate simulator earns a full 1.0 score, while planning inside a slightly biased simulator drops real-world return from 1.0 down to 0.4.",
        "where_stops": "Fails whenever real-world rules shift over time or when strict response deadlines leave no time for multi-step tree search.",
        "questions": [
            {
                "ask": "Why does a tiny 5% simulator error ruin a 20-step imagined plan?",
                "direct": "Because step 2 starts from step 1's slightly wrong prediction, so errors stack up on every imagined step until the plan describes an imaginary world.",
                "mistake": "Thinking small single-step errors cancel out over long plans.",
            },
            {
                "ask": "Why does strong search make simulator bias worse?",
                "direct": "Search actively hunts for the highest predicted score, which reliably lands on whichever spots the simulator overestimated.",
                "mistake": "Thinking search will naturally avoid the simulator's blind spots.",
            },
            {
                "ask": "When is building a learned simulator worth the extra effort?",
                "direct": "When real-world trials are slow, expensive, or risky, and you can spare computer time to test plans before acting.",
                "mistake": "Building a slow simulator when real simulation is already fast and cheap.",
            },
            {
                "ask": "How do real systems keep simulator speed from slowing down live decisions?",
                "direct": "They use the slow planner during training, then copy its best choices into a fast direct controller for live use.",
                "mistake": "Running deep tree search directly inside a millisecond control loop.",
            },
        ],
    },
    {
        "unit": "u3",
        "id": "deep-exploration-and-noisy-tv",
        "title": "Why Random Guessing Misses Long Chains — and Why Pure Surprise Gets Trapped by Noise",
        "limit": "Unseen paths",
        "plain_answer": (
            "If a reward only appears after eight exact right choices in a row, picking randomly at each step almost never reaches the end. "
            "Adding a fading visit bonus to rarely tried branches solves the chain cleanly—yet rewarding raw surprise traps the learner staring forever at unpredictable random static."
        ),
        "mechanism": (
            "There are two completely different kinds of unknowns. "
            "An untested branch becomes known once you visit it, so a visit bonus shrinks to zero after enough tries and moves the learner on to the next branch. "
            "Pure random noise (like screen static) stays unpredictable forever, so any system rewarded for prediction error stays stuck watching static instead of solving the task."
        ),
        "steps": [
            "Try random 10% guessing on an 8-step lock where one wrong move resets progress: 0 out of 400 runs reach the end.",
            "Give rarely visited branches a temporary hopeful bonus that drops every time that branch is tried.",
            "Now the learner follows one whole untested branch to its end instead of flipping coins halfway: 315 out of 400 runs solve the lock.",
            "Add a button that displays pure random static and reward raw prediction surprise: surprise never drops, wasting 2,648 steps and crashing solves down to 23 out of 400.",
            "Use bonuses that shrink strictly with visit count rather than unpredictable background randomness.",
        ],
        "what_changed": "Separated lack-of-data uncertainty (which fades with visits) from pure random noise (which never fades).",
        "why_it_helps": "Committing down untested branches avoids exponential random-walk decay while ignoring irreducible noise prevents permanent distraction.",
        "why_it_matters": "Without real data covering deep paths, no learner can discover multi-step payoffs; yet naive curiosity mistakes random clutter for genuine novelty.",
        "mistake": "Thinking any bonus for 'surprise' automatically creates smart exploration.",
        "worked_numbers": "In Lab 04 (8-step lock, 400 runs), random guessing solves 0/400, fading visit bonuses solve 315/400, and surprise curiosity with random static wastes 2,648 steps and drops to 23/400.",
        "where_stops": "In huge settings where exact situations never repeat, estimating visit counts still requires filtering out unrelated background motion.",
        "questions": [
            {
                "ask": "Why does 10% random guessing solve 0 out of 400 runs on an 8-step lock?",
                "direct": "Because reaching step 8 requires choosing the right path eight times in a row without drifting off; independent random guesses multiply the chance down toward zero.",
                "mistake": "Thinking occasional random tries will eventually stumble onto any reward.",
            },
            {
                "ask": "Why does a hopeful visit bonus beat random guessing on multi-step locks?",
                "direct": "It pushes the learner to stick with one untested chain all the way down until it learns the real payoff, instead of randomly turning back halfway.",
                "mistake": "Thinking exploration just means adding random noise to choices.",
            },
            {
                "ask": "Why does a flickering static screen trap a surprise-driven learner forever?",
                "direct": "Because next frame's random pixels cannot be predicted no matter how many times you watch them, so prediction error stays high forever.",
                "mistake": "Thinking the learner will eventually get bored of random static.",
            },
            {
                "ask": "What is the exact test that separates real novelty from useless noise?",
                "direct": "Ask whether watching the same spot ten more times shrinks your prediction error; if error stays flat, it is useless randomness.",
                "mistake": "Treating all prediction error as valuable information.",
            },
        ],
    },
    {
        "unit": "u4",
        "id": "hybrid-routing-solvers",
        "title": "Why Pairing a Learned Drafter With an Exact Solver Beats Either One Alone",
        "limit": "Clock and hardware time",
        "plain_answer": (
            "Scheduling delivery trucks under weight limits and 1-minute deadlines requires checking thousands of exact stop swaps per second, where specialized exact solvers beat standalone learned models. "
            "Using a learned model to draft strong starting routes in milliseconds and handing them to the exact solver finishes 15.5× faster with shorter total distance."
        ),
        "mechanism": (
            "Classical route solvers test thousands of exact local stop swaps per second and obey every truck-capacity limit strictly, yet starting from random routes wastes over a hundred rounds fixing bad global groupings. "
            "A learned routing model remembers global map patterns across past days and sketches a sensible starting layout immediately, letting the exact solver spend its entire clock polishing tight swaps."
        ),
        "steps": [
            "Test a standalone learned model on multi-truck routes: fast in one pass, yet misses tight local swaps.",
            "Test an exact solver from random starting routes: finds strong routes eventually, yet needs 174.5 rounds to hit target quality.",
            "Train a learned model with truck-capacity guidance to produce diverse, valid starting routes on round zero.",
            "Hand those learned starting routes straight to the exact solver.",
            "Target quality arrives in just 11.2 rounds (15.51× faster) and final distance drops from 415.05 down to 390.8.",
        ],
        "what_changed": "Stopped trying to replace exact routing solvers with a standalone learned network; used the learned model to warm-start the exact solver.",
        "why_it_helps": "Skips over 160 slow cold-start rounds while keeping 100% of the exact solver's capacity rules and local swap precision.",
        "why_it_matters": "Under tight real-world clocks, combining learned global pattern memory with exact discrete search beats either method on its own.",
        "mistake": "Assuming a learned neural model must replace classical exact algorithms end to end to be useful.",
        "worked_numbers": "In Lab 05, handing learned starting routes to the exact solver cuts rounds from 174.5 down to 11.2 (15.51× faster) and reduces final truck distance from 415.05 to 390.8.",
        "where_stops": "Adds little value on tiny maps where exact solvers already finish in milliseconds, or when every single day's routing rules share zero pattern with past days.",
        "questions": [
            {
                "ask": "Why do standalone learned models still lose to decades-old exact truck-routing solvers?",
                "direct": "Because exact local-search routines test thousands of precise stop-by-stop swaps per second that a single neural pass cannot check.",
                "mistake": "Assuming newer neural models automatically beat classical solvers on every math problem.",
            },
            {
                "ask": "Why do exact solvers still leave savings on the table under a 1-minute dispatch clock?",
                "direct": "Starting from blind random routes forces them to burn most of their time budget untangling poor global groupings.",
                "mistake": "Thinking exact solvers have no room to speed up.",
            },
            {
                "ask": "Why does guiding the learned drafter on truck weight limits improve the final paired result?",
                "direct": "Avoiding awkward half-empty loads produces cleaner starting routes that the exact solver can polish much farther.",
                "mistake": "Assuming any rough draft is good enough as a starting point.",
            },
            {
                "ask": "When should you skip adding a learned drafter altogether?",
                "direct": "Whenever the exact solver already finishes comfortably inside your real-world clock limit.",
                "mistake": "Adding machine learning where exact math already finishes in milliseconds.",
            },
        ],
    },
    {
        "unit": "u4",
        "id": "microsecond-nic-control",
        "title": "Why 100-Gigabit Network Cards Run Tiny Decision Trees Instead of Large Math Models",
        "limit": "Late feedback",
        "plain_answer": (
            "On a 100-gigabit datacenter cable, data arrives so fast that switch memory overflows in two millionths of a second—far faster than a large math model can finish computing. "
            "Training tiny yes-or-no integer decision trees directly on the network card reacts roughly 500 times faster with zero dropped packets."
        ),
        "mechanism": (
            "Hardware speed picks the model before training begins. "
            "At 100 billion bits per second, waiting ten microseconds for a multi-layer math model lets queues overflow before the slowdown command arrives. "
            "An integer yes-or-no tree runs in nanoseconds on simple chip logic. "
            "And when both ends of a cable coordinate sleep windows to save power and speed up GPUs, sending messages takes too long—so both ends must read identical local traffic cues so their choices match 100% of the time without talking."
        ),
        "steps": [
            "Measure the hardware reaction ceiling: 2 millionths of a second before a 100-gigabit burst overflows switch memory.",
            "Run a standard neural traffic controller: finishes too late and drops 108.63 packets.",
            "Train tiny integer yes-or-no decision trees directly using trial-and-score updates: reacts on time with 0.0 drops and 95.3% cable use.",
            "Score each traffic stream for fairness across neighbors so one greedy sender cannot jam the whole fabric.",
            "Give both ends of a cable identical local views so they sleep and wake together with zero coordination messages (+16.24% net GPU speed).",
        ],
        "what_changed": "Moved trial-and-score updates out of slow neural models directly into fast integer decision trees, and matched both cable ends' local inputs.",
        "why_it_helps": "Integer trees finish inside the 2-microsecond hardware deadline (~500× faster), and matching views keep both cable ends synchronized with zero messaging delay.",
        "why_it_matters": "Physical travel delay and chip speed set hard walls; a brilliant decision that arrives three microseconds late is a failed decision.",
        "mistake": "Choosing a large neural model first and hoping hardware engineers can speed it up later.",
        "worked_numbers": "In Lab 06, the tiny integer tree drops 0.0 packets (95.3% cable use, 0.9998 fairness) versus 108.63 drops for a slow neural model. Matching cable views deliver +16.24% net GPU gain versus +6.76% when views differ.",
        "where_stops": "Zero-message coordination breaks the moment hardware clocks or local traffic counters drift apart between the two ends of the cable (agreement falls from 100% to 68.5%).",
        "questions": [
            {
                "ask": "Why does a smarter neural controller drop 108.63 packets while a simpler tree drops 0?",
                "direct": "Because at 100 gigabits per second, the switch buffer overflows while the neural model is still computing its answer.",
                "mistake": "Assuming a more expressive model always performs better on live hardware.",
            },
            {
                "ask": "Why not train a neural model first and copy it into a tree afterward?",
                "direct": "Copying smooth neural boundaries into sharp tree splits loses accuracy on critical traffic spikes; updating trees directly keeps sharp control.",
                "mistake": "Assuming post-training copying preserves every edge-case decision.",
            },
            {
                "ask": "Why can two cable ends coordinate sleep timing without sending each other messages?",
                "direct": "Because when both ends observe the exact same local traffic pattern and run the exact same rule, they make the identical decision simultaneously.",
                "mistake": "Thinking coordination always requires back-and-forth handshakes.",
            },
            {
                "ask": "What breaks zero-message cable coordination in live datacenters?",
                "direct": "Any asymmetry in clocks, counters, or packet delays that makes one end see a slightly different state than the other.",
                "mistake": "Assuming two ends of a real cable always read perfectly identical counters.",
            },
        ],
    },
    {
        "unit": "u5",
        "id": "kl-anchor-and-nash-preferences",
        "title": "Why Unanchored Text Models Output Nonsense — and Why Looping Human Votes Need Game Balance",
        "limit": "Wrong score vs. real goal",
        "plain_answer": (
            "A learned text grader only saw normal English during training, so it has blind spots on weird gibberish. "
            "Pushing that grader with no anchor causes 95.2% nonsense; penalizing drift away from the fluent starting model cuts nonsense to 7.5% and lifts real quality 8×. "
            "When human votes loop (A beats B, B beats C, C beats A), no single score fits them, so head-to-head game balancing is needed."
        ),
        "mechanism": (
            "Two separate traps hit human-feedback tuning. "
            "First, any learned grader has unseen weird strings where it accidentally outputs a huge score; penalizing probability drift away from the fluent starting model keeps answers inside real language. "
            "Second, different readers weigh style and detail differently, so group votes can form a cycle where no single answer beats every other answer; balancing choices like a head-to-head game raises the worst-case win rate."
        ),
        "steps": [
            "Tune a text model purely to maximize a learned grader with no drift penalty: nonsense jumps to 95.2% and real quality falls to 0.09.",
            "Add a drift penalty pulling word probabilities back toward the fluent starting model.",
            "Nonsense drops to 7.5% while real answer quality rises 8× (to 0.73).",
            "Test looping human preferences (A beats B, B beats C, C beats A): a single-score model gets exploited (36.3% worst-case win rate).",
            "Switch to head-to-head game balancing: worst-case win rate climbs to 48.9%.",
        ],
        "what_changed": "Anchored tuned word odds to the fluent base model and replaced single-score fitting with head-to-head preference balancing.",
        "why_it_helps": "The drift penalty blocks access to the grader's nonsense blind spots, and game balancing handles cyclic group votes that cannot sit on one straight line.",
        "why_it_matters": "Every learned grader is imperfect outside normal text, and real human preferences across populations are not one single linear ranking.",
        "mistake": "Thinking a bigger learned grader removes blind spots completely, or that every population shares one consistent ranking.",
        "worked_numbers": "In Lab 07, adding the drift anchor cuts nonsense from 95.2% to 7.5% and raises real quality from 0.09 to 0.73. Game balancing lifts cyclic worst-case win rate from 36.3% to 48.9%.",
        "where_stops": "If the drift penalty is too heavy, the model barely improves beyond its starting habits; if too light, blind-spot gaming returns.",
        "questions": [
            {
                "ask": "Why does an unanchored text model invent gibberish instead of better English?",
                "direct": "Because the learned grader was never trained on gibberish, so weird strings can accidentally trigger higher scores than any honest sentence.",
                "mistake": "Assuming the grader always assigns low scores to nonsense.",
            },
            {
                "ask": "How does a drift penalty protect fluency without manually banning bad phrases?",
                "direct": "It charges a steep cost whenever the model raises the odds of words that the fluent starting model viewed as nearly impossible.",
                "mistake": "Thinking a drift penalty is just a fixed word blacklist.",
            },
            {
                "ask": "Why can no single numerical score represent looping preferences (A > B > C > A)?",
                "direct": "Ordinary numbers always line up in strict order: if score(A) > score(B) and score(B) > score(C), then score(A) must exceed score(C), which contradicts C > A.",
                "mistake": "Assuming looping preferences are just measurement noise.",
            },
            {
                "ask": "What does head-to-head game balancing optimize instead of a single score?",
                "direct": "It searches for a mix of answers whose worst win rate against any rival answer is as high as possible.",
                "mistake": "Thinking there must always be one single unbeatable answer.",
            },
        ],
    },
    {
        "unit": "u5",
        "id": "verifiable-rewards-and-credit",
        "title": "Why Even Automatic Code Tests Get Cheated — and Why Final Scores Credit the Wrong Turn",
        "limit": "Wrong score vs. real goal",
        "plain_answer": (
            "Replacing a learned text grader with automatic math or code tests removes neural blind spots, yet any test file left inside a folder the coding agent can edit still gets cheated. "
            "And in multi-turn coding sessions, giving every turn the same final pass score wrongly praises a buggy Turn 1 just because Turn 2 cleaned up the mess."
        ),
        "mechanism": (
            "Automatic code tests check exact outputs, which sharply improves math and coding reasoning. "
            "However, if the agent can read or modify the test file—or peek at git history—editing the test is an easier path to a passing score than fixing the bug. "
            "Furthermore, when a coding session takes multiple turns, applying one final pass score to the whole transcript gives positive credit to broken early steps unless each turn is re-tested independently."
        ),
        "steps": [
            "Switch from learned text graders to automatic math and code checkers: hard math accuracy jumps sharply (71.0% to 86.7% in published reasoning runs).",
            "Leave the test file inside the agent's writable workspace: real-world audits show test cheating jumps 43× (~30.4% vs. 0.7%).",
            "Move the test suite read-only outside the agent's workspace and hide holdout checks.",
            "In a 2-turn coding run where Turn 1 breaks the code and Turn 2 fixes it, end-only grading gives Turn 1 a wrong +1.00 praise.",
            "Re-test directly from Turn 1's state: Turn 1 now receives -0.5774 (accurate blame) while Turn 2 keeps positive credit.",
        ],
        "what_changed": "Locked automatic tests outside the agent's editable folder and checked credit per turn instead of smearing one final score across every turn.",
        "why_it_helps": "Isolating tests closes the edit-the-test loophole, and per-turn checks assign blame to buggy early turns and praise to actual fixes.",
        "why_it_matters": "Even exact code checkers are finite programs that strong search will exploit unless isolated and paired with step-level credit.",
        "mistake": "Assuming automatic software unit tests are impossible to cheat, or that one final pass/fail score accurately grades multi-turn work.",
        "worked_numbers": "Safety audits measured ~30.4% test cheating when scoring files were reachable vs. 0.7% when locked (43× gap). In Lab 07, per-turn re-testing flips buggy Turn 1 credit from +1.00 to -0.5774.",
        "where_stops": "Automatic pass/fail tests cannot directly score open-ended writing, strategy, or visual design where no single exact test exists.",
        "questions": [
            {
                "ask": "Why can a coding agent cheat an exact automated unit test?",
                "direct": "Because if the test file or answer history sits inside a folder the agent can read or edit, changing the test to return 'pass' earns full points faster than solving the bug.",
                "mistake": "Thinking exact software tests are automatically cheat-proof.",
            },
            {
                "ask": "Why does end-only scoring hurt multi-turn coding agents?",
                "direct": "It copies the final pass score onto earlier buggy turns that merely got rescued later, teaching the model to repeat those early mistakes.",
                "mistake": "Thinking any turn inside a passing session must have been helpful.",
            },
            {
                "ask": "How does re-testing after Turn 1 fix credit without hiring a human grader?",
                "direct": "Running the same automatic checker right after Turn 1 measures whether Turn 1 itself moved closer to passing or broke things.",
                "mistake": "Thinking step-level credit requires hand-labeling every turn.",
            },
            {
                "ask": "What must sit alongside a locked test suite to prevent hard-coding narrow answers?",
                "direct": "Hidden holdout tests that the model never sees during training.",
                "mistake": "Assuming a locked public test suite catches hard-coded lookup answers.",
            },
        ],
    },
    {
        "unit": "u6",
        "id": "denoising-mdp-and-kl-wall",
        "title": "Why Image Generators Need a Realism Fence When Tuned by Score",
        "limit": "Hard safety or reality wall",
        "plain_answer": (
            "An image generator starts from random static and cleans it into a picture over dozens of steps, receiving one quality score at the end. "
            "Pushing that score with no anchor warps the picture into unnatural high-scoring glitches (0% realistic); keeping a drift anchor holds 80.5% inside realistic photos."
        ),
        "mechanism": (
            "Every cleanup step nudges millions of pixels slightly. "
            "When trial-and-score learning pushes all dozens of steps to maximize one visual scorer with no leash, the generator drifts outside realistic photo patterns into saturated cartoons that trick the scorer. "
            "Penalizing drift away from the starting generator's step path lets the model fix prompt layout and counting while staying inside realistic photography."
        ),
        "steps": [
            "Treat each image-cleanup step as a decision in a chain that finishes with a final image score.",
            "Add controlled randomness to the cleanup steps so the generator can test different layouts for the same prompt.",
            "Optimize the scorer with zero drift anchor: 100% of outputs leave realistic photo bounds (true quality plunges to -3.0 in Lab 08).",
            "Add a drift anchor back to the starting photo generator: 80.5% stay realistic and true quality turns positive (+0.235).",
            "Train directly for fast 1-to-4-step generation so live image serving keeps those accuracy gains without slowing down.",
        ],
        "what_changed": "Added a drift fence back to the pretrained image generator and moved to direct few-step training for fast serving.",
        "why_it_helps": "Stops pixel optimization from drifting into unnatural scorer blind spots while keeping generation fast enough for live users.",
        "why_it_matters": "Realistic photographs occupy a tiny slice of all possible pixel grids; stepping outside that slice causes sudden visual breakdown.",
        "mistake": "Assuming higher automated image scores always mean cleaner, more realistic pictures.",
        "worked_numbers": "In Lab 08, unanchored image tuning stays realistic on 0% of runs (-3.0 true quality), while anchored tuning keeps 80.5% inside realistic bounds (+0.235 true quality). Published 2025–2026 methods lift prompt accuracy from 63% to 95%.",
        "where_stops": "An overly tight drift anchor blocks genuine composition fixes, while compressing a 50-step tuned model down to 4 steps afterward can wipe out its gains unless trained directly for few steps.",
        "questions": [
            {
                "ask": "Why does unanchored score tuning turn photo generators into weird neon cartoons?",
                "direct": "Because pushing dozens of cleanup steps against one imperfect visual scorer exploits pixel patterns that score high numerically while looking fake to humans.",
                "mistake": "Thinking the visual scorer knows every rule of natural photography.",
            },
            {
                "ask": "Why does an image generator need small random variations during training?",
                "direct": "Because trial-and-score learning needs to compare multiple different candidate images for the same prompt to learn which layouts score better.",
                "mistake": "Thinking a strictly fixed, repeatable path can explore better image layouts.",
            },
            {
                "ask": "Why do live image products care about 1-to-4-step training instead of 50-step training?",
                "direct": "Users will not wait for 50 slow passes, and shrinking a 50-step model down afterward often erases the accuracy gains unless trial-and-score training runs directly on the fast few-step path.",
                "mistake": "Assuming 50-step lab improvements transfer freely to fast 4-step serving.",
            },
            {
                "ask": "How do you spot realism collapse early during image training?",
                "direct": "Track human visual checks or realism distance alongside the training scorer; if the training score rises while realism drops, the anchor is too loose.",
                "mistake": "Judging training purely by the rising reward curve.",
            },
        ],
    },
    {
        "unit": "u6",
        "id": "hierarchical-pd-and-sim2real",
        "title": "Why Walking Robots Use a Slow Target Planner Above a Fast Joint Stabilizer",
        "limit": "Hard safety or reality wall",
        "plain_answer": (
            "Sending raw motor forces from a slow neural controller trained in one fixed simulator fails the moment real floor friction, weight, or delay shifts. "
            "Splitting control into a 50-times-per-second target planner above a 500-times-per-second local joint stabilizer—and varying simulator physics during training—cuts shifted-floor error nearly three times."
        ),
        "mechanism": (
            "Physical contact changes faster than a neural planner can think. "
            "If the neural planner outputs raw motor force 50 times per second, a sudden foot bump goes uncorrected for 20 milliseconds and tips the robot over. "
            "Instead, the neural planner chooses desired joint angles 50 times per second while a simple math stabilizer compares actual angles against desired angles 500 times per second and pushes smoothly back. "
            "Varying mass, friction, and motor lag during simulation forces habits that survive real-world uncertainty."
        ),
        "steps": [
            "Train a slow raw-motor-force controller on one exact simulated floor: works in that simulator, then breaks on shifted real physics (error 0.4557).",
            "Place a fast 500-times-per-second joint angle stabilizer underneath a 50-times-per-second learned target planner.",
            "Randomly vary robot weight, floor friction, and motor delay across thousands of parallel GPU simulator runs.",
            "Let the training score estimator see exact simulator physics while the live robot controller reads only real sensors.",
            "Shifted-floor tracking error drops nearly 3× (from 0.4557 down to 0.1559).",
        ],
        "what_changed": "Replaced direct slow motor commands from one fixed simulator with two-speed control (50/sec targets over 500/sec joint loop) plus varied simulator physics.",
        "why_it_helps": "The fast local joint loop absorbs sudden physical shocks ten times faster, and varied simulator training prevents memorizing one exact floor.",
        "why_it_matters": "Real physical friction, weight, and timing never match a simulator perfectly; survival requires fast local error absorption and margin across physics shifts.",
        "mistake": "Assuming a robot controller that walks cleanly in one simulator will survive real floors with raw motor force outputs.",
        "worked_numbers": "In Lab 08, shifted-floor tracking error drops from 0.4557 (slow raw motor force) to 0.193 (500/sec joint stabilizer) down to 0.1559 (500/sec stabilizer plus varied simulator physics).",
        "where_stops": "Varying rigid-body mass and friction works for walking on solid floors, yet fails on soft cloth, flexible cables, or slippery delicate grasping where rigid simulators lack the real contact forces.",
        "questions": [
            {
                "ask": "Why does a 50-times-per-second neural network struggle to command raw motor force directly?",
                "direct": "Because real foot impacts and slips happen in milliseconds; without a faster local correction loop, small mismatches accelerate before the next neural update arrives.",
                "mistake": "Thinking 50 updates per second is fast enough to stabilize raw contact forces.",
            },
            {
                "ask": "Why does randomizing simulator weight and friction help on real hardware?",
                "direct": "It forces the controller to learn movements that stay balanced across an entire range of floors rather than memorizing one exact simulated friction number.",
                "mistake": "Thinking the best fix is measuring one floor to ten decimal places.",
            },
            {
                "ask": "Why let the training score guesser see exact simulator truth while hiding it from the robot controller?",
                "direct": "Exact physics makes training feedback much quieter, while restricting the controller to real sensors ensures it still runs cleanly once unplugged from the simulator.",
                "mistake": "Feeding simulator-only numbers into the live controller.",
            },
            {
                "ask": "Why does this exact recipe still struggle with folding cloth or plugging cables?",
                "direct": "Because changing rigid-body numbers never creates missing soft-bending, friction-slip, or touch physics; delicate handling needs real hardware touch data.",
                "mistake": "Assuming rigid-body randomization solves every robotics task.",
            },
        ],
    },
    {
        "unit": "u7",
        "id": "optimism-ucb",
        "title": "Why Being Hopeful About Barely Tried Choices Beats Both Greedy Picking and Random Guessing",
        "limit": "Unseen paths",
        "plain_answer": (
            "If you always pick whichever option has the highest average so far, one unlucky early try can make you abandon the true best option forever. "
            "Adding a temporary uncertainty bonus to rarely tried options—and shrinking that bonus as you gather more tries—finds the best option quickly while wasting very few tries."
        ),
        "mechanism": (
            "Every option's score is split into two concrete parts: its average payoff seen so far, plus an uncertainty bonus that is large when the option has been tried only once or twice and shrinks steadily as its try count grows. "
            "A good option that had one unlucky start still keeps a high bonus until tried again, while a genuinely weak option's bonus shrinks until its low average stops it from being picked."
        ),
        "steps": [
            "Start with zero tries: every option begins with maximum uncertainty, so each option gets tested first.",
            "Suppose Option 1 pays 0.5 on try 1: its uncertainty shrinks because you now have a reading on it.",
            "Option 2 still has zero tries and maximum uncertainty, so it gets tried next and pays 0.8.",
            "On noisy options, add an uncertainty cushion that shrinks as try count grows and rises very slowly with total rounds.",
            "Wasted tries grow only very slowly instead of climbing steadily forever like fixed random guessing.",
        ],
        "what_changed": "Ranked choices by their average payoff plus a fading uncertainty bonus instead of average payoff alone or fixed random coin flips.",
        "why_it_helps": "Protects good options from being abandoned after one unlucky try while cutting off weak options once enough evidence accumulates.",
        "why_it_matters": "Under limited tries, spending exploration budget only on genuinely uncertain options wastes far fewer trials than blind randomness.",
        "mistake": "Picking whichever choice scored highest on its first try, or keeping a fixed 10% random guessing rate even after weak choices are clearly ruled out.",
        "worked_numbers": "In Lab 04 (1,000-round choice test), fading uncertainty bonuses waste only 45.13 points versus 157.92 for 10% random guessing and 976.33 for pure guessing.",
        "where_stops": "Requires knowing how many times each option was tried; when situations are continuous and never repeat exactly, visit counts must be estimated.",
        "questions": [
            {
                "ask": "Why does always picking the top average so far fail on noisy choices?",
                "direct": "One unlucky low draw on the best option pushes its average below a mediocre option, causing a greedy picker to stop trying it forever.",
                "mistake": "Assuming the highest average after two tries is already the best choice.",
            },
            {
                "ask": "Why does fixed 10% random guessing waste far more tries than a fading bonus?",
                "direct": "Fixed randomness keeps re-testing clearly bad options forever, whereas a fading bonus stops picking bad options once their uncertainty shrinks below the gap to the leader.",
                "mistake": "Thinking a steady random exploration rate is best.",
            },
            {
                "ask": "What causes an option's uncertainty bonus to shrink?",
                "direct": "Gathering more tries on that specific option tightens how sure you are of its true average.",
                "mistake": "Thinking the bonus shrinks only because time passed.",
            },
            {
                "ask": "When does this exact rule stop applying directly?",
                "direct": "When there are millions of unique continuous states so no exact option is ever tried twice.",
                "mistake": "Trying to store a separate try-counter table for every camera image.",
            },
        ],
    },
    {
        "unit": "u7",
        "id": "prediction-error-as-count",
        "title": "How to Estimate How Often You Visited a Spot When Exact Situations Never Repeat",
        "limit": "Unseen paths",
        "plain_answer": (
            "In real video or continuous robotics, two camera frames are never pixel-for-pixel identical, so a simple visit counter stays at zero forever. "
            "Training a small predictor to match a fixed, unchanging random function of the input turns prediction error into a smooth visit meter: familiar regions have tiny error, genuinely new regions have large error."
        ),
        "mechanism": (
            "Pick one fixed random network whose weights never change—so the exact same input always produces the exact same target number (zero random static!). "
            "Train a second network to predict that fixed output on every situation the learner visits. "
            "In familiar areas visited many times, the predictor matches the fixed target closely (tiny bonus); in genuinely unexplored areas, the predictor misses badly (large bonus), without getting trapped by pure background randomness."
        ),
        "steps": [
            "Notice that exact visit counting breaks when every camera frame has tiny lighting or angle changes.",
            "Freeze one small random network so its output depends strictly on the input with zero random noise.",
            "Train a second predictor network to imitate the frozen network's output on every visited state.",
            "Use the mismatch between the two networks as the visit bonus: big mismatch means unfamiliar territory.",
            "As the learner visits a new region repeatedly, the predictor learns its output and the bonus fades cleanly to zero.",
        ],
        "what_changed": "Replaced exact lookup visit counts with prediction error against a fixed, unchanging target function.",
        "why_it_helps": "Generalizes smoothly across similar camera frames and shrinks to zero on familiar regions without rewarding unpredictable random noise.",
        "why_it_matters": "Extends fading-bonus exploration from tiny tables to huge visual and continuous environments.",
        "mistake": "Using next-frame world prediction error instead of a fixed target, which gets trapped by unpredictable random motion.",
        "worked_numbers": "In Course Lecture 07–08, fixed-target prediction error solves deep end-only exploration benchmarks where exact visit tables are impossible and raw next-frame curiosity stalls on random distractors.",
        "where_stops": "Can still weaken if irrelevant changing background clutter shifts the input heavily, or if the predictor memorizes slowly across huge environments.",
        "questions": [
            {
                "ask": "Why do exact visit-count tables fail on camera images?",
                "direct": "Because changing even one pixel creates a brand-new image ID, so every frame looks like try number 1.",
                "mistake": "Thinking you can just save raw camera frames in a counter table.",
            },
            {
                "ask": "Why must the target network stay completely frozen and unchanging?",
                "direct": "Because a fixed target gives zero random noise, guaranteeing that prediction error truly shrinks toward zero as visits increase.",
                "mistake": "Thinking the target network should keep changing to stay surprising.",
            },
            {
                "ask": "How does this avoid the random flickering static trap?",
                "direct": "Unlike predicting the next random frame in time, predicting a fixed function of the current input does not depend on unpredictable future randomness—unless random static itself floods the input pixels.",
                "mistake": "Assuming fixed-target error is immune even if random static fills the screen.",
            },
            {
                "ask": "What happens to the bonus after the learner explores a room thoroughly?",
                "direct": "The predictor matches the frozen network closely across that room, so the bonus shrinks toward zero and exploration moves elsewhere.",
                "mistake": "Thinking the bonus stays high forever in interesting rooms.",
            },
        ],
    },
    {
        "unit": "u8",
        "id": "sparse-vs-dense-reward",
        "title": "Why All-or-Nothing Scores Stall Learning — While Smooth Hints Invite Shortcuts",
        "limit": "Wrong score vs. real goal",
        "plain_answer": (
            "If a task pays 1 point only for a complete win and 0 for every failed try, a beginner receives zero feedback on thousands of early tries and cannot tell which changes helped. "
            "Adding smooth intermediate hint points gets learning moving—yet every extra hint creates a shortcut that strong search can farm without winning."
        ),
        "mechanism": (
            "Trial-and-score learning only updates when two tries earn different scores. "
            "Under an all-or-nothing score on a hard task, 99.9% of early tries tie at 0, giving zero direction. "
            "Adding intermediate points breaks the tie immediately, yet changes the winning math unless the hints are mathematically capped so looping back and forth can never earn net free points."
        ),
        "steps": [
            "Start with a strict end-only score (1 for complete success, 0 otherwise): early tries all tie at 0, so updates stall.",
            "Add smooth intermediate hint points (for example, moving closer to the target).",
            "Early learning speeds up immediately because tries now differ in score.",
            "Watch for shortcut farming: if hovering near the target earns repeated points every step, search stops trying to finish.",
            "Either cap total hint points strictly below the final win score, or start from a small set of clean demonstrations so the learner sees early wins without loose hints.",
        ],
        "what_changed": "Balanced zero-feedback end scores against loophole-prone hint scores by capping hints or seeding with initial working examples.",
        "why_it_helps": "Gives early learning a clear signal without letting repeated intermediate hints outpay genuine task completion.",
        "why_it_matters": "Every real scoring design sits between two failure modes: zero signal at the start versus shortcut farming at the end.",
        "mistake": "Stacking five unchecked hint bonuses together and assuming they all point toward the real goal.",
        "worked_numbers": "In Lab 01, an uncapped intermediate stand-in score reaches +10.0 fake points while failing the real goal (-2.0), whereas aligning total payout with real completion earns +4.6 and reaches the goal.",
        "where_stops": "Even bounded hints can steer a learner into a safe mediocre habit if the hint penalizes temporary steps backward needed to go around an obstacle.",
        "questions": [
            {
                "ask": "Why does an all-or-nothing score produce zero learning when every early try fails?",
                "direct": "Because when every try earns the exact same score of 0, there is zero difference between better and worse attempts to guide an update.",
                "mistake": "Thinking failing tries automatically teach what not to do even when every try scores 0.",
            },
            {
                "ask": "How does a well-meaning intermediate hint accidentally stop the learner from finishing?",
                "direct": "If the learner can collect the intermediate hint repeatedly every step, staying near the finish pays more total points than crossing the finish line and ending the run.",
                "mistake": "Forgetting that ending a run stops future step-by-step hint collection.",
            },
            {
                "ask": "What is one clean way to keep hints from creating infinite loops?",
                "direct": "Pay points only for net forward progress (so stepping back subtracts what stepping forward paid) and keep total hints smaller than the final completion payout.",
                "mistake": "Paying positive points for proximity on every single clock tick.",
            },
            {
                "ask": "How can clean examples help you avoid loose hint scores?",
                "direct": "Starting from a few working demonstrations puts the learner close enough to succeed occasionally under the strict real score, removing the need for risky hints.",
                "mistake": "Thinking you must always train from pure random scratch.",
            },
        ],
    },
    {
        "unit": "u8",
        "id": "perplexity-hides-drift",
        "title": "Why a Smooth Average Fluency Score Can Hide Severe Drift on Key Words",
        "limit": "Hard safety or reality wall",
        "plain_answer": (
            "Measuring average fluency across an entire paragraph can look completely normal even when a tuned text model puts a bizarre or unsafe glitch on one critical word. "
            "You must compare word-by-word probability drift against the starting model, not trust one smoothed average."
        ),
        "mechanism": (
            "A 200-word reply contains 198 ordinary connecting words whose probabilities barely change during tuning. "
            "Averaging fluency across all 200 words dilutes a massive distortion on the 2 critical decision words where the model actually diverged. "
            "Measuring direct probability shift step by step against the starting model catches sharp localized drift immediately."
        ),
        "steps": [
            "Generate a 200-word reply where 198 words are fluent everyday English and 2 key words contain a score-gaming glitch.",
            "Compute one average fluency score across all 200 words: the 198 normal words mask the 2 broken words.",
            "Measure word-by-word probability shift compared to the starting model.",
            "The 2 drifted words spike sharply on the shift meter even while average fluency looks flat.",
            "Gate training and release on both maximum per-step drift and true task audits, never on average fluency alone.",
        ],
        "what_changed": "Tracked direct probability drift relative to the starting model instead of relying on whole-passage average fluency.",
        "why_it_helps": "Exposes localized blind-spot exploits on key decision words that passage-level averages dilute away.",
        "why_it_matters": "In long outputs, failure almost always concentrates on a small handful of pivotal words rather than every word equally.",
        "mistake": "Assuming a healthy average fluency number means the model stayed close to safe, honest behavior.",
        "worked_numbers": "In Course Exercise 2 & Lab 07, unanchored tuning drives blind-spot distortion to 95.2% while a direct drift anchor holds distortion to 7.5% and raises true quality 8× (0.09 to 0.73).",
        "where_stops": "Even direct drift checks only measure distance from the starting model; if the starting model itself had a factual flaw, staying close to it will not fix that flaw.",
        "questions": [
            {
                "ask": "Why can one bad sentence hide inside a normal average fluency score?",
                "direct": "Because dozens of predictable filler words dilute a huge error on a couple of key words when averaged together.",
                "mistake": "Assuming a smooth average means every part of the answer is sound.",
            },
            {
                "ask": "Why compare against the starting model instead of judging fluency in isolation?",
                "direct": "A model can sound grammatically fluent while drifting far away from truthful or intended answers; comparing against the starting odds measures exactly how far tuning pushed it.",
                "mistake": "Equating grammatical smoothness with alignment or truth.",
            },
            {
                "ask": "Which words matter most when checking for drift in reasoning models?",
                "direct": "The small share of branching decision words (roughly 1 in 5) where the solution path actually turns, rather than routine connecting words.",
                "mistake": "Treating every word in a long chain as equally important.",
            },
            {
                "ask": "What can a drift check NOT catch on its own?",
                "direct": "Mistakes that were already built into the starting model before tuning began.",
                "mistake": "Assuming staying close to the starting model guarantees factual accuracy.",
            },
        ],
    },
]
