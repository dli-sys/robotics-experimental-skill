# Starting, latency and sampling rates

Measure first: [rate-latency-test.md](rate-latency-test.md). Keep three times separate: command sent, measurement made, data received.

- **Starting pistol:** one start intent coordinates the trial. Log each device's command too; software calls sent one after another are not simultaneous triggers.
- **Clapperboard:** one physical event appears in each recording, so their relative timing can be measured.

## Combined

1. Log the start intent and each command, acknowledgment and first arrival on one monotonic clock.
2. **First arrival − command time** measures time until data arrives, including startup, buffering and transport. It is a readiness check, not proof of when the first sample was acquired. A stream already running has no new acquisition start just because the script began reading it.
3. Keep device timestamps, sample counters and arrival stamps. Identify what each stamp refers to: exposure start or middle, conversion, block boundary or receipt. Clear stale buffers only using a supported procedure, before the baseline and shared event; never discard useful raw data silently.
4. Use a shared event to measure the relative offset. It must reach the channels directly, not through the material or mechanism whose response is being studied. Make it long enough to be detected by the slowest device, with a clear edge. A safe visible tap on a load cell can link a camera and force trace; an LED alone cannot appear in a force trace.

Choose a reference channel and record how the event was detected. If B sees the same event 20 ms later than reference A, shift B's **derived** times 20 ms earlier. Keep the original times. This estimates relative delay; A may itself be late. Include sampling interval, exposure, event detection, reference delay and observed variation in the uncertainty.

Repeated events show whether one offset is enough. A stable filter or sensor response may still have different delay at different frequencies; only use a constant shift when it is adequate for the signal and question. Do not align peaks just to make results agree: a physical lag may be the result.

**One computer can timestamp arrivals on a single clock.** No extra clap is needed in each trial if calibration under the actual recording load shows stable timing within tolerance. Otherwise add markers in the affected trials or use hardware timing. Devices with their own clocks need a measured mapping to the common clock; events across the recording check drift. A growing arrival lag can also be a growing queue, so inspect source counters and buffering before fitting a clock correction.

How good is good enough: for position, speed × timing uncertainty should be below the allowed position error. At 5 mm/s, 100 ms contributes 0.5 mm. Use the equivalent error for the quantity being compared. A video used only to show what happened needs a trial label, not precise alignment: [unsynced-camera.md](unsynced-camera.md).

## Easy or primed start

- **Easy (default):** sensors and robot are asked to start together. Treat the actuator as another channel: command time and first real effect are different.
- **Primed:** sensors stream first; the robot moves only when valid, current data is arriving, and stops before recording ends. The default for motion-controlled tests.

Choose primed when the first moments of motion matter, a rest baseline is needed, the run is short compared with startup delays, or it cannot be repeated. Record which was used. Check actual recording state, not a fixed wait.

## Different rates

Use the highest useful rate for a joined table, or a custom rate suited to the question. When one sensor is about ten times faster than the rest, keep it native and join summaries at a custom rate: [high-rate.md](high-rate.md).

1. **Correct timing first.** For a uniformly sampled stream, `time = measured anchor time + (sample counter − anchor counter) / measured rate`. The anchor must refer to the identified sample, not simply the first block's arrival. For independent device clocks, use a validated clock mapping. Arrival stamps remain receipt times; apply only a measured correction and never subtract startup delay again from stamps that already include it.
2. **Resample only derived data.** Keep the native files untouched. A slow sensor gains points, not information; label interpolation and retain measured-versus-filled status.
3. **Use the supported overlap.** After correction, real samples must bracket interpolated points. Leave dropouts missing, do not extrapolate, and trim only derived comparisons. The stop command is not necessarily the last sample time.

- Downsampling needs a suitable low-pass filter before reducing the rate; record its settings and delay.
- Match video using its actual frame timestamps, with the time difference shown. Interpolate only extracted numbers when justified, not images or missing frames.
