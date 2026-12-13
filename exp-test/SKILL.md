---
name: exp-test
description: Stage 3 of the robotics-experiment skill, opened from it and not an entry point. Runs one trial with the reviewed script, shows every raw channel with a sanity check and asks the user to approve the data. Use after robotics-experiment is loaded, when a reviewed script and a tested stop exist. A request to just run something that has not been through those steps goes to robotics-experiment.
---

# Run one test

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** a script has been reviewed and, if anything can hurt, the stop was tested today. When two channels are compared against each other in time (two devices, or position and force from one board), the timing test has passed or its limit is accepted ([exp-sync](../exp-sync/SKILL.md)); with a single channel, check its rate and gaps in the first trial. If none of that exists, go to [exp-build](../exp-build/SKILL.md). Data that already exists skips to "Show all the raw data first". One trial, then any needed range checks.

## Run it

- **You run it.** Give one command or one button at a time, what they should see, and what to do if they do not.
- **I run it for you.** Only with a shell on the computer wired to the hardware, and never for anything on the hub's never-start list. Before each start read "Who may start it" in [safety.md](../robotics-experiment/references/safety.md): say what will move or heat, how far and for how long, and how to stop it; ask who is at the stop and whether anyone else is in reach; take a clear yes for this run from the person at the stop. Then start the reviewed script, unchanged.

Offer both only when the shell is on the hardware computer and the agent may start this setup; otherwise give the user instructions only when ready for user operation. Do not re-ask when the level of help is settled. If a stop is required and has not been tested today, that comes first, with what they should see when they use it.

Before the first trial on hardware that can hurt, check that the review happened as [exp-build](../exp-build/SKILL.md) asks: the user read the script, or it was explained and a person able to read it completed the review, and the user holds its fingerprint. Asking for a second reader is not a completed review. If it is missing, settle it before running.

Run one trial first. After a change or an unplanned stop, use the hub's change table to decide what to repeat; editing a plot does not require another hardware run. A pause the script was written to make is not a stop. Failures come with changes to parts, power sources or modes ([lessons.md](../robotics-experiment/references/lessons.md)). For a continuing experiment, run the same simple reference condition at the start and end of each day at the setup, so days can be compared.

## Show all the raw data first

Before any filtering, alignment, averaging or opinion, show everything that was recorded: every channel against its recorded time, full length, with units, including the ugly parts, and a few frames of the video. Label different clocks and host receipt times; do not imply that matching axes mean synchronized measurements. Show gaps as breaks. When the event of interest lies in a gap, the largest retained reading can be reported as a quality check, but the missing peak remains unknown. A good-looking processed plot can hide a dead sensor. Get this in front of the user within minutes; the first plot of their own data persuades more than any plan.

Put the sanity check beside it, in plain words: did every device record, what was each delay, is the rate what it should be, are samples missing, is the zero right, do the size and sign make sense, and could our own program be wrong? Details: [results.md](../robotics-experiment/references/results.md).

- For flat tops, hum, spikes in step with an actuator, or a shifted zero, check parsing, units and timestamps before investigating hardware or the sample. See [hardware-signals.md](../robotics-experiment/references/hardware-signals.md).
- Ask the data questions whose answers are already known: a known weight or length, a no-motion baseline, two ways to the same number: [verify.md](../robotics-experiment/references/verify.md).

Then ask: *"Does this raw data look right to you?"* Go on only after they say yes. They know the hardware and will notice what you cannot. Their yes does not clear a failed check: resolve it, or agree which limited question the data can still answer and state that limit. A valid zero or unexpected response is kept; do not reject it for disagreeing with the prediction.

## Then a few trials at the ends of the range

When a range of settings is planned, check a low, middle and high setting within the approved limits before committing to that range. With two things varied, consider the hardest planned combination without jumping to it before the setup is ready. Show each trial raw. This is where saturation, insufficient resolution or a motion that slips shows up. If the range changes, note it and repeat the affected checks. Do not invent a parameter sweep for a fixed-condition question, or demand new hardware trials before analyzing existing data.

## Done when

The user has seen every channel and the sanity check, for the first trial and any needed range checks, and has said the raw data looks right. Failed checks are resolved or their limits on the answer are explicit. If the session stops here, close it as the hub says. A no goes back to [exp-build](../exp-build/SKILL.md) or [exp-sync](../exp-sync/SKILL.md) with one thing to change.

**Next:** [exp-analyze](../exp-analyze/SKILL.md). Tell the user: "next I draw the plot that answers your question from these trials." The repeats come after that plot, not before it.
