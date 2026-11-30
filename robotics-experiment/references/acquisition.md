# How the script reads several devices

Three ways, from simple to heavy. Start at the first and move up only when a measurement says so. One thing is the same in all three: every sample is stamped when it arrives, which is good for diagnosis and for request-and-answer reads. A device that samples on its own timer takes its sample times from its own counter or time stamp, fitted to the computer's clock over the whole recording, because arrivals come in clumps (a USB serial adapter delivers in bursts of up to 16 ms by default), every device keeps its own rate in its own raw file, and joining happens afterwards in analysis ([timing.md](timing.md)).

## 1. One loop

```
while running:
    read sensor A, stamp it
    read sensor B, stamp it
    ...
    write one line
```

Nothing is wrong with this. It is the easiest to write, to review and to stop, and for a few slow sensors it is the right choice.

What it costs: the sensors are read one after another, so within one pass they are apart by the time each read takes, and the pass can go no faster than the sum of all reads. One slow or blocking read holds everything back, and the loop time is no longer steady.

- Stamp each read separately, not once per pass. Then the skew is recorded instead of hidden.
- Log how long each pass took. A pass time that wanders is the first sign of trouble.

**Good enough when** the longest pass is small against the timing the question needs, and no device is asked for less than it can give. The rate and latency test shows both ([rate-latency-test.md](rate-latency-test.md)).

## 2. One reader per device

Each device gets its own thread, which reads at that device's pace, stamps on arrival with the same clock, and passes samples on. A slow device no longer delays a fast one, and each stream keeps its true rate.

- Each reader writes to its **own append-only file**, directly or through a queue to a writer. Collecting into arrays in memory to save at the end breaks the rule that raw data must survive a crash ([repeated-running.md](repeated-running.md)).
- One clock for all stamps, the kind that never jumps. In Python use `time.perf_counter_ns()`: on Windows before Python 3.13 the other clocks advance in steps of about 16 ms, plus the wall time once at the start.
- One shared stop flag. Every reader checks it and closes its file; an error in one reader is caught, logged and stops the rest safely.
- In Python, threads suit waiting on serial ports and sockets as long as nothing else in that process computes: a reader can only stamp once it has the interpreter back, and one busy thread beside it adds milliseconds of delay. Take the stamp on the line right after the read returns. Work that keeps the processor busy, such as encoding video, goes into its own process.

**Move here when** the pass time in way 1 is too long or wanders, a read blocks, rates differ by about ten times, or a device sends in blocks ([high-rate.md](high-rate.md)).

## 3. One recorder per device, straight to disk

Each device has its own process, or the maker's own recorder, writing its native format to disk at full rate. The script only starts them, stops them and logs the events. Middleware such as ROS with bag recording is one ready-made form of this: every message is stamped and stored, and tools for replay exist.

- Check where the time stamp is made. A stamp set when the message was received includes the transport delay; one set by the driver or the device is closer to the truth.
- Middleware costs a day of setup and its own failures. It pays for itself with many devices, several computers, or a lab that already uses it. For two sensors it is too much.
- Watch the disk: writing rate, free space, and dropped samples ([repeated-running.md](repeated-running.md)).

**Move here when** the rate is very high, there are many devices or more than one computer, or a reader thread cannot keep up.

## A device that records by itself

Some equipment gives the script only **start and stop**, not the data: motion-capture software, a high-speed camera, a test machine, a logger with its own program. The device records into its own file with its own settings, and that is often what the user wants, because the calibration, the tracked bodies and the processing set up in the maker's software stay exactly as they were. Do not fight this. It is way 3 with a recorder somebody else wrote.

The script then has three jobs:

- **Name the recording.** If the interface accepts a file or take name, the script sends the trial's own name and key before each start, so the device's file and the script's files match by name ([recording.md](recording.md)). Never leave this to typing in the maker's window.
- **Or match by time.** If no name can be set, the script logs the moment it sent start and stop, and the device's file is matched afterwards by its own start time. Check first which clock the device stamps with and how far that clock is from the script's computer; on two computers, sync the clocks or measure the difference that day. Log the device's file name in the trial record as soon as it is known.
- **Confirm it really started.** A start command that was sent is not a recording that began. Ask the device for its state, or its frame counter, after start and after stop, and stop the trial if it does not answer. This guards the effect, not the command.

Timing: the delay between the script's start and the device's first frame is that device's latency, measured in the rate and latency test only if the script can see its first frame (a live stream). A recorder the script cannot see into is treated as not synced until shown otherwise: a shared event in every recording, its sync output, its timecode, or the start time it writes into its own file ([rate-latency-test.md](rate-latency-test.md)). If the device also offers a live stream, record it as a second, rougher copy stamped on arrival. It gives a check on the sync and a fallback if the export goes wrong, while the device's own file stays the raw data.

After the session, export from the maker's software by batch if it can, with the settings written down, and copy the native files into the session folder and the backup untouched.

## When software is not enough

If the question needs timing finer than the computer can give, which on an ordinary desktop system is a few milliseconds at best and tens of milliseconds when it is busy, no arrangement of threads fixes it. Use a hardware trigger or a shared sync line, and record that line as a channel.

## Choosing

| Sign | Way |
|---|---|
| A few sensors, tens of samples a second, timing needed to about a pass | 1 |
| Pass time wanders, one read blocks, rates far apart, blocks of samples | 2 |
| Very high rate, many devices, several computers, existing middleware | 3 |
| Timing needed finer than a few milliseconds | hardware trigger, with any of the three |

Measure before moving up. A loop that passes the rate and latency test is finished; rewriting it with threads adds ways to fail and nothing else.
