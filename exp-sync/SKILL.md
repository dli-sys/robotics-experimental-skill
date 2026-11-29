---
name: exp-sync
description: Synchronization stage of a robotics or physical experiment, and usable alone. Put every device on one clock and measure how well. Use when someone asks how to sync a camera with a sensor, robot, motion capture or logger; sees a shifted peak, a delay or drift between two recordings; has devices with different sampling rates or a sensor that sends data in blocks; asks about latency, timestamps, resampling, triggers, a clap or an LED; or before the first trial of any setup with more than one device.
---

# Synchronize: one clock, measured

Part of the `robotics-experiment` skill set. The rule above all, the two first principles and the conversation rules are in [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md); read that page first if it has not been read in this session. If it is missing, tell the user this stage needs it and where it came from, and continue with the rules below in mind: only a script the user has reviewed touches hardware and data, and the user keeps a stop that works without the program.

**First principle.** Nothing happens at exactly the same time. Every device starts, samples and reports at its own moment, so a recording approximates what happened. This stage makes the approximation as good as the question needs and states, in numbers, how good it is.

**You are here** before the first trial of any setup with more than one device, at the start of each day at the setup (short version), and whenever a device, cable, rate or computer changes. It also stands alone for someone who only asks a sync question.

## The method

- **Starting pistol:** one start signal from the script starts every device.
- **Clapperboard:** each device's first signal after the start shows when it really began. That delay is its latency. Remove the latency first, then resample.
- **Join rate:** resample to the highest rate, or to a custom rate. Use a custom rate by default when one sensor is about ten times faster than the rest. Raw files keep each device's own rate.
- **Everything on one script and one computer:** sync is done; add nothing.
- **A device that is not synced** (a phone, an action camera, a logger with its own memory): suggest the cheapest quick fix that is good enough, a tap, a clap, a wire or two LEDs: [unsynced-camera.md](../robotics-experiment/references/unsynced-camera.md).

Starting, latency and sampling rates: [references/timing.md](../robotics-experiment/references/timing.md). Fast sensors, buffered blocks or a slow link: [references/high-rate.md](../robotics-experiment/references/high-rate.md). Where data goes: [references/recording.md](../robotics-experiment/references/recording.md).

If the test shows samples read one after another in a loop are too far apart, or the loop time wanders, change how the script reads the devices: [acquisition.md](../robotics-experiment/references/acquisition.md).

## The test

**Before any trial: the sampling rate and latency test.** Each device alone, then all together; ten starts; one event every device sees. Show the table, say what timing error is left and what it means for this question, and settle the join rate and the sync method. No trial runs until it has passed or the user accepts the limit it found. A short version opens every day at the setup. How: [references/rate-latency-test.md](../robotics-experiment/references/rate-latency-test.md).

## Done when

The table of rate and latency per device has been shown. The timing error that is left is stated together with what it means for this question. The join rate and sync method are written in the protocol. The user has accepted the result or the limit.

**Next:** [exp-test](../exp-test/SKILL.md).
