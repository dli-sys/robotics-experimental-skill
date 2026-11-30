---
name: exp-sync
description: Timing and synchronization for an experiment on real hardware. A stage of robotics-experiment that also works alone for a timing question. Use when someone asks how to line up a camera, sensor, robot, motion capture or logger in time, sees a shifted peak, a delay or drift between two recordings, has devices with different sampling rates or a sensor that sends data in blocks, or asks about latency, timestamps, resampling, a hardware trigger, a clap or a sync LED. Not for clocks or data sync in software systems.
---

# Synchronize: one clock, measured

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**First principle 1, synchronized timestamps.** Nothing happens at exactly the same time. Every device starts, samples and reports at its own moment, so a recording approximates what happened. This stage makes the approximation as good as the question needs and says, in numbers, how good it is.

**You are here** before the first trial whenever two channels are compared against each other in time: two devices, or two readings from one board, where a filtered or slow one lags the other. To see that lag, make one sharp event both readings feel directly: a single step or a short turn from rest, a tap on the body, a quick lift. If no such event exists, say that the lag between them is unknown and what that leaves unanswered, at the start of each day at the setup (short version), when a device, cable, rate or computer changes, and for anyone who only has a timing question. One logged sensor needs only the rate check. A scale or ruler read by eye needs none of this.

## The method

- **Starting pistol:** one start signal from the script starts every device, and its time is logged.
- **Clapperboard:** each device's first signal after the start shows when it began. That delay is its start latency. Empty input buffers and drop queued frames at the start, or the "first" signal is old data.
- **Keep the part where everything is running:** from the last device's first signal to the stop.
- **One script and one computer:** no clap, LED or other sync device is needed in the trials. This puts *arrival* times on one clock. It does not remove the delay inside each device (a webcam, a filtered amplifier and a wireless link each have their own), so the test below still measures it once, with one event every device sees.
- **Join rate:** resample to the highest rate, or to a custom rate; custom by default when one sensor is about ten times faster than the rest. Raw files keep each device's own rate. Resampling cannot remove a delay, so correct timing first: data whose time is built from a sample count is placed at start plus its start latency; data stamped on arrival is left where it is; only the hidden delay found with the shared event is subtracted.
- **Easy or primed start.** Easy, the default for most kinds: everything starts together and the actuator is one more channel with its own latency. Primed: sensors stream first, the actuator starts once all are running and stops before they do. Choose primed when the first moments of motion matter, a rest baseline is needed, the run is short compared with the slowest latency, or it cannot be repeated. Motion-controlled tests start primed.
- **A device that is not on the script** (a phone, an action camera, a logger with its own memory, a recorder that only takes start and stop): the cheapest fix that is good enough, a tap on the table, a light, a wire, two LEDs: [unsynced-camera.md](../robotics-experiment/references/unsynced-camera.md).

More: [timing.md](../robotics-experiment/references/timing.md); fast sensors, blocks or a slow link: [high-rate.md](../robotics-experiment/references/high-rate.md); when a loop reads devices too far apart: [acquisition.md](../robotics-experiment/references/acquisition.md).

## The test

Before any trial: each device alone, then all together; ten starts; one event every device sees. Show the table, say what timing error is left and what it means for this question (speed times timing error), and settle the join rate and the sync method. No trial runs until it has passed or the user accepts the limit it found. How: [rate-latency-test.md](../robotics-experiment/references/rate-latency-test.md).

## A recording that already exists

Ask for the raw time stamps. Check whether each device's delay was handled before resampling. Propose one event both devices see. Name no cause without data: part of a lead or lag may be real.

## Done when

The table of rate and delay per device has been shown, with the timing error left and what it means here. The user has accepted the result or the limit. If a protocol exists, the join rate and sync method are written in it.

**Next:** [exp-test](../exp-test/SKILL.md).
