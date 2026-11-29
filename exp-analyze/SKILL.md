---
name: exp-analyze
description: Stage 4 of a robotics or physical experiment. Turn approved raw data into the few plots that answer the question, compare them with what was expected, and refine the protocol. Use when the person has trial data and asks what it shows, wants a plot of value against time, force against distance, hysteresis or a trajectory, asks whether the result answers their question or why it looks strange, wants to change the experiment after seeing a result, or wants figures to present or publish.
---

# Analyze the result and refine

Part of the `robotics-experiment` skill set. The rule above all, the two first principles and the conversation rules are in [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md); read that page first if it has not been read in this session. If it is missing, tell the user this stage needs it and where it came from, and continue with the rules below in mind: only a script the user has reviewed touches hardware and data, and the user keeps a stop that works without the program.

**You are here when** the user has approved the raw data of at least one trial ([exp-test](../exp-test/SKILL.md)). Never analyze data nobody has looked at raw.

## Show the interesting ones

Choose the one to three plots that answer their question, usually from the familiar kinds:

- **value against time**
- **force against distance**, including the loop of loading and unloading (hysteresis)
- **trajectory**, in 2D or 3D

Draw what they expected on the same plot when possible. Say what it shows, how sure it is, and what it cannot show. One take per condition is a hint; repeat before believing it. Recompute headline numbers from the raw files. If it surprises, suspect the program first, then the setup, then the physics.

Keep raw and sanity plots plain and fast. For plots the user wants to keep, present or publish, use the sub-skill `scientific-figure-making` by Chen Liu ([credit and license](../robotics-experiment/ACKNOWLEDGEMENTS.md)). It sits beside this skill, at [../scientific-figure-making/SKILL.md](../scientific-figure-making/SKILL.md); if it is missing, tell the user where to get it and use plain plots. If the user has their own figure rules or figure skill, theirs win where they differ.

Before a result is called a result, every headline number is recomputed from the raw files by a script, and each statement is given as read, measured, told or believed: [verify.md](../robotics-experiment/references/verify.md).

## Satisfied? Refine

Ask whether this answers the request. If not, change one thing, say why, and run again while the setup is still standing. Often the first result changes the question; let it. Amend the protocol, raise its version, and write what changed and why. When it stops changing, freeze it before cycling; a protocol that changes during the campaign is one more variable. How to do this on site: [references/exp-hour.md](../robotics-experiment/references/exp-hour.md).

## Done when

Either the user says the result answers the request and the protocol is frozen with a version, or one change has been agreed and written down with its reason, and the work returns to [exp-build](../exp-build/SKILL.md) or [exp-test](../exp-test/SKILL.md).

**Next:** [exp-sweep](../exp-sweep/SKILL.md) when one trial is right and many are wanted.
