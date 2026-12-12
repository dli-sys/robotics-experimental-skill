# How the script reads several devices

Three ways, from simple to heavy. Start at the first and move up only when a measurement says so. Stamp each read or received block on arrival for diagnosis. For request-and-answer devices, log the request too; receipt time includes the reply delay. A hardware-timed device takes sample times from its counter or timestamps, mapped to the common clock and checked over the recording. USB and network data can arrive in bursts; the delay depends on the adapter, driver and settings. Keep each device's native raw stream and join afterwards ([timing.md](timing.md)).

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

- Stamp each read separately, not once per pass. This records receipt skew; shared-event checks still measure acquisition timing.
- Log how long each pass took. A pass time that wanders is the first sign of trouble.

**Good enough when** the longest pass is small against the timing the question needs, and no device is asked for less than it can give. The rate and latency test shows both ([rate-latency-test.md](rate-latency-test.md)).

## 2. One reader per device

Each device gets its own thread, which reads at that device's pace, stamps on arrival with the same clock, and passes samples on. This reduces blocking between readers; verify that each still keeps up under the full load.

- Each reader writes to its **own append-only file**, directly or through a queue to a writer. Collecting into arrays in memory to save at the end breaks the rule that raw data must survive a crash ([repeated-running.md](repeated-running.md)).
- One monotonic clock for host stamps; in Python, `time.perf_counter_ns()` is a practical choice. Record Python/platform versions and `time.get_clock_info("perf_counter")`, plus a wall-clock anchor for session labels. Clock resolution is not a guarantee of sampling or scheduling accuracy; verify comparability before combining clocks across processes or computers.
- One shared stop flag. Every reader checks it and closes its file; an error in one reader is caught, logged and stops the rest safely.
- Threads suit waiting on serial ports and sockets. Processing and interpreter contention can delay receipt stamps: stamp immediately after the read returns and measure with normal video and analysis load. Move heavy work to a separate process if the measured delay requires it.

**Move here when** the pass time in way 1 is too long or wanders, a read blocks, rates differ by about ten times, or a device sends in blocks ([high-rate.md](high-rate.md)).

## 3. One recorder per device, straight to disk

Each device has its own process, or the maker's own recorder, writing its native format to disk at full rate. The script only starts them, stops them and logs the events. Middleware such as ROS with bag recording is one ready-made form of this: every message is stamped and stored, and tools for replay exist.

- Check where the time stamp is made. A stamp set when the message was received includes the transport delay; one set by the driver or the device is closer to the truth.
- Middleware adds setup and failure modes. Reuse it when the lab already has it or the device count needs it; do not introduce it for a simple logger without a measured need.
- Watch the disk: writing rate, free space, and dropped samples ([repeated-running.md](repeated-running.md)).

**Move here when** the rate is very high, there are many devices or more than one computer, or a reader thread cannot keep up.

## A device that records by itself

Some equipment gives the script only **start and stop**, not the data: motion-capture software, a high-speed camera, a test machine, a logger with its own program. The device records into its own file with its own settings, and that is often what the user wants, because the calibration, the tracked bodies and the processing set up in the maker's software stay exactly as they were. Do not fight this. It is way 3 with a recorder somebody else wrote.

The script then has three jobs:

- **Name the recording.** If the interface accepts a file or take name, the script sends the trial's own name and key before each start, so the device's file and the script's files match by name ([recording.md](recording.md)). Never leave this to typing in the maker's window.
- **Or match by time.** If no name can be set, the script logs the moment it sent start and stop, and the device's file is matched afterwards by its own start time. Check first which clock the device stamps with and how far that clock is from the script's computer; on two computers, sync the clocks or measure the difference that day. Log the device's file name in the trial record as soon as it is known.
- **Confirm it really started.** A start command that was sent is not a recording that began. Ask the device for its state, or its frame counter, after start and after stop, and stop the trial if it does not answer. This guards the effect, not the command.

Timing: a live stream's first arrival proves delivery began, not when the native recording's first frame was exposed. Treat the native recorder as unsynced until a shared event, documented sync output or calibrated timestamps establish its timing. A file creation time alone is not enough. A live stream can be an optional rough check, but may have different buffering from the saved file; do not transfer its calibration without checking ([rate-latency-test.md](rate-latency-test.md)).

After the session, export from the maker's software by batch if it can, with the settings written down, and copy the native files into the session folder and the backup untouched.

## When software is not enough

If measured timing under real load cannot meet the question, more threads do not guarantee a fix. Prefer device timestamps, a hardware trigger or a shared sync line recorded as a channel. Measure remaining sensor, exposure and trigger delays too.

## Choosing

| Sign | Way |
|---|---|
| A few sensors, tens of samples a second, timing needed to about a pass | 1 |
| Pass time wanders, one read blocks, rates far apart, blocks of samples | 2 |
| Very high rate, many devices, several computers, existing middleware | 3 |
| Software timing fails the measured tolerance | hardware timing, with any of the three |

Measure before moving up. A loop that passes the rate and latency test is finished; rewriting it with threads adds ways to fail and nothing else.
