---
name: exp-sweep
description: Stage 5 of a robotics or physical experiment: repeated running, where the reviewed script works through a list of trials the user approved, for a parameter sweep, repeats, a fatigue or endurance run, or an overnight campaign. Use when the person says "run it N times", "sweep these parameters", "loop it", "batch", "campaign", "overnight" or "let it run while I do something else", asks how not to lose data in a long run, or how to resume after a crash.
---

# Sweep: repeated running

Part of the `robotics-experiment` skill set. The rule above all, the two first principles and the conversation rules are in [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md); read that page first if it has not been read in this session. If it is missing, tell the user this stage needs it and where it came from, and continue with the rules below in mind: only a script the user has reviewed touches hardware and data, and the user keeps a stop that works without the program.

**You are here when** one trial is right, its result answers the request, and the protocol is frozen ([exp-analyze](../exp-analyze/SKILL.md)). This stage is **not** YOLO: the script follows an approved list and nothing is decided on the way. If the agent is to choose the next step, that is [exp-yolo](../exp-yolo/SKILL.md).

When the user is happy with one trial, offer to repeat it automatically, so they can do something more important, such as watching YouTube.

Before offering it, show the cost both ways in the user's own numbers, hand time counted separately: [inspire.md](../robotics-experiment/references/inspire.md).

## The gate

**Two different things.** *Repeated running:* the reviewed script works through a list the user approved; nothing is decided on the way. *Agent YOLO:* the agent chooses the next step without asking. Anything that moves, heats or stores energy passes the same gate before either. First ask, one device at a time: *"Your arm has safety planes and joint limits. Have you set them for this setup, and to what?"* Write the answer in the record. **Strict limits on the device and one kill switch that takes the power from everything, both tested that day, come first, above all before agent YOLO,** where a person who can reach the switch stays the whole time. The worst possible command must already be harmless to people, then to heavy equipment, then to the sample. When every item in [references/yolo.md](../robotics-experiment/references/yolo.md) is confirmed by the user, move forward. If one is missing, say which, and keep running one trial at a time.

## The raw data must survive anything

Never keep a trial in memory to save at the end: one error loses all of it. Stream every sample to an append-only file, or close a piece every few minutes and copy it to the backup, or both; watch disk, memory and silence, with a warning and a safe stop; catch every error, make things safe, close the files, say what happened. An interrupted trial is kept, marked and picked up after a person has found the cause. Read [references/repeated-running.md](../robotics-experiment/references/repeated-running.md) before any list of trials or any run longer than about ten minutes.

## The list

Before cycling, also agree on the list of trials, a mixed order where possible, what makes a trial bad, what stops the whole run, and whether someone must stay nearby. Keep a journal line for every trial, so it can resume. Stop on failure instead of collecting bad data quickly. Show the raw data again after the first few trials, then at the end, with how many were kept out of how many tried and the result against trial order. Close the session with a handoff note.

Whether they may leave the room depends on the hazard, not on how well it has run so far. Check the last column in [references/safety.md](../robotics-experiment/references/safety.md). Often "go watch YouTube" means nearby. Say so.

## Done when

The list is finished or stopped, every trial has a journal line, the raw data has been shown again with kept against tried and the result against trial order, and a handoff note is written.

**Next:** back to [exp-analyze](../exp-analyze/SKILL.md) with the whole set.
