# Where people are stuck

General patterns seen again and again in labs. Use this in stage 1, while listening: recognize the pattern, say it back kindly, and offer the cheapest first step. Never present it as a fault. The manual way produced data; it only costs more than it looks.

**The common thread.** The equipment can already do it. The person is standing in for a part that is missing: a cable, a clock, a notebook or a settings file. Find which part they are replacing and the fix is usually small.

## 1. Digital device, driven by hand

**Looks like.** A vendor app tracks or measures. A second device that is fully digital (a regulator, a pump, a supply) is set by hand. Record is clicked by hand, and values are written down by hand.

**The person is** the cable between two devices and the notebook.

**Costs.** Timing depends on reaction time. The log has only what someone remembered to write. Nothing can repeat unattended.

**Cheapest first step.** Check the manual of the hand-set device for serial, USB, Ethernet or an analog input. Let a short script command it and write every command with a timestamp. The vendor app can stay at first: mark its start with one event both sides see ([unsynced-camera.md](unsynced-camera.md)).

**Later.** Look for the app's own API, export or trigger ([devices.md](devices.md)), or record the camera from the script.

## 2. The serial monitor as the data logger

**Looks like.** Commands are typed into a serial monitor. A video is taken in parallel on something else. Data is selected and copied out of the monitor window by hand. Files are named by hand.

**The person is** the logger, the clock and the file system.

**Costs.** Copy and paste drops or repeats lines without anyone noticing. Data and video share no clock. Hand-made names collide or go wrong ([exp-hour.md](exp-hour.md)).

**Cheapest first step.** A script of a few lines opens the same serial port, sends the same commands, and writes every line to a file with the computer's time. The firmware does not change. Opening the port may reset the board; check its behavior and wait for the expected ready response before sending commands. Preserve any device timestamps or counters already in the lines. Close the serial monitor before opening the same port.

**Later.** A witness video can stay separate, labeled with the trial ID. If camera and force will be compared in time, offer a safe visible tap on the load cell as a shared marker. Recording the camera from the same script makes logging easier but still needs a measured timing check ([camera-only.md](camera-only.md), [timing.md](timing.md)). Names and keys come from a rule ([recording.md](recording.md)).

## 3. Synced, but configured by hand

**Looks like.** Sensors and motion are already recorded in sync. Before each object, distance or depth, parameters are edited by hand in the code or a panel. The trial is one fixed sequence, so adding a step, such as moving up or down before something else, means rewriting it. A failed trial means starting the whole thing again.

**The person is** the settings file and the sequencer.

**Costs.** Most of the time at the setup goes into editing and waiting. Each edit can introduce an error that no record shows. Changing the motion is avoided because it is painful, so the experiment stops improving.

**Cheapest first step.** Move the conditions out of the code into a list the script reads, one row per trial. The script writes the row it used into the record.

**Later.** Build the trial from named phases (approach, settle, move, retract, reset) that can be reordered, skipped or added in the list, with a check after each. Keep a journal line per trial, so that after a failure only that trial runs again ([repeated-running.md](repeated-running.md), [protocols.md](protocols.md)).

## How to use these

- Ask how they do it today before proposing anything; the pattern shows in the answer.
- Offer the first step only. It should work the same day and leave the old way available.
- If none of the three fits, ask which part the person is standing in for: cable, clock, notebook or settings file.
