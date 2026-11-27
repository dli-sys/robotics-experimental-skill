# Fast sensors, slow links, and buffers

For sensors at thousands to hundreds of thousands of samples per second, or any device that sends data in blocks because the link is slower than the sensor.

**The sample number is the clock.** The sensor's hardware takes samples evenly. Everything after it (buffer, driver, network, program) is late and uneven. So time comes from counting samples, and arrival times are used only to find where the count begins.

## What every block must carry

A block of values alone, or with one time stamp, is not enough. It cannot say which sample the stamp belongs to, how far apart samples are, or whether a block is missing.

| Field | Why |
|---|---|
| Number of the first sample since start | gives time; shows gaps |
| Block number | shows a lost or repeated block |
| Samples and channels in the block | partial blocks happen |
| Sample rate the device reports | not the one requested |
| Device status: overflow, error, saturation | silent loss becomes visible |
| Host clock just after the read | to place the count on the common clock |
| Scale and unit | raw integers stay usable |

If the device already sends counters, keep them. Throwing away a packet header throws away the only proof that nothing was lost.

## Turning counts into time

1. `sample number = first sample of block + position in block`
2. The host stamp belongs to the **last** sample of the block, plus transfer time. The first is one block earlier.
3. Fit host stamp against last sample number over the **whole** recording. The slope is the true rate on the common clock. Move the line down to the earliest arrivals, so jitter drops out.
4. A constant transfer delay remains. Remove it with a shared event recorded **in the fast stream itself**.

How much it matters, from a simulation (200 kHz, 50 ms blocks, one minute, clock 0.008% fast, 4 ms transfer, random jitter):

| Method | Error |
|---|---|
| One stamp for the whole block | 4 to 105 ms |
| Stamp taken as the first sample | 54 to 105 ms |
| Received samples counted at the nominal rate | 10 to 15 ms, and 50 ms more for each lost block after it |
| Device sample number, fit over all blocks | 3.3 to 4.1 ms, unaffected by the lost block |
| The same, with a shared event in the stream | removes the constant part |

## Best sync: put the clap into the fast stream

Wire the start signal, the camera's frame pulse or the tracker's sync output into a spare channel of the fast device. One event then has sub-sample timing there, and pulses repeating through the trial show drift and dropped frames of the slow device. Check voltage levels first; the user makes the connection.

Several fast devices: share a hardware start trigger **and** a sample clock. A shared start without a shared clock still drifts apart.

## Record at the source, send a summary

- **Write the full data next to the sensor,** to disk or on-board memory, in binary, while running. Do not send raw data through a link just to record it on the other side.
- **Send a summary for watching:** minimum, maximum, mean and spread per 10 to 50 ms. It shows spikes that picking one sample in a thousand would miss. Mark it as a summary, so it is never analyzed as raw.
- **Reading never waits** for writing, plotting or sending. One thread reads into a queue; others take from it. No delays in the read loop.
- **When something is full, say so.** An overflow or a dropped block ends the trial as bad. A queue of length one that silently keeps the newest value is fine for a display and wrong for a recording.

## Budget before the trial

`bytes per second = rate × channels × bytes per sample`

| 200 kHz | 16-bit integers | 64-bit floats | Text (JSON) |
|---|---|---|---|
| 1 channel | 0.4 MB/s | 1.6 MB/s | 4 MB/s |
| 4 channels | 1.6 MB/s | 6.4 MB/s | 16 MB/s |

- Store the converter's own integers with a scale. Floats are four times larger and hold no more information.
- Link and disk should manage at least twice the budget, tested for the length of a real trial.
- Buffer: several seconds. Block: 20 to 100 ms. Small blocks cost overhead; large ones delay the display and lose more when lost.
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

- A filter before the converter decides what is true. Frequencies above half the rate appear as false slow ones, and no later filter removes them.
- Reduce by **filter, then pick**. In a test with a 20 Hz signal and a 990 Hz disturbance brought from 200 kHz to 1 kHz, picking every 200th sample left an error of 0.35 of the amplitude; averaging first left 0.004.
- For spectra use the measured rate, not the assumed one. Never compute a spectrum from a display variable that a loop reads at its own pace: values repeat and are missed.
- Saturation and the sensor's own bandwidth are limits too: sampling faster than the sensor responds only records more of the same.

## Joining with slow sensors

Do not force every slow channel to 200 kHz. Keep the fast stream **native and untouched**, and join at a custom rate that suits the question. This is the default when one sensor is about ten times faster than the rest. Put per-interval features of the fast stream into the joined table: mean, spread, peak, energy in a band. Look at fast events in the native stream, using the joined table to find them.

## Checks

- Samples received = last sample number + 1, and = rate × duration.
- No gap in block or sample numbers; no overflow flag.
- Residuals of the fit: no steps (lost data), no trend (wrong rate).
- A known tone or tap comes out at the right frequency, time and size.
- A full-length rehearsal ran without one dropped block.
