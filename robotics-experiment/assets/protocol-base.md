# Protocol: <experiment name>

This card records a plan. It is not a risk assessment and does not replace training, lab rules, a safety officer or the device manual.

Version: 1 · Based on: base template + <motion | robot | characterization> · Status: draft / trying / **frozen**

Fill in **Yours** only where you want something different. Blank means the default applies.

Change: **free** = just edit · **ask** = needs a reason and a yes · **locked** = may be made stricter, not weaker

## 1. Purpose

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| P1 | Question, one sentence | (required) | | ask |
| P2 | Expected result | record the prediction or mark exploratory before running | | ask |
| P3 | Changed on purpose, with levels | name them or state fixed observation | | ask |
| P4 | Held constant, with values | (required) | | ask |
| P5 | Only recorded | relevant, permitted signals that do not disturb acquisition | | free |
| P7 | Literature preflight | done when unsure: sources, typical relationship, values | | free |
| P6 | Cannot control or record | list it | | free |

## 2. Trial

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| T1 | Steps of one trial, in order | from the kind template | | ask |
| T2 | How a trial ends | by itself: cycles, distance or time, plus a time cap | | ask |
| T3 | Reset, and who does it | from the kind template | | ask |
| T4 | Start mode | from the kind template (easy or primed) | | ask |
| T5 | Timing | log start command, device sample time or counter if available, and host receipt separately. Measure relative lag with a shared event | | ask |
| T6 | Joined rate | choose for the question after timing checks. Keep originals at native rates and label interpolation | | free |
| T7 | Check before comparison | [rate and latency test](../references/rate-latency-test.md) under real load, after changes and a short daily check. A single stream needs rate and gaps. Label witness video by trial | | ask |
| T8 | Passed when | measured residual error and drift are within the stated tolerance. Otherwise narrow the question or change the setup | | ask |
| T9 | Test ID | reference the timing record when required, including the event, reference channel, correction and uncertainty | | ask |

## 3. Recording

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| R1 | Working folder | `data/<session>/` | | free |
| R2 | Untouched copy | agree a backup for long or irreplaceable runs. Verify closed pieces in `backup/data/<session>/` on a separate drive | | free |
| R3 | Trial ID and file name | session, trial, short condition key | | free |
| R4 | README per session | written by the program | | free |
| R5 | Condition key and file fingerprint | SHA-256, both | | ask |
| R6 | Visible conversation | off until you say yes, redact secrets | | ask |
| R7 | Bad trials | kept and marked | | locked |
| R8 | Raw files | never changed | | locked |
| R9 | End of session | reconcile counts, labels by rule, handoff note | | ask |
| R10 | Raw data while running | appended to a file as it arrives, never only in memory; synced every second | | locked |
| R11 | Pieces | one per trial, shorter pieces on long runs. Seal and verify copies when backup is enabled | | ask |
| R12 | Video file | short pieces, or a kind that stays readable after a crash | | ask |
| R13 | Acceptable loss on crash | agree a bound and measure recovery on a harmless stand-in | | ask |

## 4. Quality

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| Q1 | A trial is good when | intended input verified, required channels valid, gaps and timing within agreed limits. Keep zero or surprising responses | | ask |
| Q2 | Raw data shown and approved before results | always | | locked |
| Q3 | Repeats per condition | 3 independent trials as a pilot where feasible. Spread is uncertain. Plan repeats for the smallest difference that matters and justify any pooling | | ask |
| Q4 | Order | mixed | | ask |
| Q5 | Reference condition | start and end of each day at the setup | | free |
| Q6 | Plots that answer the question | after raw approval, one to three. Compare with expectation and ask whether the result answers the question | | free |

## 5. Script layer

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| L1 | Data and hardware commands go through | a script only; never the agent directly | | locked |
| L2 | Language | Python; MATLAB or similar if needed | | free |
| L3 | Reviewed by the user before it runs, and after every change | yes, with name, date and fingerprint | | locked |
| L4 | Changed since the review | the user's stored fingerprint no longer matches: not started | | locked |
| L5 | Missing or failed readings | stay missing; never filled or made up | | locked |
| L6 | Simulated data | separate file, marked in every record | | locked |
| L7 | Numbers and plots | from scripts reading the preserved source. Label any processed-only legacy input and limit claims | | locked |
| L8 | Recorded, described, suggested | kept apart in every report | | locked |
| L9 | If the user cannot read code | explained line by line and recorded as such; someone who can reads it if it can move, heat or hurt | | locked |
| L10 | Recovery after a fault | by hand, or a reviewed recovery script | | locked |

