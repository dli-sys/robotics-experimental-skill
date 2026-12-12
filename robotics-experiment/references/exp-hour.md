# The exp hour

| Hour | What it counts |
|---|---|
| **Exp hour** | usable data only |
| **Bench hour** | time spent at the setup, hands on or waiting: preparing, trials, resets, waiting, bad trials, reruns |
| **Project hour** | the whole project: bench hours plus planning, building, coding and analysis |

For repeated work, count overlapping channels once. With zero usable time, give the counts and explain the loss instead of dividing by zero. Report the bench figure, by name; the project figure is optional. When a trial lasts only seconds the aim below is out of reach by design: report good trials per bench hour as well and watch that rise.

- **Bench hours per exp hour** = bench hours ÷ exp hours
- **Project hours per exp hour** = project hours ÷ exp hours

Aim for **2 to 3 bench hours per exp hour**. The project figure has no target yet; report it so it can be learned. A rough estimate for the conventional way (unmanaged, test in the morning, analyze in the afternoon, improve the next day) is above 10; it has not been measured. Never compare the bench figure with the project figure. If only file times are known, first file to last file is a lower limit for the bench hour; say so.

## Why it grows so fast

The bench hours behind one exp hour multiply:

```
bench hours   =  time per trial ÷ data per trial     preparing, reset, waiting
                × attempts ÷ usable trials            trials thrown away
                × times the campaign is run           something was missed
```

Nothing has to be terrible. Three times the trial time, half as many attempts again, and the campaign run three times gives 3 × 1.5 × 3 = 13.5. The last factor is the cheapest to fix on paper and the most expensive at the setup.

Where the hours went, after each session: usable data / preparing and reset / waiting / bad trials / reruns, and away from the setup: planning / building and coding / analysis. Log them while they happen. Attack the largest.

The project figure adds planning, building, coding and analysis on top. Building once and reusing the program, and writing the analysis before the campaign, lower it without touching the setup.

**Time each phase of one trial** (position, reset, zero, approach, settle, data, rest, retract, zero) and draw it as a bar. The longest phase that is not data is the first to question: is this wait needed, or was it a guess that nobody revisited? On a stable setup one long rest can decide the whole bench hours per exp hour.

## What makes it grow

### A. The campaign is run again
1. **A variable was missed** and shows up later, so everything is repeated. Ten such discoveries mean ten repeats.
2. A variable was held constant but never written down, so nobody knows at what value.
3. No control, baseline or empty run to compare with.
4. Variables changed together (day, filter, operator, order), so the effect cannot be separated.
5. The expected result was never stated, so the wrong quantity was measured, or at the wrong range or rate.

### B. The data exists but nobody knows what it is
1. Ten parameters in a file name, renamed by hand: a digit dropped, 0 applied to all, two variables swapped.
2. The declared condition was not the real one: the switch was off, the filter was still on.
3. Same name used twice, or `final_v2_new`; a file overwritten.
4. Units, sign, zero or channel order not recorded.
5. Notes on paper, on a phone or in someone's memory; calibration file not kept with the data.

### C. The data was lost
1. The program crashed before saving; everything was in memory.
2. Disk full, cable loose, sleep mode, operating system update.
3. One sensor stopped or never started, and nobody looked.
4. Only processed data kept, so a better analysis is impossible.
5. The one unrepeatable shot (a break, a first use, a long build) had a single recorder.

### D. The setup changed quietly
1. Wear, fatigue, softening, drying, battery sag, temperature.
2. Sensor drift, saturation, a marker that moved or was hidden.
3. The reset was not the same each time.
4. Something broke between trials and the remaining trials recorded the broken thing.
5. Someone touched the setup; the camera was bumped; a different person ran it.

### E. The loop is slow
1. Test today, analyze tonight, discover tomorrow. Ten corrections cost ten days.
2. Setup is taken down before the data is looked at.
3. Analysis scripts are written after the data, by hand, per file.
4. Waiting: warm-up, cooling, curing, shared equipment, a person standing by to press a button.
5. Bad trials are discovered at the end instead of at the next trial.

## What brings it down

| Factor | Do this |
|---|---|
| Campaign run again | List variables before starting (below). One pilot through the **whole** path, including the final plot |
| Attempts ÷ usable | Roll call before, good or bad right after, stop on the first bad one |
| Time per trial | Automate the reset first, since it repeats most; then the trigger; then the naming |
| Slow loop | Analysis written before the campaign, run on the first trial, while the setup is still standing |
| Single shots | Two independent recorders, a rehearsal with a dummy, everything written live |

## Improving the protocol on site

The whole path must exist before the first trial: record, check, plot. Otherwise there is nothing to turn around.

1. Run one trial.
2. Within minutes, show all raw data and the sanity check, at the setup.
3. Ask for raw approval. After approval, draw the result plot and ask whether it answers the question. Identify one improvement if needed.
4. Change one thing in the protocol, raise its version, write why.
5. Run again and compare with the previous version. Keep the better one.
6. When the pilot answers the question and any range checks pass, agree to freeze the protocol. Start repeats only after the list, stop conditions and required protections are approved.

Several fixes that cannot influence the result (a clearer file name, an extra camera) can go in together. Anything that could influence the result goes alone.

Trials from different protocol versions are not pooled unless it is shown that the change does not matter. Put the version in the condition key, so they cannot be mixed by accident.

If the setup must come down before the data is understood, say what would be lost and take reference photos and a baseline trial first.

## The variable list

Before the pilot, put everything that could matter into four columns:

| Changed on purpose | Held constant (value) | Only recorded | Cannot control or record |
|---|---|---|---|

- Ask: *"If this result came out strange, what would you blame?"* Those answers are variables.
- **Record more than you change.** A logged temperature can be checked afterwards. A missing one costs a rerun.
- With many suspects, do not rerun once per variable. A screening test changes several at once in a planned pattern: up to 11 two-level variables can be screened in 12 runs (Plackett-Burman). It finds the few that matter most; it cannot separate interactions, so confirm the winners afterwards. Use it when trials are repeatable and the variables can be set independently.
- The fourth column goes into the report as a limit.

When a missed variable appears anyway: check whether it was recorded; if so, use it. If not, run a small test of that variable alone before deciding to repeat everything.
