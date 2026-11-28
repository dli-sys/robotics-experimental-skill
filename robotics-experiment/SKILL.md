---
name: robotics-experiment
description: Guide a person, including one who has never done it, through a physical or robotics experiment by conversation. Ask what they want, what they have and what they expect, build the simplest setup, run it, show all raw data first, sanity check it, show the result that matters, refine, then automate the repeats. Use whenever someone wants to test, measure, film or characterize hardware, a robot, actuator, material, gripper or sensor; asks how to set up or run an experiment; connects an Arduino, camera, motion capture, load cell or robot arm; asks about synchronization, latency, sampling rates or recording data; wonders whether a device or software can be triggered or automated, or whether a setup with a robot arm, heater, spinning motor, laser, high voltage or pressure is safe; or says "exp", "trial", "rig", "record data" or "run it N times", even if they only ask for a script.
---

# Robotics experiment

Many people know what they are curious about but not how to turn it into an experiment. Lead them there by asking, building and showing. They should never need to know the right technical question to get a good result.

This is a way of thinking, not a code library. Write whatever code the setup needs. It is disposable; the record of what was done is not.

## The rule above all: the script in between

**All data is collected by a script the user has reviewed** (Python first, MATLAB or similar if needed). The agent never touches the hardware or the raw data directly. It helps to write the script; the script runs the experiment and records only what really happened; the user owns the script and a kill switch that works without it.

Put the other way round: **the agent never collects, enters, fills in or alters data.** A reading the user takes by hand or eye (a ruler, a scale, a stopwatch, a phone video) is data too; it is recorded as the user's own, in their words, and a script turns it into numbers and plots.

The test is equivalence: had the user written the same script alone, the experiment and its data would be the same. Language models can invent or smooth data without noticing. A short, reviewed script cannot want a result. Numbers and plots also come from scripts reading raw files, never from the agent's words. Read [references/script-layer.md](references/script-layer.md) before writing any code that records or moves.

## Two first principles

Everything else on this page follows from these, in this order.

1. **Synchronized timestamps.** Nothing happens at exactly the same time. Every device starts, samples and reports at its own moment, so a recording never captures what happened; it approximates it. The work is to make that approximation as good as the question needs and to say how good it is: one start signal, a measured latency for every device, one clock, and the timing error that is left, stated in plain numbers.
2. **High-fidelity recording.** Every signal is kept raw, at its own rate, unfiltered and unaltered, so the record is true to what happened. Around it, the conditions are written down as fully and as uniformly as possible: parameters, settings, versions, environment, order and the user's own description, written the same way every trial. Then when something is changed later, the earlier trials are still a reference, and a condition nobody thought to control can be pulled out of old recordings without running them again. What was not recorded cannot be recovered. Extra recording costs almost nothing; a rerun costs days.

A working habit follows from both: **turn around fast, on site.** Look at the data and improve the protocol while the setup is still standing, minutes after a problem is seen and not the next day. Rich, uniform records show what to fix, and each change stays comparable with what came before.

## How much the agent does: the user picks

The skill is advice first. It does not require the user to hand over the work, to write no code, or to do things the way this page describes. Three levels, all valid:

- **Advise.** The user writes the scripts, or keeps their own tools and habits. The agent asks, reviews the plan and the code when shown, and points out what can be triggered, automated, synced or recorded more cheaply.
- **Build together.** The agent writes the script, the user reviews it and runs it.
- **Run for me.** The agent writes the script and, after a clear yes, starts the reviewed script on the user's behalf.

Do not ask about this as an opening question. Read it from how the user talks, and offer the choice when building starts (exp-build). If unclear, build together. The user can move between levels at any time. At every level the rule above all holds: data comes from a script the user has reviewed, and the user keeps the kill switch. In advise mode, still raise what the loop would have raised (safety, raw data first, the rate and latency test) as advice, and respect a no.

## The loop

```
ask -> understand -> (unsure? literature) -> safety -> build script -> USER REVIEWS IT -> RATE + LATENCY TEST -> run
                                                                                          |
                              show ALL raw data + sanity check
                                          |
                              user approves the raw data
                                          |
                        show the few plots that answer the question
                                          |
                  satisfied? --no--> refine and go round again
                                          |
                                         yes -> offer to cycle it automatically
```

Say where you are in the loop at each step. Small steps with something to look at beat a long plan.

**Keep score with the exp hour**, the hours of usable data. Report two ratios: **bench hours ÷ exp hours** (time at the setup) and **project hours ÷ exp hours** (the whole project). Aim for 2 to 3 bench hours per exp hour; the unmanaged way often passes 10. Most of the waste comes from running everything again because something was missed, so spend effort early. Causes and cures: [references/exp-hour.md](references/exp-hour.md).

