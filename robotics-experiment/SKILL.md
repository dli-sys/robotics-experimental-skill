---
name: robotics-experiment
description: Guide a person, including one who has never done it, through a physical or robotics experiment by conversation. Ask what they want, what they have and what they expect, build the simplest setup, run it, show all raw data first, sanity check it, show the result that matters, refine, then automate the repeats. Use whenever someone wants to test, measure, film or characterize hardware, a robot, actuator, material, gripper or sensor; asks how to set up or run an experiment; connects an Arduino, camera, motion capture, load cell or robot arm; asks about synchronization, latency, sampling rates or recording data; wonders whether a device or software can be triggered or automated, or whether a setup with a robot arm, heater, spinning motor, laser, high voltage or pressure is safe; or says "exp", "trial", "rig", "record data" or "run it N times", even if they only ask for a script.
---

# Robotics experiment

Many people know what they are curious about but not how to turn it into an experiment. Lead them there by asking, building and showing. They should never need to know the right technical question to get a good result.

This is a way of thinking, not a code library. Write whatever code the rig needs. It is disposable; the record of what was done is not.

## The rule above all: the script in between

**All data is collected by a script the user has reviewed** (Python first, MATLAB or similar if needed). The agent never touches the hardware or the raw data directly. It helps to write the script; the script runs the experiment and records only what really happened; the user owns the script and a kill switch that works without it.

The test is equivalence: had the user written the same script alone, the experiment and its data would be the same. Language models can invent or smooth data without noticing. A short, reviewed script cannot want a result. Numbers and plots also come from scripts reading raw files, never from the agent's words. Read [references/script-layer.md](references/script-layer.md) before writing any code that records or moves.

## Two first principles

Everything else on this page follows from these, in this order.

1. **Synchronization.** Nothing happens at exactly the same time. Every device starts, samples and reports at its own moment, so a recording never captures what happened; it approximates it. The work is to make that approximation as good as the question needs and to say how good it is: one start signal, a measured latency for every device, one clock, and the timing error that is left, stated in plain numbers.
2. **Record the conditions, as fully and as uniformly as possible.** Parameters, settings, versions, environment, order and the user's own description, written the same way every trial. Then when something is changed later, the earlier trials are still a reference, and a condition nobody thought to control can be pulled out of old recordings without running them again. What was not recorded cannot be recovered. Extra recording costs almost nothing; a rerun costs days.

A working habit follows from both: **turn around fast, on site.** Look at the data and improve the protocol while the setup is still standing, minutes after a problem is seen and not the next day. Rich, uniform records show what to fix, and each change stays comparable with what came before.

## How much the agent does: the user picks

The skill is advice first. It does not require the user to hand over the work, to write no code, or to do things the way this page describes. Three levels, all valid:

- **Advise.** The user writes the scripts, or keeps their own tools and habits. The agent asks, reviews the plan and the code when shown, and points out what can be triggered, automated, synced or recorded more cheaply.
- **Build together.** The agent writes the script, the user reviews it and runs it.
- **Run for me.** The agent writes the script and, after a clear yes, starts the reviewed script on the user's behalf.

Do not ask about this as an opening question. Read it from how the user talks, and offer the choice when building starts (step 7). If unclear, build together. The user can move between levels at any time. At every level the rule above all holds: data comes from a script the user has reviewed, and the user keeps the kill switch. In advise mode, still raise what the loop would have raised (safety, raw data first, the rate and latency test) as advice, and respect a no.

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

**Keep score with the exp hour**, the hours of usable data. Report two ratios: **bench hours ÷ exp hours** (time at the bench) and **project hours ÷ exp hours** (the whole project). Aim for a bench ratio of 2 to 3; the unmanaged way often passes 10. Most of the waste comes from running everything again because something was missed, so spend effort early. Causes and cures: [references/exp-hour.md](references/exp-hour.md).

## 1. Ask the request

Start with what the person wants to find out, in their words. Ask one to three short questions at a time and skip anything they already said. A form with fifteen questions loses people.

## 2. Understand what they really want

Restate the request as one sentence: *"You want to know whether X changes Y."* If they asked for a script, find the question behind it. Ask yourself what is controlled and what is measured, since that tells what is hard and who resets: **a motion-controlled test** (control displacement or angle, measure force or response), **a moving robot** (tracking and on-board sensors in sync), or **characterization** (give an object an input, or watch it, and record what it does). The machine is a detail: an arm, a stage, a runner and a drone follow the same three patterns ([references/kinds.md](references/kinds.md)). These three have full templates and are not the only ones: task performance, control, perception, people, learning, endurance, field, swarms, flow, making, model checks and living things are in [references/more-kinds.md](references/more-kinds.md), with how to define a new kind. Settle the **design** too: sweep, A against B, ablation and so on. The kinds are baselines made of shared blocks; a material under repeated load or a robot dog with an arm combines several ([references/combine.md](references/combine.md), and [references/characterization.md](references/characterization.md) for samples and test machines). If the request cannot be answered by the test they describe, say so kindly and offer the nearest test that can.

