# Fast sensors, slow links, and buffers

For sensors at thousands to hundreds of thousands of samples per second, or any device that sends data in blocks because the link is slower than the sensor.

**For uniform hardware sampling, the sample counter carries the timing.** Confirm the device really samples uniformly and check counter resets or wraps. Buffers, drivers and transport add delay and jitter. Use counters or device timestamps to reconstruct sample times; host arrivals help diagnose delivery and estimate a clock mapping, not an exact acquisition time.

## What every block must carry

Values need enough metadata to identify timing and loss. One timestamp can be useful if its sample association and clock are documented; a timestamp without that meaning is not enough.

| Field | Why |
|---|---|
| Number of the first sample since start | gives time; shows gaps |
| Block number | shows a lost or repeated block |
| Samples and channels in the block | partial blocks happen |
| Configured/reported rate and measured rate | distinguish settings from verified sampling |
| Device status: overflow, error, saturation | silent loss becomes visible |
| Host clock just after the read | diagnose delivery; help estimate the clock mapping |
| Scale and unit | raw integers stay usable |

If the device already sends counters, keep them. Throwing away a packet header throws away the only proof that nothing was lost.

## Turning counts into time

1. `sample number = first sample of block + position in block`. Preserve counter gaps; never renumber received data as though nothing was lost.
2. Identify what the block timestamp means. A host stamp after a full read is later than the last sample by buffering and transfer delay; it is not the first sample's time.
3. For uniform sampling, fit host receipt time against the corresponding last sample counter across the recording. The slope is **seconds per sample**; its reciprocal estimates rate. This estimate assumes transport delay has no sustained trend. Inspect residuals and queue growth; do not fit a growing backlog into the sampling clock. Early-arrival fits may reduce positive jitter but do not remove unknown constant delay.
4. Anchor or check the mapping with shared events recorded **in the fast stream itself**, relative to a named reference. Repeated events expose drift and changing delay. Record fit residuals, event uncertainty and remaining limitations. Correct only derived times, not raw counters or stamps.

A whole block stamped as one sample hides its duration. Counting received values at the nominal rate hides lost blocks and clock error. Device counters preserve those gaps; calibrated shared events establish the offset that arrival times alone cannot.

## Best sync: put the clap into the fast stream

Wire the start signal, the camera's frame pulse or the tracker's sync output into a spare channel of the fast device. The sampled edge locates the event within a sample interval, plus signal and detection uncertainty. Finer interpolation needs validation. Repeated pulses help detect drift and missing events; check frame counters before attributing a missing pulse to a dropped frame. Check voltage levels first; the user makes the connection.

Several fast devices: share a compatible hardware start trigger **and**, when needed, a sample clock. Independent clocks can drift after a common start. Verify trigger latency, channel offsets and clock configuration; a wire alone is not proof of alignment.

## Record at the source, send a summary

- **Write the full data next to the sensor,** to disk or on-board memory, in binary, while running. If a tested link can carry the full stream without loss, host recording is also suitable.
- **Send a summary for watching:** minimum, maximum, mean and spread per 10 to 50 ms. It shows spikes that picking one sample in a thousand would miss. Mark it as a summary, so it is never analyzed as raw.
- **Reading never waits** for writing, plotting or sending. One thread reads into a queue; others take from it. No delays in the read loop.
- **When something is full, say so.** An overflow or a dropped block ends the trial as bad. A queue of length one that silently keeps the newest value is fine for a display and wrong for a recording.

## Budget before the trial

`bytes per second = rate × channels × bytes per sample`

| 200 kHz | 16-bit integers | 64-bit floats | Text (JSON) |
|---|---|---|---|
| 1 channel | 0.4 MB/s | 1.6 MB/s | 4 MB/s |
| 4 channels | 1.6 MB/s | 6.4 MB/s | 16 MB/s |

- Store the converter's own integers with a scale when supported. A 64-bit float uses four times the storage of a 16-bit integer without adding converter resolution.
- Link and disk should manage at least twice the budget, tested for the length of a real trial.
- Size the buffer and block length from tested rate, memory and acceptable latency. Several seconds of buffering and 20–100 ms blocks are starting points, not requirements. Small blocks cost overhead; large ones delay monitoring and lose more samples if dropped.
- A quoted rate is often the **total** over channels: 200 kHz over four channels may mean 50 kHz each, and the channels may be sampled one after another. Read the manual; correct the known offset.

## When the link cannot keep up

In this order:
1. Record on the device (memory card, on-board memory), download after the trial, verify the count.
2. Record into a ring buffer and keep only a window around a trigger, including before it.
3. Integers instead of floats or text; lossless compression; fewer channels.
4. Filter and reduce on the device, and record that it was done.
5. Lower the rate. Last, because it cannot be undone.

Request-and-answer reading (one request, one sample) is limited by the round trip and never evenly spaced. Use streaming if the device has it.

## Sampling itself

- Use suitable analog anti-alias filtering before conversion. Content above half the sample rate can fold into the measured band and cannot generally be separated afterwards.
- Reduce by **low-pass filter, then decimate**. Choose the cutoff and stopband rejection for the new sample rate and signal band; a moving average is not sufficient for every signal. Record the filter and its delay, and verify with a known in-band signal plus an out-of-band disturbance.
- For spectra use the measured rate, not the assumed one. Never compute a spectrum from a display variable that a loop reads at its own pace: values repeat and are missed.
- Saturation and the sensor's own bandwidth are limits too: sampling faster than the sensor responds only records more of the same.

## Joining with slow sensors

Do not force every slow channel to 200 kHz. Keep the fast stream **native and untouched**, and join at a custom rate that suits the question. This is the default when one sensor is about ten times faster than the rest. Put per-interval features of the fast stream into the joined table: mean, spread, peak, energy in a band. Look at fast events in the native stream, using the joined table to find them.

## Checks

- For a contiguous counter interval, unique samples received = last counter − first counter + 1. Account for counter wraps, resets, intentional windows and partial blocks. Compare elapsed sample time with (last counter − first counter) / measured rate.
- No gap in block or sample numbers; no overflow flag.
- Inspect fit residuals for steps or trends; diagnose clock changes, buffering and loss using counters and shared events rather than naming a cause from shape alone.
- A known tone or tap comes out at the right frequency, time and size.
- A full-length rehearsal ran without one dropped block.
