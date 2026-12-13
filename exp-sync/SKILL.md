---
name: exp-sync
description: Timing and synchronization for an experiment on real hardware. A stage of robotics-experiment that also works alone for a timing question. Use when someone asks how to line up a camera, sensor, robot, motion capture or logger in time, sees a shifted peak, a delay or drift between two recordings, has devices with different sampling rates or a sensor that sends data in blocks, or asks about latency, timestamps, resampling, a hardware trigger, a clap or a sync LED. Not for clocks or data sync in software systems.
---

# Synchronize: one clock, measured

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**First principle 1, synchronized timestamps.** Nothing happens at exactly the same time. Every device starts, samples and reports at its own moment, so a recording approximates what happened. This stage makes the approximation as good as the question needs and says, in numbers, how good it is.

**You are here** before the first trial whenever two channels are compared in time, including two readings from one board. Repeat a short check each day and after a setup change. One logged sensor needs a rate and recording check; a scale or ruler read by eye needs neither. A video kept only as a witness needs a trial label, not precise sync.

## The method

- **Starting pistol:** one start intent coordinates the trial. Log it and each device's command time; sequential software commands are not simultaneous hardware triggers.
- **Clapperboard:** one event is identifiable in each recording. It measures relative timing. First data arrival is a separate readiness marker: it includes buffering and transport delay, so it is not automatically the time of the first measurement. Clear stale buffers only by a supported method, before recording the needed baseline or marker.
- **One script and one computer:** arrival times share a clock, but sample times may still differ. Test with one event each device sees directly, without confusing the sample's own response with sensor delay. For camera and force, a visible tap on the load cell can work if safe and sharp enough; a witness video alone needs no extra marker. If no shared event is available, name the remaining uncertainty.
- **Use only the sync needed:** reuse a calibrated offset only when its variation and drift stay within the question's tolerance under real recording load. Otherwise use a shared event during each trial or hardware timing. A filter's response is not always a simple delay that can be subtracted.
- **Join rate:** correct timing before resampling to the highest useful rate, or a custom rate when one sensor is about ten times faster. Use device timestamps or counters when available; keep arrival stamps for diagnosis. Preserve native raw files and label interpolated values. Join only the overlap supported by corrected sample times, with gaps left missing.
- **Easy or primed start.** Easy, the default for most kinds: sensors and actuator are asked to start together. Primed: sensors stream first, the actuator starts once valid current data is arriving and stops before recording ends. Choose primed when the first moments of motion matter, a rest baseline is needed, the run is short compared with startup delays, or it cannot be repeated. Motion-controlled tests start primed.
- **A device that is not on the script** (a phone, action camera or independent logger): use the cheapest sync that is good enough, only if its data will be compared in time: [unsynced-camera.md](../robotics-experiment/references/unsynced-camera.md).

More: [timing.md](../robotics-experiment/references/timing.md); fast sensors, blocks or a slow link: [high-rate.md](../robotics-experiment/references/high-rate.md); when a loop reads devices too far apart: [acquisition.md](../robotics-experiment/references/acquisition.md).

## The test

Before a timing comparison: check each device, then all together with the real recording load. Repeat starts and shared events to measure variation; ten is a starting point, not a guarantee. Show the table and remaining uncertainty, and say what it means for this question (for position, speed times timing error). Check the timing program with known timestamps and delays before trusting its correction. No trial relying on that timing runs until the check passes or the user accepts the stated limit. How: [rate-latency-test.md](../robotics-experiment/references/rate-latency-test.md).

## A recording that already exists

Ask for the raw files with native timestamps or counters and the few lines of their program that assign time and resample. For human or animal studies, check permissions and request only necessary, de-identified extracts. Inspect the software first. Common mistakes include stamping a whole block as its first sample, mixing seconds and milliseconds, shifting indices by one or subtracting the same delay twice. Reproduce the calculation on known, separate test inputs. Explain the order in plain words. “Resampling can put both signals on one time grid. It leaves a timing offset in place. Measure each device’s delay against a common reference. If a shared marker repeatedly appears 8 ms late on one channel, subtract 8 ms from that channel’s times on a copy. Check another marker, then resample over the overlap.” This example assumes a stable offset and comparable clocks. A marker seen only by the two devices gives relative lag. If none exists, explain what remains unknown. A real lead or lag may be part of the answer.

## Done when

The table of rate and delay per device has been shown, with the timing error left and what it means here. The user has accepted the result or the limit. If a protocol exists, the join rate and sync method are written in it.

**Next:** [exp-test](../exp-test/SKILL.md).
