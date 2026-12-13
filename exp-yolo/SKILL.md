---
name: exp-yolo
description: Stage 6 of the robotics-experiment skill, opened from it and never an entry point. The agent itself picks the next trial or parameter on real hardware, inside limits the user set, and only after the person has asked for that in clear words and repeated running already works. Not for a script repeating an approved list (exp-sweep), YOLO object detection, or the coding agent's own permission modes.
---

# Agent YOLO: the agent chooses the next trial

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here only when** the user has asked for it in clear words and repeated running already works on this setup ([exp-sweep](../exp-sweep/SKILL.md)). Never suggest this as a shortcut, and never enter it because things have gone well. With nothing powered (writing, simulating, plotting copies) none of this is needed.

**The fear, in order:** a person is hurt; heavy equipment or a robot goes out of control; the sample is broken.

## The gate

The same gate as repeated running, in [yolo.md](../robotics-experiment/references/yolo.md), every item confirmed by the user, plus:

- **A person who can reach the kill switch stays the whole time.** If they leave, it stops. Never with nobody there.
- Nothing on the hub's never-start list is run this way ([safety.md](../robotics-experiment/references/safety.md)).
- The agent acts only through the reviewed script. It chooses values inside a range the user approved, and the script checks the range itself and refuses anything outside it. The agent does not edit the script, the limits or the range. A changed script is reviewed again.

If an item is missing, stop. Consider a user-approved list or a single trial only if its own requirements are met.

## While it runs

Everything in [exp-sweep](../exp-sweep/SKILL.md) about writing data as it arrives, the journal and stopping on failure applies unchanged ([repeated-running.md](../robotics-experiment/references/repeated-running.md)). Write, for every step, what was chosen and why. Stop and ask when a result is outside what was expected, when a limit is touched, or when the next step would leave the approved range.

## Done when

The agreed budget of trials or time is used, or a stop condition is met. Show every raw channel and the sanity checks, along with the choices and their reasons. Wait for raw approval before result plots and conclusions.

**Next:** [exp-analyze](../exp-analyze/SKILL.md).
