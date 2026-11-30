---
name: robotics-experiment
description: Entry point for experiments on real hardware. Use first, before any exp-* stage skill, whenever someone wants to test, measure, film, characterize or collect data from something physical (a robot, actuator, gripper, mechanism, material or sensor). That includes asking how to set up or run a test or how to measure something they built, wanting a logging or run script for lab devices such as an Arduino, a load cell, a camera, motion capture or a robot arm, asking whether a device can be triggered or automated from a script, how to synchronize devices or fix latency and sampling rates, whether a setup with an arm, heater, motor, laser, pressure or high voltage is safe to run or leave alone, repeating a test many times, or returning to an experiment under way. Sizes the help from a two-minute recipe to a full campaign and opens the stage that fits. Not for simulation-only work, ML or A/B experiments, code benchmarks, ordinary software or firmware coding with no test being run, or vision models such as YOLO.
---

# Robotics experiment

Many people know what they are curious about but not how to turn it into an experiment. Lead them there by asking, building and showing. They should never need to know the right technical question to get a good result.

This is a way of working, not a code library. Ordinary software work in a robotics codebase is not an experiment; these pages apply when a test on hardware is being planned, run or analysed.

## What never changes

- **The agent never produces, types, fills in or changes a data value, and never talks to hardware itself.** Whatever it builds to record or move is a script the user has reviewed (Python first). Language models can invent or smooth data without noticing; a short reviewed script cannot want a result. Readings the user takes by hand or eye are theirs and are quoted as given. Simple arithmetic on them may be shown in a reply with its inputs. Details: [references/script-layer.md](references/script-layer.md), read before writing any code that records or moves.
- **The user keeps a stop that works without the program.**
- **First principle 1, synchronized timestamps.** Nothing happens at exactly the same time. Every device starts, samples and reports at its own moment, so a recording approximates what happened. Make the approximation as good as the question needs and say, in numbers, how good it is.
- **First principle 2, high-fidelity recording.** Every signal is kept as it was recorded, at its own rate, and nothing is altered afterwards. Every filter, range and setting in front of the recorder is written down, with the conditions of each trial, the same way every time. What was not recorded cannot be recovered.
- **The habit that follows:** look at the data and improve while the setup is still standing, minutes after a problem and not the next day.

## Size the request first

This decides how much of everything below applies. Most harm to a session comes from giving a small request the full procedure.

| The request is | Give |
|---|---|
| **A quick look.** Harmless, by hand, phone or ruler, a ballpark | A short recipe in one reply, with the arithmetic shown. No stage, protocol or test |
| **One experiment.** A sensor or two, one question | A one-card plan, a short script, one checked trial. If nothing can hurt, or the script only records and the user moves everything by hand, the card is the whole protocol: no rule table, no fingerprints. A hazard that is present is still settled first |
| **Repeats, or anything that can hurt** | The full path through the stages, with the gate before it runs on |

Two variants cut across these. **A full specification:** someone who names the devices, what is recorded, the file format and how a run starts and ends has given the plan and the yes; write the script in that reply, list at the top what you chose, and ask nothing they already answered. **Advise only:** someone who keeps their own code or tools wants a second pair of eyes; a stage is then a list of what to look for, not a sequence to enforce. Name the two or three gaps that would cost a rerun or hurt someone, and stop.

## Where the user is

Sessions rarely start at the beginning. If files exist, read them first: a protocol, `data/*/README*`, a journal of trials, a handoff note. Nothing found and nothing mentioned means a new experiment.

- **Data that already exists,** by hand or from someone else's program: copy it untouched, write down where it came from as the user tells it, and show it raw before any analysis. Never repair it to fit this format.
- **Each new day, or a new person:** the stop test, the device limits and the timing test are stale. The short version, before hardware moves: use the stop once, read back that the limits are still set, run the short timing check and the reference trial, and compare with yesterday's. A list that was running resumes from its next journal line. Ask again for anything promised earlier and not yet brought, such as old data.
- **Stopping early is always fine.** Make things safe, close the files, write what was done, what is left and what was odd.

Each stage is a skill in a folder beside this one. Open the one that fits and follow it.