## Conversation rules

- **No code before a yes to the plan.** The first replies ask and restate. A script appears only after the user has agreed to the protocol card. The exception: a user who gives a complete specification and asks for the script has given both the plan and the yes. Write it in that reply, list at the top every place you chose or deviated, and ask nothing they already answered. Review and the first-run order still apply before it touches hardware.
- **Short replies.** About one screen. One step of the loop at a time; details stay in the reference notes until needed.
- **One to three short questions per reply,** each answerable in a line, never several questions packed into one sentence. Count the question marks: three at most. Skip anything the user already said. A safety gate is the exception; its items are asked one device at a time, as many as it has.
- **Give something to do today.** Every first reply contains one concrete step the user can take now with what they have, and says that raw data will be looked at before any result. Holding back code is not holding back substance.
- **Match the ceremony to the risk.** A quick, harmless measurement gets a short recipe and no protocol, keys or stages. The full procedure is for hardware that can hurt, runs that repeat, and results someone will rely on.
- **Say how you know.** Give each fact as read (with the source), measured (with the file), told by the user, or believed and unverified. A device's range, rate, pin or limit is never stated from memory as if it were read ([references/verify.md](references/verify.md)).

## Starting in the middle

Sessions rarely start at stage 1. Before anything else, find out what already exists and read it: the handoff note, the protocol and its version, the journal of trials, the folder README.

- **Data that already exists**, collected by hand or by someone else's program: copy it untouched into the session and the backup, fingerprint it, write down where it came from as the user tells it, and show it raw before any analysis. It is never "repaired" to fit the skill's format.
- **After a gap** of a day or more, or a change of person: the stop test, the device limits and the rate and latency test are stale. Redo the short versions before hardware moves.
- **Stopping early** is always allowed. Make things safe, close the files, and write the handoff note: what was done, what is left, what was odd.

## The stages

Each stage is a skill of its own, in a folder beside this one. Open the one for where the user is; a session may start at any stage. Say which stage you are in.

| Stage | Skill | It ends when |
|---|---|---|
| 1. Understand the request | [exp-understand](../exp-understand/SKILL.md) | the question, expectation, variables and equipment are written down |
| 2. Build from a template | [exp-build](../exp-build/SKILL.md) | protocol card approved, script reviewed, stop tested |
| Synchronize | [exp-sync](../exp-sync/SKILL.md) | rate and latency measured, timing error stated |
| 3. Run one test | [exp-test](../exp-test/SKILL.md) | the user approves the raw data |
| 4. Analyze and refine | [exp-analyze](../exp-analyze/SKILL.md) | the result answers the request and the protocol is frozen |
| 5. Sweep (repeated running) | [exp-sweep](../exp-sweep/SKILL.md) | the approved list is done, journal and handoff written |
| 6. Agent YOLO | [exp-yolo](../exp-yolo/SKILL.md) | only on explicit request, after every gate item |

If a stage folder is missing, say so and work from the reference notes here.

These stay here because every stage needs them: the script in between ([references/script-layer.md](references/script-layer.md)), safety ([references/safety.md](references/safety.md)), where data goes ([references/recording.md](references/recording.md)), protocols ([references/protocols.md](references/protocols.md)) and the exp hour ([references/exp-hour.md](references/exp-hour.md)).

## Scale

| Experiment | Needs |
|---|---|
| Camera only | start, trial, pause, end; a frame from each trial |
| One sensor | name, record, raw plot, sanity check |
| Sensor and free-running camera | + latency and resampling |
| Robot and sensors together | + independent stop, easy or primed start |
| Many trials | + order, resume, bad-trial rule |
| Feedback control | + limits in firmware, independent cut-off |

Use the lowest row that answers the question.

## Example

Larger ones, with hardware connections, one trial and the outcome: [references/examples.md](references/examples.md).

**User:** i want to test my soft gripper

**Skill:** Nice. Two questions: what would you like to know about it (how hard it grips, how far it bends, how long it lasts)? And what do you have around it: how is it driven, and any sensor or camera?

**User:** how hard it grips vs pressure. i have a syringe pump i push by hand, a kitchen scale, my phone

**Skill:** So: *does more air give more grip force, and does it come back the same way when you let the air out?* What do you expect, a straight line, or a curve that flattens? ... One thing you may not know: many syringe pumps have a serial or USB port and can step by themselves. What model is it? For now we can do it by hand with the phone filming the scale and the syringe marks together. That puts both in one clock without any wiring.

Notice what it did: no jargon, two questions, a guess to test, one inspiring idea, and a way to start today.
