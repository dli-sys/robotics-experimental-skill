---
name: exp-yolo
description: Stage 6 of a robotics or physical experiment: agent YOLO, where the agent itself chooses the next trial or parameter without asking each time. Use only when the person explicitly asks the agent to take over, explore, optimize, search or "run the whole experiment yourself", or says "yolo" or "full auto". Not for a script repeating an approved list, which is exp-sweep.
---

# Agent YOLO

Part of the `robotics-experiment` skill set. The rule above all, the two first principles and the conversation rules are in [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md); read that page first if it has not been read in this session. If it is missing, tell the user this stage needs it and where it came from, and continue with the rules below in mind: only a script the user has reviewed touches hardware and data, and the user keeps a stop that works without the program.

**You are here only when** the user has asked for it in clear words and repeated running already works on this setup ([exp-sweep](../exp-sweep/SKILL.md)). Never suggest this stage as a shortcut, and never enter it because things have gone well so far.

**The fear, in order:** a person is hurt; heavy equipment or a robot goes out of control; the sample is broken.

## The gate

Read [yolo.md](../robotics-experiment/references/yolo.md) and confirm every item with the user, one device at a time. In short:

- Strict limits set **on the devices** by the user (safety planes, joint limits, current, temperature, speed), tested that day. The program does not set them and cannot raise them.
- **One kill switch that takes the power from everything at once**, tested that day, always within the user's reach. A person who can reach it stays the whole time.
- The worst command the agent could send is already harmless to people, then to equipment, then to the sample.
- The agent still acts only through the reviewed script. It chooses values inside a range the user approved; it does not edit the script, the limits or the range. A changed script is reviewed again.
- Experiments on people or animals are never run this way.

If one item is missing, say which, and stay in [exp-sweep](../exp-sweep/SKILL.md) or one trial at a time.

## While it runs

Everything in [exp-sweep](../exp-sweep/SKILL.md) about streaming data, the journal, guards and stopping on failure applies unchanged ([repeated-running.md](../robotics-experiment/references/repeated-running.md)). Also write, for every step, what was chosen and why, so the user can read the reasoning afterwards. Stop and ask when a result is outside what was expected, when a limit is touched, or when the next step would leave the approved range.

## Done when

The agreed budget of trials or time is used, or a stop condition is met. Show all raw data, then the choices made and why, then the result.

**Next:** [exp-analyze](../exp-analyze/SKILL.md).