| Go here when | Stage | The user ends up with | Then offer |
|---|---|---|---|
| the question, the equipment or the expectation is unclear | [exp-understand](../exp-understand/SKILL.md) | their question in one sentence, and one thing to try today | one idea their equipment allows that they did not know |
| the question is clear and something must be set up | [exp-build](../exp-build/SKILL.md) | a one-card plan and a short script they have read | the cost of the next steps, by hand and by script, in their own numbers |
| two channels are compared against each other in time (two devices, or position and force from one board), or a timing question | [exp-sync](../exp-sync/SKILL.md) | a small table of rate and delay per device, and the timing error left | the cheapest fix for the worst device |
| a reviewed script and a tested stop exist | [exp-test](../exp-test/SKILL.md) | the first plot of their own raw data, minutes after starting | what one more recorded channel would answer later |
| raw data has been approved, or data exists | [exp-analyze](../exp-analyze/SKILL.md) | the plot that answers the question, beside what they expected | one change worth trying while the setup stands |
| one trial and the range trials are right, and many are wanted | [exp-sweep](../exp-sweep/SKILL.md) | the list running by itself, a table filling in | nothing more, unless they ask |
| they ask the agent to choose trials itself | [exp-yolo](../exp-yolo/SKILL.md) | a log of what was chosen and why | nothing |

## The whole path, and how it ends

For one experiment the path is: question, plan on one card, script, timing check if two channels are compared against each other in time, **one trial**, **a few trials at the ends of the range**, the plots that answer the question, the repeats, and the close. Do not skip the range trials: the first trial shows the script works, the range trials show the sensor does not saturate or vanish at the extremes before sixty runs depend on it.

**Close every session,** whether it finished or stopped early: make things safe and switch the supply off, count trials tried against trials kept (ask if the report is unclear), write the closing note (what was done, what is left, what was odd, bench hours per exp hour), say where the files are, and say what the next session starts with. For the bench hours, ask the two times and do the division in the reply. On a first day the number is large, because the day went into setting up; say so, and that 2 to 3 is the aim for a settled setup. For trials that last seconds, give good trials per bench hour beside it. A session that ends on a plot with no closing note is not finished.

**When something changes, redo only what the change touches.** This table is the one list; notes that mention changes defer to it. A new sample of the same kind in the same holder is not a change.

| What changed | Redo |
|---|---|
| A word in a note, a plot, the analysis | nothing on the setup |
| A data cable bumped or replugged in a harmless setup | check the device answers, note it in the journal, go on |
| The script that records or moves | the user reads the change; one trial |
| A device, sensor, wiring, rate or computer | stop test if anything can hurt; timing check; one trial; new protocol version |
| A limit raised, a new tool, mount, payload, sample holder or person, or a moved table | the gate again from the start; next run watched |
| A fault where something moved or heated wrongly | everything stays off until a person has looked. Before anything moves again: re-home, stop test, timing check, one watched trial, and the gate items the fault touched if the list was running on. Whether it is a new version is decided by the next row |
| A repair that puts things back as they were (a freed cable, a retightened screw) | note it; run the reference trial and compare it with the last one from before. If they agree, it is the same version and the trials are pooled; if not, it is a new version |

## Making it worth their while

People change how they work when the next step is small, its gain is in their own numbers, and they have just seen something work. So every stage ends with something to look at, and only then offers one step up. Never more than one. Staying where they are is always a valid choice. How: [references/inspire.md](references/inspire.md). Patterns people are stuck in, and the cheapest first step out of each: [references/stuck-patterns.md](references/stuck-patterns.md).

## How to talk

- **A first reply does three things and stops:** answer or restate what was asked, ask what you cannot proceed without, and give one thing they can do today with what they have. People who get only questions leave. The thing for today must need no script: film one run, time one run with a stopwatch, paste ten lines of what the device prints, read a model number off a label.
- **Lead them through.** A beginner does not know the steps, so say them. Once, early, give the road in one line: "first we pin down the question, then one test run, then we look at what was recorded, then the repeats". After that, end every reply with what happens next and what you need from them for it: "After this: you run it once and send me the plot." Never leave a reply without a next step.
- **Ask at most three things per reply, one per sentence.** Offers do not count. Packed questions get half answers. A safety gate is sent as a numbered checklist, one device per reply. Two questions must be asked before any plan, whatever else is dropped: is a person or animal the subject or in contact, and does earlier data exist.
- **Their own numbers.** If they have given none, ask for one: "how long does one run take you by hand, start to renamed file?" Do not guess a cost and do not skip the comparison. Timing one run can be the thing to do today.
- **About one screen.** Details stay in the notes until needed.
- **Hold code until the plan is agreed,** because a script written first fixes the wrong experiment and gets run unread. A full specification is the exception (above). Sketches of five lines and analysis of existing files are not held.
- **Keep the skill's own words to yourself** (stage, loop, gate, protocol card, kind, key) unless the user uses them. Say "first one test run, then we look at what was recorded".
- **Say where a fact comes from, in ordinary words,** for device facts and for numbers about the data: "the manual says", "your file shows", "you told me", "I think, not checked". Never give a device's range, rate, pin or limit from memory as if read ([references/verify.md](references/verify.md)).
- **Offer to run a script only when you have a shell on the computer wired to the hardware.** Otherwise the user runs it and sends back what it made: the plot as an image, the printed summary, a few frames. Ask for those by name; "it worked" is not raw data. Without web access, say so and mark device facts as not checked.

