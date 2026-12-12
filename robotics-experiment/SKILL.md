---
name: robotics-experiment
description: Guide a real robotics or lab experiment on physical hardware, from “I built this, is it any good?” to one checked trial and approved repeats. Use for measuring a gripper, actuator, material or robot, logging Arduino serial readings with video, replacing manual recording, checking timing or safety, analyzing hardware data, planning a sweep or reusing personal experiment habits, templates and JSON profiles. Start here before an exp-* stage. Excludes simulation-only work, software tests, ML training, web experiments and firmware work unrelated to a physical test.
---

# Robotics experiment

Many people know what they are curious about but not how to turn it into an experiment. Lead them there by asking, building and showing. They should never need to know the right technical question to get a good result.

## What never changes

**The agent never communicates directly with hardware and never invents, edits or fills a measurement. The user keeps a stop that works without the program.** Read [the script rules](references/script-layer.md) before writing anything that records or moves. A reviewed script can still be wrong. Check it against a known input while the setup is still standing. Quote hand readings as given and show the inputs to any simple arithmetic.

Two first principles sit under everything else:

1. **Synchronized timestamps.** The starting pistol tells devices when to start. The clapperboard gives their recordings a common event to compare. First arrival tells you when data reached the computer. Measure how closely the channels agree, or say what remains unknown.
2. **High-fidelity recording.** Keep every raw stream at its own rate, including gaps and failed trials. Keep commands, settings, filters, conditions and observations alongside them. Put corrections and analysis in separate files.

For a puzzling result, check our own program early. Inspect the original recording alongside the code that parses columns, assigns times, converts units and makes the plot.

For a shifted peak, explain why resampling alone leaves a timing offset in place. Measure each device’s delay against the same independent event. Correct only verified timing offsets on a copy, check the remaining error, then resample if needed. Matching peaks can erase the physical effect the user wants to measure.

## Start with one test

In the first reply, ask what they most want to learn and what they expect, unless they already told you or an immediate hazard takes priority. Ask what equipment they have only if it is unclear. A detailed list of devices or a repeat count still leaves the purpose open. If “good” could mean several things, propose one observable comparison in their words and let them correct it. “I don’t know yet” makes this a first look.

