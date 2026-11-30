# The script in between

**All data is collected by a script the user has reviewed.** Python first; MATLAB or similar when the hardware or the user needs it. The agent has no direct access to the hardware and no hand in the data.

```
user  <->  agent  ->  SCRIPT  ->  hardware
  |     talks, writes   ^ |
  |                     | +---->  raw data  ->  ANALYSIS SCRIPT  ->  plots, numbers
  +---- reviews, starts-+                                              |
  +---- physical kill switch  ->  hardware            agent reads, explains
```

## Why

A language model can be wrong, can be confident, and can fill a gap with something that looks right. A script cannot want a result. It records what arrived, including the ugly part, and does the same thing every time.

The test is **equivalence**: if the user had written the same script alone, the experiment and its data would be the same. Then the agent helped with writing, and nothing in the result depends on it. If that is not true for some step, the agent has crossed the line there.

## Who may do what

| | User | Agent | Script |
|---|---|---|---|
| Decide the question, limits, what it means | yes | suggests | no |
| Write the script | can | yes | |
| Review and approve it | **yes** | explains it | |
| Start it | yes | only the approved one, after a yes | |
| Talk to hardware | yes, by hand | **no** | **only here** |
| Write raw data | no | **no** | **only here** |
| Make numbers and plots | | **no** | from the raw files |
| Describe what happened | yes, in their words | records the words as said | records the events |
| Stop | physical switch | may ask the script to stop | limits |

**What a reviewed script may take from the agent.** Only three things: the name of a trial on the approved list, a value the script itself checks against the approved range, or stop. Markers that cannot move anything (pause, a note, good or bad) are also fine and are logged as the user's words. A reviewed program that passes on whatever command it is sent (move here, set this output) is a remote control, not a script in between, and does not satisfy this rule however carefully it was reviewed.

"Hardware" includes a serial port, a socket, a robot command, a camera start, a tool or connector that moves something, and a one-line command typed to fix a fault. Recovery after a fault is done by the user by hand, or by a recovery script reviewed like any other.

## A script that is loyal to the raw data

1. Store what the device sent, before converting, filtering or judging it.
2. **Missing stays missing.** No filling, no repeating the last value, no default number in place of a reading.
3. **No made-up data in the recording script.** No random numbers, no demo mode, no fallback when a device is absent. Simulation lives in its own file and marks everything it writes.
4. An error is recorded and ends the trial. It is never swallowed.
5. Append only. A raw file is never opened for writing again.
6. Nothing in the script knows the expected result.
7. Bad trials are kept. The rule for bad was written before and the script applies it.
8. It is short, plain and readable: settings at the top with units, one function per device, no cleverness. If it cannot be reviewed, it is not finished.

Analysis scripts follow the same rules: read raw files, name every exclusion and filter, print how many were left out. The same script on the same files gives the same plot.

## Review

Before the first run, and again for every change:

1. Say in plain words what the script will do, step by step, in the order it happens.
2. Point to the lines that **move** something, **stop** something, and **write** data.
3. Say what it does not do, and what was not tested.
4. Show it against a pretend device, then the sanity test with a known answer.
5. The user reads it, asks, changes, and says yes.
6. Store the script with its fingerprint in the record: *reviewed by, when, version.* The fingerprint covers every file that decides what the hardware does: the script, local modules, the condition list and settings, and the firmware source. A script that only checks itself guards nothing, so the reference is kept by the user where the agent does not write it, and the agent quotes it in every request to start. A change shows as a difference, and only the difference is reviewed.

**When the user cannot read code.** Never pretend that a yes means a review. Keep the script very short, walk through it line by line in plain words, and write in the record *explained, not independently reviewed*. If it can move, heat or hurt, ask for someone who can read it: a labmate, an advisor. Teaching them to read this one script is part of the help.

## What the agent reports

Keep three things apart, always:

- **Recorded:** numbers from files, with the file, the trial and the script that made them.
- **Described:** what the user said they saw, in their words.
- **Suggested:** what the agent thinks it may mean, marked as such.

The agent never types a measured value from memory, never completes a table, never draws a curve that is not from a file, and never smooths a story. "Not recorded" is a complete answer. If a number cannot be traced to a raw file, it does not exist.

Pictures that are schematic or made up say so on the picture.

## What this does not guarantee

A reviewed script can still have a bug, a sensor can be wrong, and a tired reviewer can miss a line. So the sanity checks, known references, declared against measured, and file fingerprints stay. The layer removes one source of error, the agent, and makes the others visible.
