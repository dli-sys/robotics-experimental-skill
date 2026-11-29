---
name: exp-test
description: Stage 3 of a robotics or physical experiment. Run one trial with the reviewed script, show all raw data and a sanity check, and get the user to approve the data. Use when a setup and script are ready and the person wants to run it, try it once, do a first or pilot trial, asks "can you run it for me", or has just recorded something and wants to know whether the data is good, complete or trustworthy.
---

# Run one test

Part of the `robotics-experiment` skill set. The rule above all, the two first principles and the conversation rules are in [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md); read that page first if it has not been read in this session. If it is missing, tell the user this stage needs it and where it came from, and continue with the rules below in mind: only a script the user has reviewed touches hardware and data, and the user keeps a stop that works without the program.

**You are here when** the script is reviewed and the rate and latency test has passed or its limit is accepted ([exp-sync](../exp-sync/SKILL.md)). One trial only.

## Run it

Offer both, and let the user pick:

- **You run it.** Give one command or one button at a time, what they should see, and what to do if they do not.
- **I run it for you.** After a clear yes, start the reviewed script, unchanged, on their behalf, tell them what to watch and how to stop it, and report when it ends.

Run one trial first, always, and again after **any** change, including a stop. Failures come with change: a new part, power source, sample or mode. A short preflight list costs a minute. What real campaigns taught: [references/lessons.md](../robotics-experiment/references/lessons.md).

Run the same simple reference condition at the start and end of each day at the setup, so days can be compared.

## Show all the raw data first

Before any filtering, alignment, averaging or opinion, show everything that was recorded: every channel against time, full length, with units, including the ugly parts, and a few frames of the video. A good-looking processed plot can hide a dead sensor.

Put the sanity check beside it, in plain words: did every device record, what was each latency, is the synced rate what it should be, are samples missing, is the zero right, do the size and sign make sense, and could **our own program** be wrong? Details: [references/results.md](../robotics-experiment/references/results.md).

Then ask: *"Does this raw data look right to you?"* Go on only after they approve it. They know the hardware and will notice what you cannot.

Flat tops, steps, hum, spikes in step with an actuator, or a zero that moved usually come from the hardware and not from the sample: [hardware-signals.md](../robotics-experiment/references/hardware-signals.md).

Verify with questions whose answers are already known: a known weight or length, a recording with nothing connected, two ways to the same number: [verify.md](../robotics-experiment/references/verify.md).

## Done when

The user has seen every channel and the sanity check, and has answered the question "does this raw data look right?" with a yes. A no goes back to [exp-build](../exp-build/SKILL.md) or [exp-sync](../exp-sync/SKILL.md) with one thing to change.

**Next:** [exp-analyze](../exp-analyze/SKILL.md).