## 6. Running

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| O1 | Who starts a trial | you, or the agent on the connected computer with a reviewed script, explicit permission and all start conditions met | | ask |
| O2 | After a change or stop | [hub change table](../SKILL.md#the-whole-path-and-how-it-ends). An unplanned stop needs investigation and approval to resume | | ask |
| O3 | Freeze the protocol after | user accepts the pilot result and any range checks, before automatic repeats | | free |
| O4 | Stop the set after | 1 bad trial | | ask |
| O5 | Repeated running and agent YOLO | off until the gate in section 8 is passed | | locked |
| O6 | Target bench hours per exp hour | 2 to 3 | | free |
| O7 | Disk and memory | need worked out before; warn at twice the rest; safe stop before they run out | | ask |
| O8 | A device goes silent | safe stop; trial bad; no reconnecting inside a trial | | ask |
| O9 | Any error | safe first, then data closed, error written in full, user told; never swallowed | | locked |
| O10 | Interrupted trial | kept and marked; never continued or repaired; go on after a person found the cause | | locked |
| O11 | Motion or heat after a fault | never by itself | | locked |
| O12 | Before a run over an hour | test failures with a harmless stand-in and isolated storage, then an attended rehearsal | | ask |

## 7. Safety

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| S1 | What can move, heat, spin, shine, burst, shock, burn, leak, fly off. Filled from the device list by the agent, not from the user's say-so. Never "nothing": a motor or actuator, a heater, a battery that drives an actuator or is charged or stressed in the test, gas pressure, mains power that someone wires or switches, a laser, chemicals that give off fumes or touch skin | (required; "nothing" only with the physical reason written down) | | locked against removing an entry |
| S2 | Stop that works without the program, and when it was tested | (required if S1 is not empty) | | locked |
| S3 | What turns everything off if the program crashes | (required if S1 is not empty) | | locked |
| S4 | Limits and their values | (required if S1 is not empty) | | free to lower; raising one means the device limit is set and tested again and the next run is watched |
| S5 | Built-in safety settings: device, setting, value, set by, confirmed | you set them | | locked |
| S6 | Yes before hardware moves | every run; for cycling, the whole list | | locked |
| S7 | The agent never starts | people or animals as subjects; a person in reach; a Class 3B or 4 laser or one of unknown class; anything that flies; hazardous voltage (50 V AC or 120 V DC and above, or stricter local limits); a test meant to burst, overheat or destroy stored energy; anything whose stop was not tested today | | locked |
| S8 | Guards, interlocks, alarms | never disabled to make a trial work | | locked |
| S9 | Someone nearby | from the hazard table; never less | | locked |

## 8. Gate for repeated running and agent YOLO

For anything that moves, heats or stores energy.

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| Y1 | Worst command, worst single failure and worst sequence for each device, and who is there | written down; must be harmless | | locked |
| Y2 | Strict limits on the device itself, value, tested on | (required) | | locked |
| Y3 | Device without a limit | physical limit added, or one trial at a time | | locked |
| Y4 | One kill switch for everything with energy; place; tested today | (required) | | locked |
| Y5 | What happens at power-off and at power-on | safe; nothing restarts | | locked |
| Y6 | Person who can reach the switch: name, until when | always for levels 1 and 2 and for agent YOLO, the whole time | | locked |
| Y13 | Nobody there (level 3) | agreed by the person responsible for the room, name and date; never outside a supervised lab for heat or gas pressure. Never for hazardous voltage or battery charging; never agent YOLO | | locked |
| Y14 | Agent YOLO only: range per parameter, budget of trials or time, stop rules | (required) | | locked |
| Y7 | Nobody in reach of what moves | guard or distance | | locked |
| Y8 | Loss of control including data connection, sleep and script failure | test each by approved procedures with hazardous outputs isolated | | locked |
| Y9 | Sample limits; sacrificial sample first; irreplaceable samples | below damage; yes; one trial at a time | | locked |
| Y10 | Approved list with script version, order, resets, limits, time cap, stop rules and a raw review after three trials | (required) | | locked |
| Y11 | Level, and back to 0 after | 0 after unplanned stops, alarms, limit hits or relevant changes. For data-only failures follow O4 | | locked |
| Y12 | Valid for | this setup, this day | | locked |

## 9. My own rules

| ID | Rule | Why |
|---|---|---|
| M1 | | |

## 10. Amendments

| Version | Date | Rule | Before | After | Why | Could it change the result? | Agreed by |
|---|---|---|---|---|---|---|---|
| 1 | | | | | first version | | |
