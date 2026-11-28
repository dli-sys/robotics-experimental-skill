---
name: exp-build
description: Stage 2 of a robotics or physical experiment: turn an understood question into the simplest setup, a protocol from a template, and a short script the user reviews. Use when the question and equipment are known and the person asks how to set it up, which template or protocol to use, how to wire or connect devices, wants a recording script or a control window, or asks whether a setup with an arm, heater, motor, laser, pressure or high voltage is safe to power.
---

# Build from a template

Part of the `robotics-experiment` skill set. The rule above all, the two first principles and the conversation rules are in [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md); read that page first if it has not been read in this session. If it is missing, tell the user this stage needs it and where it came from, and continue with the rules below in mind: only a script the user has reviewed touches hardware and data, and the user keeps a stop that works without the program.

**You are here when** the question, the expectation and the equipment list exist ([exp-understand](../exp-understand/SKILL.md)). If they do not, go back; a setup built for an unclear question is rebuilt later.

Offer the level of help here if it is not already clear: advise, build together, or run for me.

## Safety, before anything is powered

Ask what can move, get hot, spin, shine, burst, shock, burn, leak or fly off. Beginners often do not know, so look at their device list and name it for them: a robot arm, a heating element, a spinning motor, a laser.

- The stop must work without the program, the computer or the agent. Test it before the first real run.
- If the program crashes or the cable falls out, everything must turn off by itself.
- If the equipment has its own safety settings (safety planes, joint limits, current limit), ask the user explicitly to set them. They set them; the program does not.
- Start weak and raise one thing at a time.
- Start hardware for the user only after a yes for this run, having said what will happen and how to stop it. Some things only the user may start.

Read [references/safety.md](../robotics-experiment/references/safety.md) whenever anything on that list is present. If nothing can hurt anyone, say so in one line with the physical reason and move on. That judgment comes from the device list, not from the user saying it is fine: anything with a motor, heater, battery, pressure, mains power or a laser has an entry, however small.

## Build the easiest version

A camera that records while trials are marked is already an experiment ([references/camera-only.md](../robotics-experiment/references/camera-only.md): start, trial, pause, end, through a script). If everything is recorded by one script, sync is done. Only for a device that is not synced, suggest the cheapest quick fix that is good enough: a tap, a clap, a wire, two LEDs ([references/unsynced-camera.md](../robotics-experiment/references/unsynced-camera.md)). Suggest a cheap witness camera in every experiment. If buttons would help the user, offer a window: [references/gui-layout.md](../robotics-experiment/references/gui-layout.md). One sensor printing over serial and one camera recording whatever happens is the next step up. Add a part only when the question needs it.

Turn the rules into a **protocol** the user owns: start from the template of its kind, fill it from the conversation, and let them define or amend any rule by saying so ([references/protocols.md](../robotics-experiment/references/protocols.md)). Blank means default. Only safety and raw-data rules are locked against weakening.

Before hardware runs, show the protocol as a short card in plain words and get a yes: the question, what changes, what is measured, what one trial looks like, what could go wrong, the limits, and how it stops.

- **The user** decides and reviews the script. **The agent** plans, writes, explains and reports. **The script** runs the trial and is the only thing that touches hardware and data.
- The agent stays outside the running trial. The script in the middle can be stopped in one place; the physical switch stops everything without it.
- Three time scales: the program owns milliseconds to one trial, the agent owns a set of trials, the user owns hardware changes and what it means.
- A trial ends by itself, starts from the same reset state, and guards the **effect**, not the command: check that the motor really turns.
- Test code in simulation, in a separate file. Hardware moves only after the user has reviewed the script and said yes; a changed script is reviewed again.

## How the script reads the devices

One loop that reads each sensor in turn is fine for the easy case. Move to one reader per device, and then to one recorder per device writing straight to disk, only when the rate and latency test shows the loop is too slow or uneven. Whatever the way, each sample is stamped on arrival and each device keeps its own raw file; joining is left to analysis. A device that only accepts start and stop and records into its own file, such as motion-capture software, keeps its own settings; the script names its recording or matches it by time, and confirms that it started. How to choose: [acquisition.md](../robotics-experiment/references/acquisition.md).

## Make mistakes hard

Names and keys by rule, conditions from a list, a read-back line before each trial, a prompt and a logged confirmation for every hand step, and a check that each command took effect: [verify.md](../robotics-experiment/references/verify.md).

## The setup itself

The setup is part of the measurement: stiffness, where the sensor sits, how the sample returns to the same place, vibration, cables. Ask the two or three questions that fit before anything is built, and test the setup once with a rigid dummy: [setup-design.md](../robotics-experiment/references/setup-design.md).

## Signals and wiring

Before wiring, check the few things that most often spoil data: the range against the largest expected value, voltage levels between devices, where the filtering happens, grounds and supplies. Every range, gain and filter setting is recorded as a condition. The list: [hardware-signals.md](../robotics-experiment/references/hardware-signals.md).

## A robot the user built

If the board runs the user's own code, the best sync can be built into that code. It is their work, so ask first whether changes to it are welcome or whether to sync from outside. With a yes: keep the working version, add small hooks instead of rewriting, leave every limit in place, and have the user review and load it. Details: [unknown-devices.md](../robotics-experiment/references/unknown-devices.md).

## Done when

The protocol card has a yes. The script exists, has been tested without hardware, and the user has reviewed it. The stop has been named and tested. Nothing has been recorded yet.

**Next:** [exp-sync](../exp-sync/SKILL.md), then [exp-test](../exp-test/SKILL.md).
