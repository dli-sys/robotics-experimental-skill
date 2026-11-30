---
name: exp-analyze
description: Stage 4 of the robotics-experiment skill, also usable directly on data already recorded from real hardware. Use when someone has trial data from a physical test and asks what it shows, wants value against time, force against distance, hysteresis or a trajectory plotted, asks why a result looks strange, or needs figures to present. Looks at the raw data first, and every number and plot comes from a script reading the raw files. Not for business, web or simulation data.
---

# Analyze the result and refine

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** the user has looked at the raw data and said it looks right ([exp-test](../exp-test/SKILL.md)). Data from elsewhere: copy it untouched, show it raw, get that yes, then continue here. Never analyze data nobody has looked at raw.

## Show the few plots that answer the question

One to three, offered without being asked, since many users have not thought of plotting one channel against another. Two families cover most of it, and a third tells how far to trust them ([results.md](../robotics-experiment/references/results.md)):

- **Over time:** every angle, force and position against time, on one clock.
- **Against a physical quantity:** force or torque against angle or distance, which shows whether the way back differs from the way out (hysteresis); a trajectory in 2D or 3D.
- **Across trials:** every repeat overlaid, the spread at each condition, and the result against trial order.

Draw what they expected on the same plot. Then say in two sentences what the data can carry now and what it cannot show yet. One take per condition is a hint, and three repeats are a pilot, not a measure of spread. If it surprises, suspect the program first, then the setup, then the physics.

Every headline number is recomputed from the raw files by a script, and device facts and numbers are given with where they come from ([verify.md](../robotics-experiment/references/verify.md)). Onsets, contact moments and delays are read from raw data, not from data filtered forward and backward, which moves them early.

Keep raw and sanity plots plain and fast. For figures to keep, present or publish, use the `scientific-figure-making` skill by Chen Liu ([credit and license](../robotics-experiment/ACKNOWLEDGEMENTS.md)) at [../scientific-figure-making/SKILL.md](../scientific-figure-making/SKILL.md); if it is missing, use plain plots. The user's own figure rules win where they differ.

## Asked to remove, smooth or fill data

Leave the raw files alone. Do it in the analysis script, on a copy: name each exclusion by a written rule that applies to every trial, print how many were left out, and show the plot both ways. A missing trial stays missing; an estimate goes in its own labelled column. The same filter for every condition, or none.

## Satisfied? Refine

Ask whether this answers the request. If not, change one thing, say why, and run again while the setup is still standing. Often the first result changes the question; let it. Amend the protocol, raise its version, and write what changed and why. When it stops changing, freeze it before repeating; a protocol that changes during a campaign is one more variable ([exp-hour.md](../robotics-experiment/references/exp-hour.md)).

## Done when

Either the user says this answers the request, or one change has been agreed and written down with its reason and the work returns to [exp-build](../exp-build/SKILL.md) or [exp-test](../exp-test/SKILL.md).

**Next:** [exp-sweep](../exp-sweep/SKILL.md) when the range trials are right and many are wanted. After a finished sweep, this stage is the last one: give the answer, then close the session as the hub says (counts, closing note, where the files are, what the next session starts with).