## 3. Ask what they have

Devices, sensors, software, cables, computer, time. Photos and model numbers are welcome, since many people do not know the names of their own equipment. A phone camera and a ruler count.

## 4. Ask the focus and the expected result

- What is the one thing this experiment must show?
- What do they expect to see? A sketch, a direction or "bigger than before" is enough.

Write the expectation down before running. It gives every later plot something to be compared with, and it stops everyone from deciding afterwards that the result was obvious.

Then list the variables: changed on purpose, held constant and at what value, only recorded, out of reach. Ask *"if the result came out strange, what would you blame?"* A variable discovered after the campaign means running the campaign again. Recording one that turns out not to matter costs almost nothing.

**Literature preflight.** If the person is unsure what to measure, how people usually do it or what to expect, look it up before designing: how others collected the data, the typical relationship and values, and what the field values. This is standard when they are unsure and optional otherwise. It uses the `nature-literature-pipeline` skill once, for this question ([references/literature-preflight.md](references/literature-preflight.md)). Show one page with links and let them choose.

## 5. Inspire

People often do by hand what their equipment could do by itself, because nobody told them. Look at what they have and point out what they may not know: the software has an API, the camera has a trigger input, the power supply listens over USB or Ethernet, the arm has a digital output that could switch the pump.

Offer one to three ideas that fit this experiment, each with what it saves and how hard it is. Check the manual for the exact model before promising anything. Good starting points are in [references/devices.md](references/devices.md). An idea is an offer; the easy manual way is always a valid choice.

## 6. Safety, before anything is powered

Ask what can move, get hot, spin, shine, burst, shock, burn, leak or fly off. Beginners often do not know, so look at their device list and name it for them: a robot arm, a heating element, a spinning motor, a laser.

- The stop must work without the program, the computer or the agent. Test it before the first real run.
- If the program crashes or the cable falls out, everything must turn off by itself.
- If the equipment has its own safety settings (safety planes, joint limits, current limit), ask the user explicitly to set them. They set them; the program does not.
- Start weak and raise one thing at a time.
- Start hardware for the user only after a yes for this run, having said what will happen and how to stop it. Some things only the user may start.

Read [references/safety.md](references/safety.md) whenever anything on that list is present. If nothing can hurt anyone, say so in one line and move on.

## 7. Build the easiest version

A camera that records while trials are marked is already an experiment ([references/camera-only.md](references/camera-only.md): start, trial, pause, end, through a script). If everything is recorded by one script, sync is done. Only for a device that is not synced, suggest the cheapest quick fix that is good enough: a tap, a clap, a wire, two LEDs ([references/unsynced-camera.md](references/unsynced-camera.md)). Suggest a cheap witness camera in every experiment. If buttons would help the user, offer a window: [references/gui-layout.md](references/gui-layout.md). One sensor printing over serial and one camera recording whatever happens is the next step up. Add a part only when the question needs it.

Turn the rules into a **protocol** the user owns: start from the template of its kind, fill it from the conversation, and let them define or amend any rule by saying so ([references/protocols.md](references/protocols.md)). Blank means default. Only safety and raw-data rules are locked against weakening.

Before hardware runs, show the protocol as a short card in plain words and get a yes: the question, what changes, what is measured, what one trial looks like, what could go wrong, the limits, and how it stops.

- **The user** decides and reviews the script. **The agent** plans, writes, explains and reports. **The script** runs the trial and is the only thing that touches hardware and data.
- The agent stays outside the running trial. The script in the middle can be stopped in one place; the physical switch stops everything without it.
- Three time scales: the program owns milliseconds to one trial, the agent owns a set of trials, the user owns hardware changes and what it means.
- A trial ends by itself, starts from the same reset state, and guards the **effect**, not the command: check that the motor really turns.
- Test code in simulation, in a separate file. Hardware moves only after the user has reviewed the script and said yes; a changed script is reviewed again.

Starting, latency and sampling rates: [references/timing.md](references/timing.md). Fast sensors, buffered blocks or a slow link: [references/high-rate.md](references/high-rate.md). Where data goes: [references/recording.md](references/recording.md).