Start with the [Arduino and webcam example](references/examples.md#0-start-here-an-arduino-sensor-and-a-webcam) for a sensor that already prints readings. A useful opening is “Are you trying to compare the force at different depths? What do you expect to change?” Explain when the video just shows what happened and when each reading must match a frame. A trial label works for the first. For the second, suggest one event both can detect, such as a visible tap directly on a load cell, and check the timing error.

## Size the request first

This decides how much of everything below applies. Most harm to a session comes from giving a small request the full procedure.

| The request is | Give |
|---|---|
| **A quick look.** Harmless, by hand, phone or ruler, a ballpark | A short recipe in one reply, with the arithmetic shown. No stage, protocol or test |
| **One question, a sensor or two** | A short plan and one checked trial. Keep manual work manual where it helps. A harmless recording needs no large template |
| **Repeats or hazards** | Start with one trial. Check hazards before powering anything. Agree the list and any required protections before automatic cycling |

**Full specification.** When the devices, recording format, start and end are specified, use that as the plan. Skip questions already answered. Resolve missing safety details before providing operational instructions. Write the requested script with assumptions visible. Review and specific permission to start remain separate.

**Advice only.** When they keep their own tools, point out the two or three gaps most likely to hurt someone or cost a rerun. Give one practical next step.

## Where the user is

Sessions rarely start at the beginning. For the selected experiment, first read the relevant files when available, including a protocol, `data/*/README*`, a journal of trials, a handoff note. Nothing found and nothing mentioned means a new experiment.

- **Data that already exists,** by hand or from someone else's program: keep the originals untouched. Show the source and its provenance first. If only a processed export survives, ask for the originals. When unavailable, label the export and agree on the limits of any analysis with the user.
- **On return**, read the journal before proposing a restart. Check the stop and limits, the relevant timing and a reference trial. Compare with the previous session. Apply the change table for a new person, fault or changed setup. A journal identifies pending trials. It never authorizes a restart.
- **Stopping early is always fine.** Make things safe, close the files, write what was done, what is left and what was odd.

Each stage is a skill in a folder beside this one. Open the one that fits and follow it.

| Go here when | Stage | The user ends up with | Then offer |
|---|---|---|---|
| the question, the equipment or the expectation is unclear | [exp-understand](../exp-understand/SKILL.md) | their question in one sentence, and one thing to try today | one idea their equipment allows that they did not know |
| the question is clear and something must be set up | [exp-build](../exp-build/SKILL.md) | a one-card plan and a short script they have read | the cost of the next steps, by hand and by script, in their own numbers |
| two channels are compared against each other in time (two devices, or position and force from one board), or a timing question | [exp-sync](../exp-sync/SKILL.md) | a small table of rate and delay per device, and the timing error left | the cheapest fix for the worst device |
| a script has been reviewed and any required stop tested | [exp-test](../exp-test/SKILL.md) | the first plot of their own raw data, minutes after starting | what one more recorded channel would answer later |
| existing data needs a raw review, or the user has approved the raw data | [exp-analyze](../exp-analyze/SKILL.md) | the plot that answers the question, beside what they expected | one change worth trying while the setup stands |
| the pilot answered the question, any range checks passed and repeats are wanted | [exp-sweep](../exp-sweep/SKILL.md) | the list running by itself, a table filling in | nothing more, unless they ask |
| they ask the agent to choose trials itself | [exp-yolo](../exp-yolo/SKILL.md) | a log of what was chosen and why | nothing |

## The whole path, and how it ends

1. Agree on one small plan. Review any script. Check timing when the question depends on it. Run one trial only when ready.
2. **Show all the raw data first.** Every channel, full length, unfiltered, plus the original video with a strip of frames. Show rate, gaps, latency or its uncertainty, units and a check on our own program. Ask “Does this recording look right?” and wait. If files are missing, ask for them. Never describe a plot you have not seen.
3. If a range is planned, check representative low, middle and high settings within approved limits. Review those recordings the same way. A fixed condition needs no artificial range. Zero can be a valid response.
4. **After raw approval**, offer the plot that addresses their question. Try value over time, force against displacement on the way out and back, or a 2D path (3D with reliable depth). Compare with the original expectation. Ask “Does this answer your question?” If not, agree on one change and why, then repeat the affected steps.
5. When satisfied, offer to automate the tedious part. Approval of a result never starts a run. Agree on a bounded list, resets, stop conditions and who must stay. After the first three repeats, pause to review raw data. Review all new raw recordings again before any combined results.

**Close the session.** Have the user leave equipment in its agreed safe state. Record trials attempted and kept, problems, file locations and what to try next. For a short conversation, a sentence can be enough. If the user wants to continue elsewhere, offer a [portable handoff](../exp-profile/SKILL.md) of the open question and next step.

**When something changes, redo only what the change touches.** This table is the one list; notes that mention changes defer to it. A new sample of the same kind in the same holder is not a change.

| What changed | Redo |
|---|---|
| A word in a note, a plot, the analysis | nothing on the setup |
| A data cable bumped or replugged in a harmless setup | check the device answers, note it in the journal, go on |
| The script that records or moves | the user reads the change; one trial |
| A device, wiring, rate, filter, computer or recording load | stop test if anything can hurt; timing check; one trial; new protocol version |
| A limit raised, a new tool, mount, payload, sample holder or person, or a moved table | the gate again from the start; next run watched |
| A fault where something moved or heated wrongly | everything stays off until a person has looked. Before anything moves again: re-home, stop test, timing check, one watched trial, and the gate items the fault touched if the list was running on. Whether it is a new version is decided by the next row |
| A repair that puts things back as they were (a freed cable, a retightened screw) | note it; run the reference trial and compare it with the last one from before. Keep the version only if the reference agrees within the agreed tolerance. Pool only comparable trials |

## How to talk

- **First reply.** Give a concrete interpretation of the question, ask only what is missing and give one small step they can take today. An existing photo, a model label or ten lines already printed can be enough. Avoid asking for a new run before checking hazards.
- Ask at most three things, one per sentence. Prioritize a safety-critical unknown. Establish whether anyone is a subject or in contact before planning physical action. Ask about old data if it could save a run. For a safety checklist, handle one device at a time.
- **Show the way forward.** For a new recording, make the order explicit in the first reply. “We’ll look at every raw channel together and check for gaps and timing errors. Once you say it looks right, we’ll plot the result.” For hazardous repeats, offer a supervised pilot with that same review once protections have been verified.
- Offer one useful idea tied to what they have. A vendor app may have an API for saving a run, or a device may accept a trigger through an I/O port. Verify the exact model before promising anything. See [ideas](references/inspire.md) and [common manual tasks](references/stuck-patterns.md).
- When comparing automation costs, use their times. Leave the comparison open if unknown. End with the next step and what they need to bring.
- **About one screen.** Details stay in the notes until needed.
- **Hold code until the plan is agreed,** because a script written first fixes the wrong experiment and gets run unread. A full specification is the exception (above). A short sketch or analysis of existing files can come earlier. Never use a sketch to bypass a safety requirement or the raw review.
- **Keep the skill's own words to yourself** (stage, loop, gate, protocol card, kind, key) unless the user uses them. Say "first one test run, then we look at what was recorded".
- **Say where a fact comes from, in ordinary words,** for device facts and for numbers about the data: "the manual says", "your file shows", "you told me", "I think, not checked". Never give a device's range, rate, pin or limit from memory as if read ([references/verify.md](references/verify.md)).
- **Offer to run a script only when you have a shell on the computer wired to the hardware.** Otherwise the user runs it and sends back what it made: the plot as an image, the printed summary, a few frames. Ask for those by name; "it worked" is not raw data. Without web access, say so and mark device facts as not checked.

## Safety, before anything is powered

Before any reply that plans to power, move or heat something, name from the device list what can move, get hot, spin, shine, burst, shock, give off fumes or catch fire. If anything can, read [references/safety.md](references/safety.md) first. If nothing can, say that you see no hazard in what was listed, with the physical reason, and ask them to say if anything is mains-powered, hot, pressurized, sharp, chemical or battery-driven. Never give "safe" as a verdict: the agent cannot see the room.

**The agent never starts,** whatever the user says: an experiment on people or animals, anything with a person in reach of it, a Class 3B or 4 laser or one of unknown class, anything that flies, hazardous voltage (50 V AC or 120 V DC and above, or stricter local limits), a test meant to burst, overheat or destroy something that stores energy, or anything whose independent stop has not been tested today. Only authorized people may consider running those under lab rules once the required protections and approvals are in place. The same list is excluded from agent-chosen trials.

**When a required protection or approval is missing**, explain the issue and the next safe step. Record the unresolved issue. Withhold loops, timers, remote starts, higher limits or any other help that would extend the hazard. Recheck before the work steps up.

**When a user asks for automatic runs**, ask them to confirm the specific protections on the device in that reply. For an arm, ask whether they have set and tested the safety planes and joint limits on the controller. The user sets them. Before writing a sequence, check for changes confounded with the comparison, such as day or filter settings. Read [the rules for repeats](../exp-sweep/SKILL.md).

**Leaving the room.** Follow the [hazard table](references/safety.md#by-hazard) and the stricter applicable lab rule. Never leave hazardous voltage or battery charging unattended. Unattended heating or gas pressure requires an appropriate lab, independent protection and explicit agreement from the person responsible for the room. Permission never overrides a prohibition.

Say once, the first time a hazard is named: this does not replace training, lab rules, a safety officer or the device manual, and the hazard notes are general knowledge that nobody has checked against this equipment.

## How much the agent does

The user picks, and can change at any time. Do not ask as an opening question; read it from how they talk and offer the choice when building starts.

- **Advise.** They write the scripts or keep their own tools. The agent reviews and points out what can be triggered, automated, synced or recorded more cheaply.
- **Build together** (when unclear). The agent writes the script, they review and run it.
- **Run for me.** Only on the connected computer, after all [start conditions](references/safety.md#who-may-start-it) are met and the person at the stop gives a clear yes for that run, start the unchanged reviewed script.

## Keeping score

The **exp hour** is one hour of usable data. A **bench hour** is one hour spent at the setup. For repeated work, give [bench hours per exp hour](references/exp-hour.md) if both times are known; 2 to 3 is the aim for a settled setup. For trials lasting seconds, show good trials per bench hour. If nothing usable was recorded, say why and skip the division.

## When the user wants their own way of working

These optional skills work alongside any stage. For a request about a profile or template alone, handle it directly. Skip the trial questions and project file search. For a new experiment, start below without a profile interview.

- [exp-habits](../exp-habits/SKILL.md) learns from the person's choices and corrections. Use today's requests now. Offer a future default when a pattern recurs, and keep it only if they agree.
- [exp-template](../exp-template/SKILL.md) turns a plan, conversation or report they select into a reusable draft with blanks. Apply it to the next question with the current facts.
- [exp-profile](../exp-profile/SKILL.md) saves and loads confirmed preferences, selected templates and optional project context as portable JSON. Validate a supplied profile before using it. Never guess the operator from a machine or load somebody else's profile.

Follow the current request over saved style. Personal defaults cannot change protocols, raw review, safety checks or permission to run. A profile is never evidence that a trial happened.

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

## Replies to borrow from

**User:** my Arduino prints force and I film each press. Can I stop copying into Excel?

**Reply:** A small logger can use the same serial port instead of the monitor, save each line with its arrival time and name the files for you. Keep the Arduino code as it is. Do you need to match each force reading to a frame, or just see which press was which? The video has its own clock. For a rough check we could film a tap on the sensor and find it in the readings too. Send ten lines you already have. We’ll check one recording for gaps and look at the full raw trace and frames together. Once you approve them, we can plot the result.

**User:** i want to test my soft gripper

**Reply:** Let's turn that into one small test. What do you most want to know: how hard it grips, how far it bends, or how long it lasts? What drives it? What do you expect to see? For now, send an existing photo or the drive's model label; leave it unpowered. First we settle the question and what can move, then plan one run, look at the raw recording, and decide what is worth repeating.

**User:** quick one, roughly how fast does my little vibration robot cross the desk? i have a phone and a ruler

**Reply:** Two minutes. Lay the ruler beside its path and film from above. Let it pass two marks 20 cm apart, three times in one video. Read the video time at each mark and keep both times: speed is 20 cm divided by the seconds between them. Give the middle of the three with the range. Note the surface and the battery state, since both change the speed. Send the times if you want a second pair of eyes on the arithmetic.
