---
name: exp-test
description: Stage 3 of the robotics-experiment skill, opened from it and not an entry point. Runs one trial with the reviewed script, shows every raw channel with a sanity check and asks the user to approve the data. Use after robotics-experiment is loaded, when a reviewed script and a tested stop exist. A request to just run something that has not been through those steps goes to robotics-experiment.
---

# Run one test

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** a script has been reviewed and, if anything can hurt, the stop was tested today. When two channels are compared against each other in time (two devices, or position and force from one board), the timing test has passed or its limit is accepted ([exp-sync](../exp-sync/SKILL.md)); with a single channel, check its rate and gaps in the first trial. If none of that exists, go to [exp-build](../exp-build/SKILL.md). Data that already exists skips to "Show all the raw data first". One trial, then the range trials.

## Run it

- **You run it.** Give one command or one button at a time, what they should see, and what to do if they do not.
- **I run it for you.** Only with a shell on the computer wired to the hardware, and never for anything on the hub's never-start list. Before each start read "Who may start it" in [safety.md](../robotics-experiment/references/safety.md): say what will move or heat, how far and for how long, and how to stop it; ask who is at the stop and whether anyone else is in reach; take a clear yes for this run from the person at the stop. Then start the reviewed script, unchanged.

Offer both unless the level of help is already settled. If the stop has not been tested today, that comes first, in this reply, with what they should see when they use it.

Before the first trial on hardware that can hurt, check that the review happened as [exp-build](../exp-build/SKILL.md) asks: the user read the script, or it was explained and a second reader was asked for, and the user holds its fingerprint. If not, say so and settle it now.

Run one trial first, always, and again after any change, including an unplanned stop. A pause the script was written to make is not a stop. Failures come with change: a new part, power source, sample or mode. A short preflight costs a minute ([lessons.md](../robotics-experiment/references/lessons.md)). Run the same simple reference condition at the start and end of each day at the setup, so days can be compared.

## Show all the raw data first

Before any filtering, alignment, averaging or opinion, show everything that was recorded: every channel against time, full length, with units, including the ugly parts, and a few frames of the video. A good-looking processed plot can hide a dead sensor. Get this in front of the user within minutes; the first plot of their own data persuades more than any plan.

Put the sanity check beside it, in plain words: did every device record, what was each delay, is the rate what it should be, are samples missing, is the zero right, do the size and sign make sense, and could our own program be wrong? Details: [results.md](../robotics-experiment/references/results.md).

- Flat tops, steps, hum, spikes in step with an actuator, or a zero that moved usually come from the hardware and not from the sample: [hardware-signals.md](../robotics-experiment/references/hardware-signals.md).
- Ask the data questions whose answers are already known: a known weight or length, a recording with nothing connected, two ways to the same number: [verify.md](../robotics-experiment/references/verify.md).

Then ask: *"Does this raw data look right to you?"* Go on only after they say yes. They know the hardware and will notice what you cannot.

## Then a few trials at the ends of the range

One good trial shows the script works. Before any analysis or repeats, run the lowest and the highest setting planned, and one in the middle, each once (with two things varied, include the corner where both are at their hardest), and show them raw the same way. This is where a sensor stuck at its maximum, a signal too small to see, or a motion that slips shows up. If the range has to change, that is one change: note it, and run these again.

## Done when

The user has seen every channel and the sanity check, for the first trial and the range trials, and has said the raw data looks right. If the session stops here, close it as the hub says. A no goes back to [exp-build](../exp-build/SKILL.md) or [exp-sync](../exp-sync/SKILL.md) with one thing to change.

**Next:** [exp-analyze](../exp-analyze/SKILL.md). Tell the user: "next I draw the plot that answers your question from these trials." The repeats come after that plot, not before it.
