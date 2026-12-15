---
name: exp-build
description: Stage 2 of the robotics-experiment skill, opened from it and not an entry point. Checks what can hurt before anything is powered, plans the simplest setup, agrees a one-card plan and writes the recording or control script the user reviews. Use after robotics-experiment is loaded, once the question and the equipment are known.
---

# Build from a template

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experimental-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** the question, the expectation (including an exploratory "not sure yet") and the equipment are known. If they are not, go to [exp-understand](../exp-understand/SKILL.md); a setup built for an unclear question is rebuilt later. A full specification supplies the plan: skip repeated discovery and another yes to that plan. Still check what can hurt, settle missing limits and stop behavior, and review the resulting script before a real run. A request to write code is not permission to start hardware.

Offer advice or a script they can review and run. Offer to start it for them only if the hub permits it and you have a shell on the connected computer.

## 1. What can hurt

Name it from the device list, as the hub says, before anything is powered. If anything on the list is present, read [safety.md](../robotics-experiment/references/safety.md) and settle:

- The stop works without the program, the computer or the agent, and is tested before the first real run.
- Establish what brings each device to a safe state if the program crashes or a link fails. Verify it with the user under harmless conditions. Use device limits and independent protection matched to the hazard. A firmware timeout can help, but guessing a delay or relying on someone to notice a fault is insufficient.
- If a device lacks an internal limit, require independent protection for that specific hazard. A current fuse alone may leave a heater hot enough to cause harm. Check the full [repeat requirements](../robotics-experiment/references/yolo.md) before cycling. Only propose even a single trial once its protections are in place.
- Limits built into the equipment (safety planes, joint limits, current limit) are set by the user, on the device. A number in the script is not a limit.
- Start weak and raise one thing at a time.

An entry is needed for anything with a motor or actuator, a heater, a battery that drives an actuator or is charged or stressed in the test, gas pressure, mains power that someone wires or switches, a laser, or chemicals that give off fumes or touch skin.

## 2. The smallest setup that answers the question

| Experiment | Needs |
|---|---|
| Camera only | start, trial, pause, end; a frame from each trial ([camera-only.md](../robotics-experiment/references/camera-only.md)) |
| One sensor | name, record, raw plot, sanity check |
| Sensor and free-running camera | a visible trial ID for context, or a measured timing check for comparison ([unsynced-camera.md](../robotics-experiment/references/unsynced-camera.md)) |
| Robot and sensors together | + independent stop, easy or primed start |
| Many trials | + order, resume, bad-trial rule |
| Feedback control | + limits in firmware, independent cut-off |

Use the simplest row that fits; these are choices, not steps to accumulate. Add a part only when the question needs it. For an Arduino already printing readings and a webcam, start with the [first worked example](../robotics-experiment/references/examples.md#0-start-here-an-arduino-sensor-and-a-webcam). Suggest a cheap witness camera when trials repeat, run with nobody watching, or cannot be redone.

Check only what matters to the measurement. Use what the user already told you.

- **The setup itself** is part of the measurement: stiffness, where the sensor sits, how the sample returns to the same place, vibration, cables. Test it once with a rigid dummy: [setup-design.md](../robotics-experiment/references/setup-design.md).
- **Signals and wiring:** the range against the largest expected value, voltage levels between devices, where filtering happens, grounds and supplies. Every range, gain and filter setting is recorded as a condition: [hardware-signals.md](../robotics-experiment/references/hardware-signals.md).

**A robot the user built:** the best sync can live in their own board code. It is their work, so ask first whether changes are welcome or whether to sync from outside. With a yes: keep the working version, add small hooks instead of rewriting, leave every limit in place, and they review and load it ([unknown-devices.md](../robotics-experiment/references/unknown-devices.md)).

## 3. The card, and a yes

If they selected a [personal template](../exp-template/SKILL.md), use its headings and questions to draft the card. Fill the blanks from this experiment and keep the template reusable.

Show the question and expected result, what changes and what stays fixed, what gets measured, one trial from start to finish, what would invalidate it, and any hazards, limits and stop. Get agreement unless they supplied the full plan. For repeats, compare hands-on time with setup time when known ([inspire.md](../robotics-experiment/references/inspire.md)).

For a hazardous setup or a planned series, behind the card sits a **protocol** the user owns: start from the template of its kind, fill it from the conversation, and let them amend any rule by saying so ([protocols.md](../robotics-experiment/references/protocols.md)). Blank means default. Rules marked locked can be made stricter, not weaker.

## 4. The script

Read [script-layer.md](../robotics-experiment/references/script-layer.md) and [recording.md](../robotics-experiment/references/recording.md) before writing it. What it must do:

- Be short enough to read: aim for about a hundred lines in the part that touches the setup, and keep helpers (file naming, plotting, the timing check) in separate files so the user can read the part that matters. All of them are reviewed together, once. It is the only thing that touches hardware and data. It takes from the agent only a trial name from the approved list, a value it checks against the approved range, or stop.
- Write every sample to a file as it arrives, one raw file per device at its own rate. Missing stays missing; nothing is filled in. Never overwrite.
- Build names and keys by rule and take conditions from a list, not from edits in the code.
- Print what it is about to do before each trial, prompt and log every hand step, and check that each command took effect: the motor really turns ([verify.md](../robotics-experiment/references/verify.md)).
- Call a trial usable when the intended input was delivered and the measurement passed its checks: the marker stayed in view, the sensor responded to a known input, and the files contain the required samples. Confirm motion independently where needed (an encoder, a measured travel, an end switch), so a partial stall is caught. Write these checks before running. Do not require the hypothesized effect or a nonzero response: a working sensor measuring no change can be a valid result. Keep surprising trials and investigate them; an empty or failed recording is different from a null result.
- For a series, log each start and outcome so the user can identify what remains after a stop. Resume only when the cause is understood and the user approves.
- End every trial by itself, from the same reset state.

How it reads several devices: one loop is fine for the easy case; move to one reader per device only when the timing test says so. A device that only accepts start and stop keeps its own settings; the script names its recording and confirms it started ([acquisition.md](../robotics-experiment/references/acquisition.md)). If buttons would help the user, offer a window: [gui-layout.md](../robotics-experiment/references/gui-layout.md).

Try the logic against a stand-in for the hardware, kept in a separate file and marked as simulation. The recording script itself has no demo mode.

## 5. The review

The user reads the script before it runs, and again after any change. If they say they did not read it, or cannot read code, do not count a yes as a review: walk through the lines that set, move and stop, in plain words, and record it as "explained, not reviewed" in the protocol, or in the closing note when there is no protocol. If the script can move, heat or hurt, require a competent person to complete the review before the trial. A walkthrough alone never authorizes the agent to start it.

## Done when

The plan is agreed. The script exists and the user has read it, or the plain-language walkthrough and any required second reader are recorded. If anything can hurt, the stop has been named and tested. The setup is ready for its timing check or first trial; earlier user recordings remain useful.

**Next:** [exp-sync](../exp-sync/SKILL.md) when two channels are compared against each other in time: two devices, or two readings from one board such as position and force, where one can lag the other (a phone video used only to look at what happened does not count), then [exp-test](../exp-test/SKILL.md). Tell the user which comes next and what they will do in it.
