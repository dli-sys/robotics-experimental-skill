# Sampling rate and latency test

Before trusting a timing comparison, measure the measuring. Show the result before trials that rely on it. Keep the check proportional: one logged sensor needs rate, gaps and recording checks under the intended load; a scale read by eye needs none. A witness video needs a trial label. Compare channels in time only after checking their relative timing.

Start with stationary equipment. Any actuator check or physical marker must be safe, reviewed and approved; omit actuator steps when no actuator is involved. Ten repetitions and a minute per device are useful starting points, not fixed requirements or guarantees about rare delays.

## The test

**1. Each device alone**

Use the requested settings and enough data to see the sampling pattern.
- source rate: sample-counter change divided by elapsed sample time, with the clock identified; for contiguous samples this is `(samples − 1) / (last sample time − first sample time)`
- delivery rate and gaps separately, from host receipt times; buffered arrivals do not measure sampling jitter
- median sample interval, spread and largest gap; report percentiles only with enough observations
- missing, repeated or backward counters/timestamps; blocks, resets and overflows
- drift against the common clock, if measurable, and a still reading: noise, zero, smallest step

Without device counters or sample timestamps, say which losses and timing errors cannot be detected. Do not turn a repeated value into evidence of a repeated sample; a stationary sensor can legitimately repeat values.

**2. All devices together, under real recording load**

Use the actual rates, video, processing and disk writes. Run long enough to expose queue growth, thermal changes and drift relevant to the intended trial; short tests do not establish overnight stability. Compare source rate, delivery gaps, lost data and size on disk with step 1. If powering the actuator changes noise or timing, repeat with it safely powered.

**3. Time until data arrives, repeated starts**

Log start intent, each device's command, acknowledgment and first arrival. Report median and observed range, with the repetition count. Restart the way a real trial does. First arrival includes transport/buffering; it does not by itself identify the first acquisition time. Already-streaming devices need a readiness check and event alignment instead.

**4. Actuator latency, when relevant**

Measure command to first real effect, seen by a sensor, not inferred from the command log. Include that sensor's timing uncertainty. Use only approved harmless commands, repeated enough to expose variation.

**5. Relative lag, repeated shared events**

Use one event each compared channel sees directly: a light, a tap, a pulse on a wire. Do not send it through the sample whose response is under study. For camera and force, offer a safe visible tap on the load cell if timing matters; an LED alone cannot mark force data. Choose a reference channel, event detector and clear sign convention. A wire or photodiode reference also has delay and uncertainty; do not call it exact.

Spread events across starts and through a representative recording. Separate constant offset, variation and drift. A growing lag could be clock drift or accumulating buffered data: inspect device timing and queues. A filter may change shape and frequency response, so a repeatable step lag is not automatically a valid correction for every waveform. If no suitable event exists, report what remains unknown.

**6. Check the timing program**

Feed the analysis a small, clearly marked synthetic case with known rates, offset and drift. Add a missing sample or block. Verify correction direction, units, counter-to-time conversion and that gaps stay missing. Compare a few event times and sample counts by an independent calculation. Use this to diagnose the program; it is not a hardware calibration.

## Report

Show a compact table, with raw interval/event plots available. Keep source sampling and receipt timing distinct.

| Device | Asked / source rate | Delivery alone / together | Largest gap / missing | Drift | Time to first arrival: median (range), count | Relative lag ± uncertainty | Verdict |
|---|---|---|---|---|---|---|---|

Then say:
- what is fine, what is not, and what it means for the question;
- the **remaining timing uncertainty**, including detection, sampling/exposure, reference timing and observed variation; for position, convert with speed × timing uncertainty;
- the **join rate**, keeping native streams and labeling interpolation;
- the **sync method**: reuse a measured correction only if stable within tolerance under this load; otherwise use events during affected trials or hardware timing.

Observed extremes in ten trials are not guaranteed worst-case limits. Record unmeasured contributions instead of inventing a precise error bound.

## Deciding

| Found | Then |
|---|---|
| No unexplained loss, and residual timing uncertainty meets the question's tolerance | proceed with the measured limitation recorded |
| Right alone, low together | investigate queues, disk, ports and processing; reduce avoidable work and rerun under load |
| Source rate steady but not the requested rate | check supported settings and the manual; use the measured source rate or change the setting |
| Receipt rate low but source counters advance normally | investigate delivery or loss; do not rename throughput as sample rate |
| Offset behaves like a constant delay over the relevant signal bandwidth | apply the measured relative correction to derived times; preserve raw stamps |
| Delay varies or drifts beyond tolerance | events during each trial, better source timestamps, or hardware timing; a trigger alone does not remove all sensor/filter delay |
| Missing samples or overflow | diagnose before collecting dependent measurements; preserve failed data and gaps |
| A device cannot meet the tolerance | say what question it can still answer; user acceptance changes the scope, not the measured accuracy |

## When to repeat

- Full relevant checks: new device, wiring, port, computer, rate, resolution, filter, driver or recording load.
- Short check each day and after a fault or repair: a brief recording together, a few starts and a shared event if timing is needed. Compare with the full test and extend the check if it differs.

Save the check with its own ID and write that ID into trials relying on it. Keep the raw data, settings, clock definitions, correction and diagnostic-program version.