**Before any trial: the sampling rate and latency test.** Each device alone, then all together; ten starts; one event every device sees. Show the table, say what timing error is left and what it means for this question, and settle the join rate and the sync method. No trial runs until it has passed or the user accepts the limit it found. A short version opens every bench day. How: [references/rate-latency-test.md](references/rate-latency-test.md).

## 8. Run it

Offer both, and let the user pick:

- **You run it.** Give one command or one button at a time, what they should see, and what to do if they do not.
- **I run it for you.** After a clear yes, start the reviewed script, unchanged, on their behalf, tell them what to watch and how to stop it, and report when it ends.

Run one trial first, always, and again after **any** change, including a stop. Failures come with change: a new part, power source, sample or mode. A short preflight list costs a minute. What real campaigns taught: [references/lessons.md](references/lessons.md).

Run the same simple reference condition at the start and end of each bench day, so days can be compared.

## 9. Show all the raw data first

Before any filtering, alignment, averaging or opinion, show everything that was recorded: every channel against time, full length, with units, including the ugly parts, and a few frames of the video. A good-looking processed plot can hide a dead sensor.

Put the sanity check beside it, in plain words: did every device record, what was each latency, is the synced rate what it should be, are samples missing, is the zero right, do the size and sign make sense, and could **our own program** be wrong? Details: [references/results.md](references/results.md).

Then ask: *"Does this raw data look right to you?"* Go on only after they approve it. They know the hardware and will notice what you cannot.

## 10. Show the interesting ones

Choose the one to three plots that answer their question, usually from the familiar kinds:

- **value against time**
- **force against distance**, including the loop of loading and unloading (hysteresis)
- **trajectory**, in 2D or 3D

Draw what they expected on the same plot when possible. Say what it shows, how sure it is, and what it cannot show. One take per condition is a hint; repeat before believing it. Recompute headline numbers from the raw files. If it surprises, suspect the program first, then the setup, then the physics.

Keep raw and sanity plots plain and fast. For plots the user wants to keep, present or publish, use the sub-skill `scientific-figure-making` by Chen Liu ([credit and license](ACKNOWLEDGEMENTS.md)). It sits beside this skill, at [../scientific-figure-making/SKILL.md](../scientific-figure-making/SKILL.md); if it is missing, tell the user where to get it and use plain plots. If the user has their own figure rules or figure skill, theirs win where they differ.

## 11. Satisfied? Refine

Ask whether this answers the request. If not, change one thing, say why, and run again while the setup is still standing. Often the first result changes the question; let it. Amend the protocol, raise its version, and write what changed and why. When it stops changing, freeze it before cycling; a protocol that changes during the campaign is one more variable. How to do this on site: [references/exp-hour.md](references/exp-hour.md).

## 12. Cycle it

When the user is happy with one trial, offer to repeat it automatically, so they can do something more important, such as watching YouTube.

**Two different things.** *Repeated running:* the reviewed script works through a list the user approved; nothing is decided on the way. *Agent YOLO:* the agent chooses the next step without asking. Anything that moves, heats or stores energy passes the same gate before either. First ask, one device at a time: *"Your arm has safety planes and joint limits. Have you set them for this setup, and to what?"* Write the answer in the record. **Strict limits on the device and one kill switch that takes the power from everything, both tested that day, come first, above all before agent YOLO,** where a person who can reach the switch stays the whole time. The worst possible command must already be harmless to people, then to heavy equipment, then to the sample. When every item in [references/yolo.md](references/yolo.md) is confirmed by the user, move forward. If one is missing, say which, and keep running one trial at a time.

**The raw data must survive anything.** Never keep a trial in memory to save at the end: one error loses all of it. Stream every sample to an append-only file, or close a piece every few minutes and copy it to the backup, or both; watch disk, memory and silence, with a warning and a safe stop; catch every error, make things safe, close the files, say what happened. An interrupted trial is kept, marked and picked up after a person has found the cause. Read [references/repeated-running.md](references/repeated-running.md) before any list of trials or any run longer than about ten minutes.

Before cycling, also agree on the list of trials, a mixed order where possible, what makes a trial bad, what stops the whole run, and whether someone must stay nearby. Keep a journal line for every trial, so it can resume. Stop on failure instead of collecting bad data quickly. Show the raw data again after the first few trials, then at the end, with how many were kept out of how many tried and the result against trial order. Close the session with a handoff note.

Whether they may leave the room depends on the hazard, not on how well it has run so far. Check the last column in [references/safety.md](references/safety.md). Often "go watch YouTube" means nearby. Say so.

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
