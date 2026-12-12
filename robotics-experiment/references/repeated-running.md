# Repeated and long running

The reviewed script runs an approved list, or one very long trial. This is not YOLO: nothing is decided while it runs. Agree how much data a fault may cost. Check that closed files remain readable, preserve partial trials and record the actual loss.

## Never keep the data in memory

Everything in memory and saved at the end means one error loses everything. Tested by killing a script after 4 to 6 s at 1000 samples per second:

| How it was saved | Lost |
|---|---|
| list in memory, saved at the end | **everything** |
| ordinary text file, default buffer | up to **4455 samples**: the last 128 kB wait in memory (recent Python) |
| text file, written line by line | **0 samples** |
| binary blocks of 100 with a checksum, unbuffered | up to one block |
| whole file rewritten every second | up to a second. A kill during the rewrite can also damage the old copy (not seen in 8 tries) |

| Video, killed after 10 s | Readable |
|---|---|
| normal MP4 | **nothing**, out of 124 MB |
| MP4 cut into short pieces | all but the last piece |
| fragmented MP4, MKV, AVI with MJPG | nearly all |

These tests killed the program. A **power cut** also loses what the operating system has not written yet: ask it to (flush and sync) once a second.

## Two ways, use either or both

1. **Stream.** Open the raw file once, append every sample or small block as it arrives, flush, and sync every second from the writer and never from the loop that reads, since a sync waits for the disk and shows as a gap. The simplest and the default.
2. **Pieces.** Close the file and start a new one every few minutes or every trial. A damaged file costs one piece. Each closed piece is sealed with its fingerprint and copied to the backup on another disk at once, checked after copying.

Long video, high rate and runs over an hour: both.

- Only append. Never rewrite or convert a raw file in place. Converting is a later step, on a copy.
- Blocks carry length, sample number and checksum, so a reader can stop at the last whole block.
- Events, errors, parameters and state go to a line-by-line log of their own.
- A small status file is written to a new name and then renamed, so there is always one whole version.
- Reading the file while it is written must be possible, so plots and the agent never ask the recorder to wait.

## Separate what must not die together

| Process | Does | If another one dies |
|---|---|---|
| **Recorder** (one per fast device) | reads, stamps, appends | goes on |
| **Runner** | moves, switches, steps through the list | outputs off by the board's own time limit; recorders note the silence |
| **Guard** | watches heartbeats, disk, memory, temperature, time | asks for a safe stop; nothing else |
| **Plots, window, agent** | read only | nobody notices |

If a required recorder dies, stop safely and mark the trial interrupted. Start a new recording only after the cause is resolved and a new trial is approved. It never starts **motion or heat** again: after a fault they stay off until a person has looked.

## Guards for long runs

| Watch | Warn | Stop safely |
|---|---|---|
| Disk left, against what the rest needs | less than twice the rest | less than the current trial plus a reserve |
| Memory of each process | grows steadily | near the limit |
| Queue between reader and writer | half full | full: mark the gap, trial bad |
| Last sample of each device | older than a few periods | older than the limit on the card |
| Rate, against the rate test | off by more than the tested spread | off by 15% |
| Backup copy | late or failed | pause before the next trial if backup is required, and report the failure |
| Clock, sleep, update, network | jumped, planned | jump during a trial: bad |
| Total time, temperature, battery | near | at the limit |

- **Reserve** (try it on your system first): put a dummy file of some hundred MB on the disk at the start; delete it when the disk is full, so the log, the end marker and the safe stop can still be written.
- Queues have a size. Memory that can grow without limit will.
- Work out the space before: rate × channels × bytes × time, plus video, times two.
- Plan for sleep, updates, USB power management and power loss. Verify that logging continues behind a locked screen. Keep access controls in place.

## When something fails

Catch everything at the outermost level, and do this in order, each step even if the one before failed:

1. outputs off or held, by the rule on the card;
2. write what is still in hand, flush, sync;
3. write the error with its full text, the time, the trial, the last good sample of every device;
4. mark the trial **interrupted**, close the files, seal them;
5. tell the user: message, sound, light.

| Error | Then |
|---|---|
| one late or broken reading | write the gap, go on; more than the limit: stop |
| device lost | safe stop, trial bad, set stopped. Reconnecting does not continue a trial |
| disk or memory near the end | finish the trial if safe, then stop |
| error in a plot or a message | log it, go on; it never touches recording |
| unknown error | safe stop |

Never an empty "catch and go on": an error that is not written down did happen anyway.

## Picking it up again

A journal has one line for every step: planned, started, closed, good or bad. After any crash:

1. Read the journal, look at each file up to its last whole block, list what exists.
2. A trial that started and did not close is **interrupted**: kept, marked, not repaired, not continued.
3. A person finds the cause and fixes it. What to redo after the fix is in the change table in the hub.
4. Confirm pending trials and obtain approval before resuming in a new session part. Retry only if agreed and still appropriate. Use a new trial ID linked to the interrupted attempt.

Running the recovery twice must do no harm.

## Before a run over an hour

- With hazardous outputs isolated and a harmless stand-in, simulate a recorder crash, a lost data link and a full test volume. Check the safe response and count what survived. Never fill the working drive or disconnect a live power or motor lead.
- Run a tenth of the time; look at memory, disk and temperature against time. A straight line up is a failure later.
- Read yesterday's backup with another program on another computer.

Safety is as for anything that runs on without a yes each time: limits, kill switch, hazard table ([yolo.md](yolo.md), [safety.md](safety.md)). A program that survives an error must never mean a heater that survives it.
