---
name: exp-understand
description: Stage 1 of the robotics-experiment skill, opened from it and not an entry point. Finds out what the person wants to know, what equipment they have and what they expect, before anything is designed. Use after robotics-experiment is loaded, while the question, the equipment or the expected result is still unclear.
---

# Understand the request

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** the question, the equipment or the expected result is not yet clear. A quick, harmless request does not come here; it gets a recipe (see the hub).

## The first reply

Three things, then stop: restate or answer what they asked, ask what you cannot proceed without, and give one thing they can do today with what they have.

Ask in this order, over as many replies as it takes, never more than three things at a time:

1. **What they want to find out,** in their words. If they asked for a script, ask what the script is for, unless they gave a full specification.
2. **What they have.** Devices, sensors, software, computer, time. Photos and model numbers are welcome, since many people do not know the names of their own equipment. A phone and a ruler count.
3. **How they do it today.** The answer shows where the hours go. Three patterns come up again and again, each with a cheap first step: [stuck-patterns.md](../robotics-experiment/references/stuck-patterns.md).
4. **What they expect to see.** A sketch, a direction or "bigger than before" is enough.

Ask whether a person or an animal is the subject, wears the device or touches it, "including yourself". If so, approval and consent come before anything else and the agent prepares but does not start ([more-kinds.md](../robotics-experiment/references/more-kinds.md)).

## Restate it

One sentence they can agree with: *"You want to know whether X changes Y."* If the test they describe cannot answer it, say so kindly and offer the nearest one that can.

Write the expectation down before running. It gives every later plot something to be compared with, and it stops everyone from deciding afterwards that the result was obvious.

## List what changes and what stays

Changed on purpose, held constant and at what value, only recorded, out of reach. Ask *"if the result came out strange, what would you blame?"* A variable discovered after the campaign means running the campaign again. Recording one that turns out not to matter costs almost nothing.

## One idea they did not know they had

People often do by hand what their equipment could do by itself, because nobody told them: the software has an interface, the camera has a trigger input, the supply listens over USB, the arm has an output that could switch the pump.

- Offer one idea that fits, with what it saves in their own numbers and what it costs. At most three in a session of this stage.
- Check the maker's documentation for the exact model first, in this order: an interface that delivers the data, one that only starts and stops, a hardware trigger or serial line, and only then a manual fix ([unknown-devices.md](../robotics-experiment/references/unknown-devices.md), [devices.md](../robotics-experiment/references/devices.md)).
- Offer it after something has worked, not before. How to make an idea land: [inspire.md](../robotics-experiment/references/inspire.md).
- An idea is an offer. The easy manual way is always a valid choice.

For equipment nobody here has used (a humanoid, a robot dog, a drone, an instrument from another field, a robot they built): do not guess from a similar product. Ask for the model number, answer the seven questions in [unknown-devices.md](../robotics-experiment/references/unknown-devices.md) from the manual yourself, and ask the user only what the manual cannot tell.

## If they do not know what to measure or expect

Offer a short look at how others did it. An ordinary web search is enough; the `nature-literature-pipeline` skill does it more fully if installed. Ask first when the topic is confidential, since search terms leave the computer. For a harmless first look by hand or camera, do the look first and offer the search after. Details: [literature-preflight.md](../robotics-experiment/references/literature-preflight.md).

## For yourself, not for the user

Classify what is controlled and what is measured, to pick a template: a motion-controlled test, a moving robot, or a characterization ([kinds.md](../robotics-experiment/references/kinds.md)); others and combinations are in [more-kinds.md](../robotics-experiment/references/more-kinds.md), [combine.md](../robotics-experiment/references/combine.md) and [characterization.md](../robotics-experiment/references/characterization.md). Settle the design too: sweep, A against B, ablation. Do not ask the user to confirm these words.

## Done when

They agree to three lines: the question, what they expect, and what changes and what stays. They have one thing to try today that needs no script. You have asked whether a person or animal is involved and whether earlier data exists.

**Next:** [exp-build](../exp-build/SKILL.md).
