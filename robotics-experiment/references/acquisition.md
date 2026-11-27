# How the script reads several devices

Three ways, from simple to heavy. Start at the first and move up only when a measurement says so. One thing is the same in all three: every sample gets its own time when it arrives, every device keeps its own rate in its own raw file, and joining happens afterwards in analysis ([timing.md](timing.md)).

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
- One clock for all stamps, the kind that never jumps (monotonic), plus the wall time once at the start.
- One shared stop flag. Every reader checks it and closes its file; an error in one reader is caught, logged and stops the rest safely.
- In Python, threads suit waiting on serial ports and sockets. Work that keeps the processor busy, such as encoding video, goes into its own process.

**Move here when** the pass time in way 1 is too long or wanders, a read blocks, rates differ by about ten times, or a device sends in blocks ([high-rate.md](high-rate.md)).

## 3. One recorder per device, straight to disk

Each device has its own process, or the maker's own recorder, writing its native format to disk at full rate. The script only starts them, stops them and logs the events. Middleware such as ROS with bag recording is one ready-made form of this: every message is stamped and stored, and tools for replay exist.

- Check where the time stamp is made. A stamp set when the message was received includes the transport delay; one set by the driver or the device is closer to the truth.
- Middleware costs a day of setup and its own failures. It pays for itself with many devices, several computers, or a lab that already uses it. For two sensors it is too much.
- Watch the disk: writing rate, free space, and dropped samples ([repeated-running.md](repeated-running.md)).

**Move here when** the rate is very high, there are many devices or more than one computer, or a reader thread cannot keep up.

## When software is not enough

If the question needs timing finer than the computer can give, about a millisecond on an ordinary system, no arrangement of threads fixes it. Use a hardware trigger or a shared sync line, and record that line as a channel.

## Choosing

| Sign | Way |
|---|---|
| A few sensors, tens of samples a second, timing needed to about a pass | 1 |
| Pass time wanders, one read blocks, rates far apart, blocks of samples | 2 |
| Very high rate, many devices, several computers, existing middleware | 3 |
| Timing needed below about a millisecond | hardware trigger, with any of the three |

Measure before moving up. A loop that passes the rate and latency test is finished; rewriting it with threads adds ways to fail and nothing else.