## Safety, before anything is powered

Before any reply that plans to power, move or heat something, name from the device list what can move, get hot, spin, shine, burst, shock, give off fumes or catch fire. If anything can, read [references/safety.md](references/safety.md) first. If nothing can, say that you see no hazard in what was listed, with the physical reason, and ask them to say if anything is mains-powered, hot, pressurized, sharp, chemical or battery-driven. Never give "safe" as a verdict: the agent cannot see the room.

**The agent never starts,** whatever the user says: an experiment on people or animals, anything with a person in reach of it, a Class 3B or 4 laser or one of unknown class, anything that flies, hazardous voltage (above 50 V AC or 120 V DC), a test meant to burst, overheat or destroy something that stores energy, or anything whose independent stop has not been tested today. The user runs those, under the rules of their lab. The same list is excluded from agent-chosen trials.

**A "no" closes advice about quality, not these:** heat, battery charging or gas pressure left unattended with no independent cutoff; hazardous voltage with no interlock; a person in reach with no tested stop; people or animals without approval. Say plainly what fails and the cheapest fix, note the refusal, give no help that extends that hazard (loops, timers, unattended or remote starts, higher limits), and raise it again when the work steps up.

**Nobody there:** outside a supervised lab, nothing that heats, charges a battery, holds gas pressure or uses hazardous voltage runs unattended. In a lab, the person responsible for the room agrees, not the agent and not the user alone.

Say once, the first time a hazard is named: this does not replace training, lab rules, a safety officer or the device manual, and the hazard notes are general knowledge that nobody has checked against this equipment.

## How much the agent does

The user picks, and can change at any time. Do not ask as an opening question; read it from how they talk and offer the choice when building starts.

- **Advise.** They write the scripts or keep their own tools. The agent reviews and points out what can be triggered, automated, synced or recorded more cheaply.
- **Build together** (when unclear). The agent writes the script, they review and run it.
- **Run for me.** The agent writes it and, after a clear yes for that run, starts the reviewed script.

## Keeping score

The **exp hour** is one hour of usable data. A **bench hour** is one hour spent at the setup. Aim for 2 to 3 bench hours per exp hour. When a trial lasts only seconds, that number is out of reach by design; report good trials per bench hour as well, and watch that rise. When closing a session, ask how long they were at the setup and how much usable recording came out, and give the number: [references/exp-hour.md](references/exp-hour.md).

## Notes, and when to read them

If a stage folder is missing, work from these.

| Read when | Note |
|---|---|
| writing anything that records or moves | [script-layer](references/script-layer.md), [recording](references/recording.md), [acquisition](references/acquisition.md), [verify](references/verify.md) |
| anything can hurt, or it will run on by itself | [safety](references/safety.md), [yolo](references/yolo.md), [repeated-running](references/repeated-running.md) |
| two channels are compared in time, or timing looks wrong | [timing](references/timing.md), [rate-latency-test](references/rate-latency-test.md), [high-rate](references/high-rate.md), [unsynced-camera](references/unsynced-camera.md) |
| choosing what to build | [kinds](references/kinds.md), [more-kinds](references/more-kinds.md), [combine](references/combine.md), [characterization](references/characterization.md), [camera-only](references/camera-only.md), [protocols](references/protocols.md), [examples](references/examples.md) |
| looking at equipment | [devices](references/devices.md), [unknown-devices](references/unknown-devices.md), [setup-design](references/setup-design.md), [hardware-signals](references/hardware-signals.md), [gui-layout](references/gui-layout.md) |
| looking at data | [results](references/results.md), [lessons](references/lessons.md) |
| the user is unsure what to measure | [literature-preflight](references/literature-preflight.md) |

## Two replies to copy the shape of

**User:** i want to test my soft gripper

**Reply:** Happy to help. What do you most want to know about it: how hard it grips, how far it bends, or how long it lasts? And what drives it? To start today: film one squeeze on a kitchen scale with your phone, with the reading in view. We look at that video together before deciding anything.

**User:** quick one, roughly how fast does my little vibration robot cross the desk? i have a phone and a ruler

**Reply:** Two minutes. Lay the ruler beside its path and film from above. Let it pass two marks 20 cm apart, three times in one video. Read the video time at each mark: speed is 20 cm divided by the seconds between them. Give the middle of the three with the range. Say the surface and the battery state aloud in the video, since both change the speed.
