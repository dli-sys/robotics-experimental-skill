# Protocol: <experiment name>

This card records a plan. It is not a risk assessment and does not replace training, lab rules, a safety officer or the device manual.

Version: 1 · Based on: base template + <motion | robot | characterization> · Status: draft / trying / **frozen**

Fill in **Yours** only where you want something different. Blank means the default applies.

Change: **free** = just edit · **ask** = needs a reason and a yes · **locked** = may be made stricter, not weaker

## 1. Purpose

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| P1 | Question, one sentence | (required) | | ask |
| P2 | Expected result | (required, before running) | | ask |
| P3 | Changed on purpose, with levels | (required) | | ask |
| P4 | Held constant, with values | (required) | | ask |
| P5 | Only recorded | everything cheap | | free |
| P7 | Literature preflight | done when unsure: sources, typical relationship, values | | free |
| P6 | Cannot control or record | list it | | free |

## 2. Trial

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| T1 | Steps of one trial, in order | from the kind template | | ask |
| T2 | How a trial ends | by itself: cycles, distance or time, plus a time cap | | ask |
| T3 | Reset, and who does it | from the kind template | | ask |
| T4 | Start mode | from the kind template (easy or primed) | | ask |
| T5 | Latency | first signal after start − start signal, per device | | ask |
| T6 | Output rate | highest; custom when one sensor is about 10 times faster than the rest | | free |
| T7 | Sampling rate and latency test before any trial | full once per setup and after changes; short at the start of each day at the setup | | ask |
| T8 | Passed when | as decided in rate-latency-test.md, timing error below what the question allows | | ask |
| T9 | Test ID this protocol relies on | (required before the first trial) | | ask |

## 3. Recording

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| R1 | Working folder | `data/<session>/` | | free |
| R2 | Untouched copy | `backup/data/<session>/`, written live | | free |
| R3 | Trial ID and file name | session, trial, short condition key | | free |
| R4 | README per session | written by the program | | free |
| R5 | Condition key and file fingerprint | SHA-256, both | | ask |
| R6 | Prompts and agent context | off until you say yes | | ask |
| R7 | Bad trials | kept and marked | | locked |
| R8 | Raw files | never changed | | locked |
| R9 | End of session | reconcile counts, labels by rule, handoff note | | ask |
| R10 | Raw data while running | appended to a file as it arrives, never only in memory; synced every second | | locked |
| R11 | Pieces | one per trial, and a new one every few minutes; sealed and copied to the backup at once | | ask |
| R12 | Video file | short pieces, or a kind that stays readable after a crash | | ask |
| R13 | Most data a crash may cost | 1 s of sensors, 1 piece of video; tried by killing the script | | ask |

## 4. Quality

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| Q1 | A trial is good when | all devices recorded, rate right, no gaps, effect confirmed | | ask |
| Q2 | Raw data shown and approved before results | always | | locked |
| Q3 | Repeats per condition | 3 as a pilot, spread over time. Three cannot measure spread: pool it over conditions or repeat one reference condition about ten times, then set repeats from that and the smallest difference that matters | | ask |
| Q4 | Order | mixed | | ask |
| Q5 | Reference condition | start and end of each day at the setup | | free |
| Q6 | Plots that answer the question | one to three | | free |

## 5. Script layer

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| L1 | Data and hardware commands go through | a script only; never the agent directly | | locked |
| L2 | Language | Python; MATLAB or similar if needed | | free |
| L3 | Reviewed by the user before it runs, and after every change | yes, with name, date and fingerprint | | locked |
| L4 | Changed since the review | the user's stored fingerprint no longer matches: not started | | locked |
| L5 | Missing or failed readings | stay missing; never filled or made up | | locked |
| L6 | Simulated data | separate file, marked in every record | | locked |
| L7 | Numbers and plots | from scripts reading raw files | | locked |
| L8 | Recorded, described, suggested | kept apart in every report | | locked |
| L9 | If the user cannot read code | explained line by line and recorded as such; someone who can reads it if it can move, heat or hurt | | locked |
| L10 | Recovery after a fault | by hand, or a reviewed recovery script | | locked |

## 6. Running

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| O1 | Who starts a trial | you, or the agent starting the reviewed script after a yes | | ask |
| O2 | After any change, and after any emergency or safe stop | preflight and one full trial | | ask |
| O3 | Freeze the protocol after | 3 trials without a change | | free |
| O4 | Stop the set after | 1 bad trial | | ask |
| O5 | Repeated running and agent YOLO | off until the gate in section 8 is passed | | locked |
| O6 | Target bench hours per exp hour | 2 to 3 | | free |
| O7 | Disk and memory | need worked out before; warn at twice the rest; safe stop before they run out | | ask |
| O8 | A device goes silent | safe stop; trial bad; no reconnecting inside a trial | | ask |
| O9 | Any error | safe first, then data closed, error written in full, user told; never swallowed | | locked |
| O10 | Interrupted trial | kept and marked; never continued or repaired; go on after a person found the cause | | locked |
| O11 | Motion or heat after a fault | never by itself | | locked |
| O12 | Before a run over an hour | script killed on purpose, cable out, small disk filled, a tenth of the time watched | | ask |

## 7. Safety

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| S1 | What can move, heat, spin, shine, burst, shock, burn, leak, fly off. Filled from the device list by the agent, not from the user's say-so. Never "nothing": a motor or actuator, a heater, a battery that drives an actuator or is charged or stressed in the test, gas pressure, mains power that someone wires or switches, a laser, chemicals that give off fumes or touch skin | (required; "nothing" only with the physical reason written down) | | locked against removing an entry |
| S2 | Stop that works without the program, and when it was tested | (required if S1 is not empty) | | locked |
| S3 | What turns everything off if the program crashes | (required if S1 is not empty) | | locked |
| S4 | Limits and their values | (required if S1 is not empty) | | free to lower; raising one means the device limit is set and tested again and the next run is watched |
| S5 | Built-in safety settings: device, setting, value, set by, confirmed | you set them | | locked |
| S6 | Yes before hardware moves | every run; for cycling, the whole list | | locked |
| S7 | The agent never starts | people or animals as subjects; a person in reach; a Class 3B or 4 laser or one of unknown class; anything that flies; hazardous voltage (above 50 V AC or 120 V DC); a test meant to burst, overheat or destroy stored energy; anything whose stop was not tested today | | locked |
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
| Y13 | Nobody there (level 3) | agreed by the person responsible for the room, name and date; never outside a supervised lab for heat, battery charging, gas pressure or hazardous voltage; never agent YOLO | | locked |
| Y14 | Agent YOLO only: range per parameter, budget of trials or time, stop rules | (required) | | locked |
| Y7 | Nobody in reach of what moves | guard or distance | | locked |
| Y8 | Safe alone: data cable out (never a motor or power lead), computer asleep, script dead, link lost | each tried once, in a harmless state | | locked |
| Y9 | Sample limits; sacrificial sample first; irreplaceable samples | below damage; yes; one trial at a time | | locked |
| Y10 | Approved list: script version, order, limits, total time, stop rules | (required) | | locked |
| Y11 | Level, and back to 0 after | 0; any bad trial, stop, alarm, limit or change | | locked |
| Y12 | Valid for | this setup, this day | | locked |

## 9. My own rules

| ID | Rule | Why |
|---|---|---|
| M1 | | |

## 10. Amendments

| Version | Date | Rule | Before | After | Why | Could it change the result? | Agreed by |
|---|---|---|---|---|---|---|---|
| 1 | | | | | first version | | |
