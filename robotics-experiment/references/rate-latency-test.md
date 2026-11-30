# Sampling rate and latency test

Before anything else is measured, measure the measuring. No trial, not even a pilot, until this has been run and shown to the user. It takes ten minutes or more, depending on the number of devices, and usually finds something.

Scale it down: one logged sensor needs only step 1, and reading a scale or ruler by eye needs none of it. Two or more channels that are compared against each other in time need all of it, whether they come from two devices or from one board.

Run it with nothing moving, heating or spinning. Only step 4 needs an actuator, with a small harmless motion and a yes.

## The test

**1. Each device alone, one minute**

Requested settings, only this device.
- achieved rate: (samples − 1) ÷ (last stamp − first stamp), and the middle time step
- jitter: how far 95% and 99% of the steps are from the middle one, and the largest gap
- missing, repeated or backward samples; block and overflow counters
- does its clock run faster or slower than the common clock?
- a still reading: noise, zero, smallest step

**2. All devices together, as long as a real trial**

Same settings, same computer, video and disk writing on. Many setups pass alone and fail together. Compare with step 1: rate, gaps, size on disk.

**3. Start latency, ten starts**

Start signal to first signal, per device. Middle, smallest, largest, spread. Restart devices the way a real trial does.

**4. Actuator latency, ten commands**

Command to first real effect, seen by a sensor and not by the command log.

**5. Hidden lag, ten events**

One event every device sees: a light, a tap, a pulse on a wire. It must reach each device directly and not through the sample, or the sample's own lag, which may be the thing being studied, is counted as device delay. Give it one channel with almost no delay if possible (a wire or photodiode into the fastest device). What remains between devices is the lag that arrival times hide: sensor filters, exposure, driver queues. Make one such event in several starts, since a queue can differ from start to start, and repeat the rate check once with the actuators powered. Spread the events over a few minutes: a lag that grows is drift.

## Report

Show it as one table, with the raw step plot behind it.

| Device | Asked | Achieved alone | Achieved together | Largest gap | Missing | Drift | Start latency: middle (smallest to largest) | Hidden lag | Verdict |
|---|---|---|---|---|---|---|---|---|---|

Then say in plain words:
- what is fine, what is not, and what that would do to the result;
- the **timing error left** after correction, and what it means here: speed × timing error;
- the **join rate** to use: highest, or custom when one sensor is about ten times faster than the rest;
- the **sync method**: hidden lag measured once and subtracted (the normal case when one script records everything), or a shared event in every trial, for the devices that need it only.

## Deciding

| Found | Then |
|---|---|
| No missing samples, and rate error × trial length is below the timing error the question allows (or time comes from stamps or a fitted count) | go on. A hardware-timed device is within about 0.5%; 5% off means lost samples or a software-paced loop |
| Right alone, low together | shorter queue of work: record at the source, other port or computer, fewer pixels, lower rate |
| Rate steady but not the one asked | use the achieved rate everywhere, or change the setting |
| Latency steady (spread below the error allowed) | one number per device is enough; still log it each trial |
| Latency varies from start to start | measure it in **every** trial; never reuse a number |
| Latency varies more than the error allowed | shared event in every trial, or a hardware trigger |
| Hidden lag steady | subtract it |
| Hidden lag grows | clocks drift: fit the whole recording, or events at start and end |
| Missing samples or overflow | fix before anything else |
| A device cannot be made good enough | say what question it can still answer |

## When to repeat

- Full test: a new device, sensor, wiring, port, computer, rate or resolution (the change table in the hub).
- Short test at the start of each day at the setup, and after a fault or a repair: ten seconds together, three starts, one shared event. Compare with the full test; a difference is a finding.

Save the test like a trial, with its own ID, and write that ID into every trial that relies on it. Old tests show when a setup started to change.
