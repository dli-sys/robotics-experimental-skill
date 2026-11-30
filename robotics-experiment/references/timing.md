# Starting, latency and sampling rates

Measure first: [rate-latency-test.md](rate-latency-test.md). The numbers it gives are what the rest of this page corrects.

Devices never start at the same instant. Two old tricks deal with that; combine them.

- **Starting pistol:** one signal starts everything. It causes the trial and makes automation possible.
- **Clapperboard:** each device shows a moment that can be found in its own recording. It measures what really happened.

## Combined

1. Send one start signal and log its time.
2. The clap is each device's **first signal after the start**. Empty serial buffers and drop queued camera frames at the start, or the first thing read is old data and the latency looks like zero. For a device that was already streaming, start latency has no meaning; only the shared event below counts.
3. **Start latency = first signal − start signal**, per device. For data whose time is built from a sample count, place the device where it really began. Data stamped on arrival already sits there.
4. Keep the part where everything is running: from the last device's first signal to the stop signal.

Log on one clock. Devices that keep their own time are put on that clock first. Cheap microcontroller clocks can drift enough to matter within a minute, so fit the whole recording, not only its start.

The first signal shows when data *arrived*. Cameras and wireless links can arrive tens of milliseconds late. Once per setup, in the rate and latency test and not in every trial, make one event every device sees (an LED, a tap), longer than the slowest device's sample interval, and measure the difference.

How good is good enough: speed × timing error should be smaller than the error the question tolerates. At 5 mm/s, 100 ms is only 0.5 mm.

**Everything on the same script and computer? Then no extra clap is needed in the trials.** Arrival times are on one clock; the delay inside each device was measured once with the shared event. Only a device that is not synced (a phone, an action camera, a logger, another computer) needs an extra clap, and then the cheapest one that is good enough: [unsynced-camera.md](unsynced-camera.md).

## Easy or primed start

- **Easy (default):** sensors and robot start together. Treat the actuator as one more channel with its own latency.
- **Primed:** sensors stream first; the robot moves only when all are running, and stops before they do. The default for motion-controlled tests.

Choose primed when the first moments of motion matter, a rest baseline is needed, the run is short compared with the slowest latency, or it cannot be repeated. Record which one was used.

A recorder counts as running when data arrives, not after a fixed wait.

## Different rates

Resample to the **highest rate**, or a **custom rate** the user chooses. When one sensor is far faster than the rest (about ten times or more), use a custom rate for the joined table by default and keep the fast stream native: [high-rate.md](high-rate.md).

1. Correct timing first. Resampling makes rates match; it cannot remove a delay. Data whose time is built from a sample count is placed at start + start latency + n ÷ rate. Data stamped on arrival is left where it is. Only the hidden lag found with the shared event is subtracted. Subtracting a start latency from arrival stamps moves the data the wrong way.
2. Resample.
3. Trim last, so real samples exist on both sides of every interpolated point.

- A slow sensor at a high rate gains points, not information. Keep its original rate and label interpolated values.
- Going below a sensor's own rate needs filtering first, or fast vibration becomes a slow signal that is not there.
- Match video frames to the nearest time. Interpolate only numbers taken from them.
