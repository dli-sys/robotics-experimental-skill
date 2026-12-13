# Common hardware and signal problems

What goes wrong between the physical thing and the number in the file. Use it twice: while building, to ask before it happens, and while looking at raw data, to name what is seen. General knowledge, not a replacement for the data sheet of the actual part.

**The rule for filters and fixes.** Fix a problem as close to its source as possible, and record what was done. A problem removed in hardware never enters the data. A problem removed in software is hidden unless the raw file is kept. Every setting below (range, gain, filter, rate) is a condition and goes into the record; change one between conditions and the comparison is spoiled.

## Filtering

| Where | What it can do | What to watch |
|---|---|---|
| Hardware, before the converter (a resistor and capacitor, or a filter module) | The only place that stops **aliasing**: content above half the sampling rate folding down into the signal as a false slow wave | A single resistor and capacitor still passes most of the signal at its corner, so put the corner a decade or more below half the sampling rate, use a steeper filter, or sample at least ten times faster than the band of interest and filter digitally before reducing; it delays the signal a little |
| Inside the instrument or its app (a low-pass setting) | Convenient, often well made | It is applied before recording and cannot be undone. Write the setting down, keep it the same for every condition, and prefer it off or wide if the raw rate allows |
| Software, after recording | Free to change, repeatable, can be done forward and backward so that it adds no net delay; it then also acts backward in time, so a step starts to rise before it happened. Use it for shapes and loops, and read onsets, contact moments and delays from raw data | Cannot remove aliasing that is already recorded. Keep the raw file and filter a copy |

A filter can shift or reshape a signal. Its delay may depend on frequency, and mismatched filters can resemble clock error or hysteresis. Measure with the filters in place and check the relevant signal band before applying a constant correction.

## Range, saturation and resolution

- **Saturation.** The signal goes beyond what the sensor, the amplifier or the converter can show and is cut flat. In raw data: a flat top or bottom at a suspiciously round value. It can hide inside a filtered signal, where the flat top is rounded off. Choose the range so the largest expected value sits at about half to three quarters of it, and let the script flag any sample near the ends.
- **Too little resolution.** A small signal on a large range shows as steps. Use a smaller range, more gain, or a converter with more bits.
- **Overload damage.** Beyond the measuring range lies the range that breaks the sensor. Know both numbers for a load cell before pressing on it.

## Voltage levels and inputs

- **Level mismatch.** A 5 V signal into a 3.3 V input, or a sensor output larger than the converter's range. A two-resistor divider or a level shifter brings it down; without one the reading saturates or the input is damaged.
- **A divider loads the source.** With a weak source, the divider or the converter itself pulls the voltage down and the reading is low. Keep the divider's output resistance inside what the converter asks for (often about 10 kΩ or less on a microcontroller), or add a buffer amplifier. A divider to ground does nothing for a signal that goes negative, such as a ±10 V output: that needs an offset stage or a bipolar input, or the input is damaged.
- **Floating input.** A pin connected to nothing reads noise that looks like data. Pull it up or down with a resistor. A trigger line needs this most of all.
- **Switch bounce.** A mechanical contact gives several edges for one press. Debounce it in hardware or software, or a trigger fires twice.

## Noise, ground and power

- **Mains hum.** A steady 50 or 60 Hz wave on a small signal. Shorter and shielded or twisted cables, sensor leads away from power leads, an instrumentation amplifier for bridge sensors.
- **Motor and switching noise.** Spikes in step with a motor or a pulsed heater. Give motors and logic separate supplies, add capacitors at the supply pins, and keep sensor wiring apart.
- **No common ground.** Two devices that exchange a signal need a shared reference; without it readings jump or the trigger never arrives.
- **Ground loop.** The opposite case: two ground paths, often through a laptop charger and a lab power supply, add an offset or hum. It may vanish on battery, which is the test. Use one ground point or isolation.
- **Supply dips.** A motor starting pulls the voltage down; the board resets or the sensor reading jumps at that moment. Use a separate or stronger supply, and record the supply voltage as a channel. A battery that sags over the day changes the robot, so log it.
- **Switching a coil.** A relay, solenoid or motor switched off sends a voltage spike back. For a load switched in one direction only, a diode across the coil, reverse-biased with its cathode to the positive side, protects the switch and keeps the spike out of the data. Fitted the other way it shorts the supply. Never across a motor driven in both directions; an H-bridge has its own. A plain diode also makes a relay or valve release later, by milliseconds: measure that delay if timing matters.

- **A board that restarts.** Opening the serial port resets most Arduino-type boards: one to two seconds of bootloader, commands sent in that time are lost, and pins float until the code runs. Wait for the board's first line before sending anything, and put a pull-down on any pin that switches power.
- **Counters that wrap.** A microsecond counter on a small board starts again from zero after about 71 minutes, and a 16-bit sample counter within about a minute at 1 kHz. Unwrap before fitting, and store time as integers or 64-bit numbers.

## Cables and links

- **Reflections on long lines.** Fast signals on a long cable bounce at an open end and corrupt data. Lines such as RS-485 and CAN need a terminating resistor at each end; errors that appear only with the long cable point here.
- **USB.** Long cables, unpowered hubs and many cameras on one controller drop frames or devices. Powered hub, shorter cable, cameras spread over controllers.
- **Wireless.** Packets are lost and delayed in bursts. Number every packet so the loss shows, and know what the robot does when the link drops.
- **The cable as a spring.** A stiff cable or tube pulls on a small robot or a light specimen and becomes part of the measurement. Support it, slacken it, and note it.

## The sensor itself

- **Warm-up and drift.** Load cells, strain gauges and many electronics move for minutes after power-on and with temperature. Power up early; record zero before and after every trial.
- **Creep and hysteresis.** Under a held load the reading keeps moving, and loading differs from unloading. This can be the sensor and not the sample; test with a dead weight.
- **Calibration.** Check with a known weight, distance or angle at the start of the day, at more than one point.
- **Crosstalk.** A force in one direction appears in another axis. Check by loading one axis only.
- **Mounting.** A soft or loose mount adds its own bending and play to every reading. Measure the setup with nothing, or something rigid, in place of the sample.

## Light and cameras

- **Stray reflections.** Shiny surfaces give motion capture false markers, and laser or optical distance sensors misread on shiny, transparent or dark surfaces. Mask or matte the surface, change the angle, check on the real material.
- **Sunlight and other infrared.** Optical tracking and infrared sensors degrade near windows and next to each other.
- **Flicker.** Room lights and pulsed LEDs beat against the frame rate and give bands or pulsing brightness. Use steady lighting or match the exposure to the mains period.
- **Automatic settings.** Auto exposure, focus and white balance change during a trial. Fix them by hand and record them.
- **Rolling shutter and blur.** Fast motion bends or smears. Shorter exposure and more light, or a global-shutter camera.

## How to use this

- While building: ask only the two or three entries that fit the devices on the table. Do not read the list to the user.
- In the sanity check: flat tops, steps, a steady hum, spikes in step with an actuator, a zero that moved, a channel that looks too clean.
- When a result surprises: suspect the program first, then this page, then the physics ([results.md](results.md)).
