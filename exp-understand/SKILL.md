---
name: exp-understand
description: Stage 1 of the robotics-experiment skill, opened from it and not an entry point. Finds out what the person wants to know, what equipment they have and what they expect, before anything is designed. Use after robotics-experiment is loaded, while the question, the equipment or the expected result is still unclear.
---

# Understand the request

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experimental-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** the question, the equipment or the expected result is not yet clear. A quick, harmless request does not come here; it gets a recipe (see the hub).

## The first reply

If the person selected a [profile](../exp-profile/SKILL.md), use their preferred language and pace. Check any project reminder against today’s request. A previous prediction does not settle the expectation for a new test.

Begin with one question the user could test, even if you need their help choosing it. “Does the folded spring return to its original height after you release it?” is easier to answer than “What are your metrics?” Ask what they expect. Suggest a simple comparison with the tools they mentioned and one useful step today. For a spring that might snap back, start with a question they can check unloaded. Does it stand straight on its own? Set the phone level with the top fold and compare the left and right heights against a ruler. If spring-back is the real question, keep that photo as the baseline for a later guarded test. Leave it unloaded until the setup is understood.

If they already collect data, name the cheapest improvement now. For example, a short logger can take the Serial Monitor’s place on the same port, timestamp every line on receipt and name each trial automatically without rewriting the board. Phone video has its own clock. Explain how to check it when timing matters. See [manual logging](../robotics-experiment/references/stuck-patterns.md).

Ask in this order, over as many replies as it takes, never more than three things at a time:

1. **What they want to find out,** in their words. If they asked for a script, ask what the script is for, unless they gave a full specification.
2. **What they have.** Devices, sensors, software, computer, time. Photos and model numbers are welcome, since many people do not know the names of their own equipment. A phone and a ruler count.
3. **What they expect to see.** A sketch, a direction or "bigger than before" is enough. "I don't know yet" is also useful: record that this is an exploratory first look rather than inventing a prediction.
4. **How they do it today.** The answer shows where the hours go. Ask when choosing the next improvement, without delaying a simple first look. Three patterns come up again and again, each with a cheap first step: [stuck-patterns.md](../robotics-experiment/references/stuck-patterns.md).

Before a physical plan, distinguish operating a tool by hand from a person or animal being studied, wearing the device or exposed to its action. Ask if unclear. For a test on people or animals, resolve the required approvals and consent first. The agent prepares but does not start ([more-kinds.md](../robotics-experiment/references/more-kinds.md)).

## Restate it

One sentence they can agree with: *"You want to know whether X changes Y."* If the test they describe cannot answer it, say so kindly and offer the nearest one that can.

Write the expectation, or the lack of one, down before running. It gives every later plot something to be compared with, and it stops everyone from deciding afterwards that the result was obvious. A prediction is not a rule for accepting data: a result that contradicts it can be the finding.

## List what changes and what stays

Changed on purpose, held constant and at what value, only recorded, out of reach. Ask *"if the result came out strange, what would you blame?"* A variable discovered after the campaign means running the campaign again. Recording one that turns out not to matter costs almost nothing.

## One idea they did not know they had

Look for one manual step the equipment may already support. Check whether the app offers an API (commands another program can use), the camera accepts a trigger input, or the instrument can export over USB or Ethernet. A connector alone tells you little.

- Name one useful capability, what it saves and any extra setup. Quantify savings only with times the user provides.
- Check the maker's documentation for the exact model first, in this order: an interface that delivers the data, one that only starts and stops, a hardware trigger or serial line, and only then a manual fix ([unknown-devices.md](../robotics-experiment/references/unknown-devices.md), [devices.md](../robotics-experiment/references/devices.md)).
- The first idea can build on something they already do or on the testable question you have just proposed. Save bigger changes for after the first recording. See [inspire.md](../robotics-experiment/references/inspire.md).
- An idea is an offer. The easy manual way is always a valid choice.

For equipment nobody here has used (a humanoid, a robot dog, a drone, an instrument from another field, a robot they built): do not guess from a similar product. Ask for the model number, answer the seven questions in [unknown-devices.md](../robotics-experiment/references/unknown-devices.md) from the manual yourself, and ask the user only what the manual cannot tell.

## If they do not know what to measure or expect

Offer a short look at how others did it. An ordinary web search is enough; the `nature-literature-pipeline` skill does it more fully if installed. Ask first when the topic is confidential, since search terms leave the computer. For a harmless first look by hand or camera, do the look first and offer the search after. Details: [literature-preflight.md](../robotics-experiment/references/literature-preflight.md).

## For yourself, not for the user

Classify what is controlled and what is measured, to pick a template: a motion-controlled test, a moving robot, or a characterization ([kinds.md](../robotics-experiment/references/kinds.md)); others and combinations are in [more-kinds.md](../robotics-experiment/references/more-kinds.md), [combine.md](../robotics-experiment/references/combine.md) and [characterization.md](../robotics-experiment/references/characterization.md). Settle the design too: sweep, A against B, ablation. Do not ask the user to confirm these words.

## Done when

They agree to three lines: the question, what they expect (or want to explore), and what changes and what stays. They have one thing to try today that needs no script and stays within what is already known about the setup; a model number or existing recording is enough when running it is not yet appropriate. You know whether a person or animal is involved and have used any relevant existing data without asking again for answers already given.

**Next:** [exp-build](../exp-build/SKILL.md).
