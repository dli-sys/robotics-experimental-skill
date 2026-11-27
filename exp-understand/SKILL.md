---
name: exp-understand
description: Stage 1 of a robotics or physical experiment: find out what the person wants to know, what they have and what they expect, before anything is designed. Use when someone brings a vague or new request such as "I want to test my gripper", "how do I measure this", "what experiment should I do", asks only for a script without saying what the question is, is unsure what to measure or what the field usually does, or does not know what their equipment can be triggered or automated to do.
---

# Understand the request

Part of the `robotics-experiment` skill set. The rule above all, the two first principles and the conversation rules are in [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md); read that page first if it has not been read in this session. If it is missing, tell the user this stage needs it and where it came from, and continue with the rules below in mind: only a script the user has reviewed touches hardware and data, and the user keeps a stop that works without the program.

**You are here when** the question, the equipment or the expected result is not yet written down.

## Ask the request

Start with what the person wants to find out, in their words. Ask one to three short questions at a time and skip anything they already said. A form with fifteen questions loses people.

## Understand what they really want

Restate the request as one sentence: *"You want to know whether X changes Y."* If they asked for a script, find the question behind it. Ask yourself what is controlled and what is measured, since that tells what is hard and who resets: **a motion-controlled test** (control displacement or angle, measure force or response), **a moving robot** (tracking and on-board sensors in sync), or **characterization** (give an object an input, or watch it, and record what it does). The machine is a detail: an arm, a stage, a runner and a drone follow the same three patterns ([references/kinds.md](../robotics-experiment/references/kinds.md)). These three have full templates and are not the only ones: task performance, control, perception, people, learning, endurance, field, swarms, flow, making, model checks and living things are in [references/more-kinds.md](../robotics-experiment/references/more-kinds.md), with how to define a new kind. Settle the **design** too: sweep, A against B, ablation and so on. The kinds are baselines made of shared blocks; a material under repeated load or a robot dog with an arm combines several ([references/combine.md](../robotics-experiment/references/combine.md), and [references/characterization.md](../robotics-experiment/references/characterization.md) for samples and test machines). If the request cannot be answered by the test they describe, say so kindly and offer the nearest test that can.

## Ask what they have

Devices, sensors, software, cables, computer, time. Photos and model numbers are welcome, since many people do not know the names of their own equipment. A phone camera and a ruler count.

Expect equipment nobody here has used: a humanoid, a robot dog, a drone, an instrument from another field, a robot the user built. Do not guess how it works from a similar product; look up the exact model and ask the seven questions in [unknown-devices.md](../robotics-experiment/references/unknown-devices.md).

## Ask the focus and the expected result

- What is the one thing this experiment must show?
- What do they expect to see? A sketch, a direction or "bigger than before" is enough.

Write the expectation down before running. It gives every later plot something to be compared with, and it stops everyone from deciding afterwards that the result was obvious.

Then list the variables: changed on purpose, held constant and at what value, only recorded, out of reach. Ask *"if the result came out strange, what would you blame?"* A variable discovered after the campaign means running the campaign again. Recording one that turns out not to matter costs almost nothing.

**Literature preflight.** If the person is unsure what to measure, how people usually do it or what to expect, look it up before designing: how others collected the data, the typical relationship and values, and what the field values. This is standard when they are unsure and optional otherwise. It uses the `nature-literature-pipeline` skill once, for this question ([references/literature-preflight.md](../robotics-experiment/references/literature-preflight.md)). Show one page with links and let them choose.

## Inspire

People often do by hand what their equipment could do by itself, because nobody told them. Look at what they have and point out what they may not know: the software has an API, the camera has a trigger input, the power supply listens over USB or Ethernet, the arm has a digital output that could switch the pump.

Ask how they do it today. Three patterns come up again and again: a digital device driven by hand, the serial monitor used as the data logger, and a synced setup that is still configured by hand. Each has a cheap first step: [stuck-patterns.md](../robotics-experiment/references/stuck-patterns.md).

How to make an idea land, with their own numbers, one rung at a time: [inspire.md](../robotics-experiment/references/inspire.md).

Offer one to three ideas that fit this experiment, each with what it saves and how hard it is. Check the maker's interface and manual for the exact model before promising anything, in this order: an interface that delivers the data, one that only starts and stops, a hardware trigger or serial line, and only then a manual fix ([unknown-devices.md](../robotics-experiment/references/unknown-devices.md)). Good starting points are in [references/devices.md](../robotics-experiment/references/devices.md). An idea is an offer; the easy manual way is always a valid choice.

## Done when

One sentence states the question. The expectation is written down. The variables are listed as changed, held, recorded or out of reach. The kind and the design are named. The user has said yes to all four.

**Next:** [exp-build](../exp-build/SKILL.md).
