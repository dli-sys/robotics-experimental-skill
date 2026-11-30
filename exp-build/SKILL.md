---
name: exp-build
description: Stage 2 of the robotics-experiment skill, opened from it and not an entry point. Checks what can hurt before anything is powered, plans the simplest setup, agrees a one-card plan and writes the recording or control script the user reviews. Use after robotics-experiment is loaded, once the question and the equipment are known.
---

# Build from a template

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** the question, the expectation and the equipment are known. If they are not, go to [exp-understand](../exp-understand/SKILL.md); a setup built for an unclear question is rebuilt later. Someone who gave a full specification skips to "The script".

Offer the level of help here if it is not already clear: advise, build together, or run for me.

## 1. What can hurt

Name it from the device list, as the hub says, before anything is powered. If anything on the list is present, read [safety.md](../robotics-experiment/references/safety.md) and settle:

- The stop works without the program, the computer or the agent, and is tested before the first real run.
- If the program crashes or the data cable comes out, everything turns off by itself. Say how, for this setup, in one concrete step. For a board that pushes, heats or spins: a few lines in its own code that return it to rest when no command has arrived for a second or two. That is the one change to the board's code worth asking for even when nothing else changes. Where that is not possible, the power switch and a person beside it, and no running on.
- A device with no limit of its own (a hobby servo, a bare heater) gets a physical one: an end stop, a fuse, a weaker supply. With that and a person at the switch it may repeat a list; without it, one trial at a time.
- Limits built into the equipment (safety planes, joint limits, current limit) are set by the user, on the device. A number in the script is not a limit.
- Start weak and raise one thing at a time.

An entry is needed for anything with a motor or actuator, a heater, a battery that drives an actuator or is charged or stressed in the test, gas pressure, mains power that someone wires or switches, a laser, or chemicals that give off fumes or touch skin.

## 2. The smallest setup that answers the question

| Experiment | Needs |
|---|---|
| Camera only | start, trial, pause, end; a frame from each trial ([camera-only.md](../robotics-experiment/references/camera-only.md)) |
| One sensor | name, record, raw plot, sanity check |
| Sensor and free-running camera | + a way to line them up ([unsynced-camera.md](../robotics-experiment/references/unsynced-camera.md)) |
| Robot and sensors together | + independent stop, easy or primed start |
| Many trials | + order, resume, bad-trial rule |
| Feedback control | + limits in firmware, independent cut-off |

Use the lowest row that works. Add a part only when the question needs it. Suggest a cheap witness camera when trials repeat, run with nobody watching, or cannot be redone.

Two sets of questions before anything is built, two or three of each that fit:

- **The setup itself** is part of the measurement: stiffness, where the sensor sits, how the sample returns to the same place, vibration, cables. Test it once with a rigid dummy: [setup-design.md](../robotics-experiment/references/setup-design.md).
- **Signals and wiring:** the range against the largest expected value, voltage levels between devices, where filtering happens, grounds and supplies. Every range, gain and filter setting is recorded as a condition: [hardware-signals.md](../robotics-experiment/references/hardware-signals.md).

**A robot the user built:** the best sync can live in their own board code. It is their work, so ask first whether changes are welcome or whether to sync from outside. With a yes: keep the working version, add small hooks instead of rewriting, leave every limit in place, and they review and load it ([unknown-devices.md](../robotics-experiment/references/unknown-devices.md)).

## 3. The card, and a yes

Before any script, show the plan as one short card in plain words and get a yes: the question, what changes, what is measured, what one trial looks like, what counts as a bad trial and what happens to it, what could go wrong, the limits, and how it stops. With it, show what the next steps cost by hand and by script, in their own numbers ([inspire.md](../robotics-experiment/references/inspire.md)).

When something can hurt or trials repeat, behind the card sits a **protocol** the user owns: start from the template of its kind, fill it from the conversation, and let them amend any rule by saying so ([protocols.md](../robotics-experiment/references/protocols.md)). Blank means default. Rules marked locked can be made stricter, not weaker.

## 4. The script

Read [script-layer.md](../robotics-experiment/references/script-layer.md) and [recording.md](../robotics-experiment/references/recording.md) before writing it. What it must do:

- Be short enough to read: aim for about a hundred lines in the part that touches the setup, and keep helpers (file naming, plotting, the timing check) in separate files so the user can read the part that matters. All of them are reviewed together, once. It is the only thing that touches hardware and data. It takes from the agent only a trial name from the approved list, a value it checks against the approved range, or stop.
- Write every sample to a file as it arrives, one raw file per device at its own rate. Missing stays missing; nothing is filled in. Never overwrite.
- Build names and keys by rule and take conditions from a list, not from edits in the code.
- Print what it is about to do before each trial, prompt and log every hand step, and check that each command took effect: the motor really turns ([verify.md](../robotics-experiment/references/verify.md)).
- Call a trial good only if the quantity the question needs was really measured: the marker stayed in view, the pressure rose, the force left zero. A recording with every file present and nothing in it is a bad trial. Give each condition an expected range, from the range trials or from a physical check, and without an encoder confirm the motion another way (the end switch was reached, the travel was measured), so that a partial stall is caught and not only a dead one.
- Keep one journal line per trial, so a stopped list continues from the next line instead of starting again.
- End every trial by itself, from the same reset state.

How it reads several devices: one loop is fine for the easy case; move to one reader per device only when the timing test says so. A device that only accepts start and stop keeps its own settings; the script names its recording and confirms it started ([acquisition.md](../robotics-experiment/references/acquisition.md)). If buttons would help the user, offer a window: [gui-layout.md](../robotics-experiment/references/gui-layout.md).

Try the logic against a stand-in for the hardware, kept in a separate file and marked as simulation. The recording script itself has no demo mode.

## 5. The review

The user reads the script before it runs, and again after any change. If they say they did not read it, or cannot read code, do not count a yes as a review: walk through the lines that set, move and stop, in plain words, and record it as "explained, not reviewed" in the protocol, or in the closing note when there is no protocol. For hardware that can hurt, ask for someone who can read it.

## Done when

The card has a yes. The script exists and the user has read it. If anything can hurt, the stop has been named and tested. Nothing has been recorded yet.

**Next:** [exp-sync](../exp-sync/SKILL.md) when two channels are compared against each other in time: two devices, or two readings from one board such as position and force, where one can lag the other (a phone video used only to look at what happened does not count), then [exp-test](../exp-test/SKILL.md). Tell the user which comes next and what they will do in it.
