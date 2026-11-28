# Raw data, sanity check, recurring plots

Every number and plot comes from a script reading raw files, and can be traced back to them ([script-layer.md](script-layer.md)).

## Raw data first

- One panel per channel against time, shared time axis, full length, units, no filter, no cropping.
- Mark start signal, each first signal, and stop.
- For video, a strip of frames: start, middle, end, and anything odd.
- Beside it: samples, duration, measured rate, largest gap, minimum and maximum per channel.
- Show bad trials too.

## Sanity check

Report as short lines: OK, or what looks wrong and what it would mean.

**Timing** (compare with the rate and latency test; a difference is a finding)
- Latency of each device: positive, plausible, similar between trials?
- Synced rate: is it what was asked? Does samples ÷ duration agree with it?
- Missing, repeated or backward time stamps? Dropped frames? For buffered sensors: gaps in sample or block numbers, overflow flags?
- A known event (tap, LED, first motion) at the same time in all channels after alignment?

**Values**
- Flat, saturated, or stepping in coarse jumps?
- Zero before and after the trial: the same, or drifting?
- Units and sign: does pushing read as pushing?
- Size: close to a back-of-the-envelope number? A 20 g mass should read about 0.2 N.
- Repeat of the same trial: similar?

**Across trials**
- Plot the result against **trial order**, not only against condition. A slope is drift: warming, wear, a reset that does not fully reset.
- Compare the first repeat with the last, over all conditions. If most go the same way, it is not noise.
- Repeats done back to back hide drift and make the spread look small. Repeats spread over time show it.
- Compare the spread of each condition. If one is several times noisier, it needs more repeats.

**Our own program**
- Feed it made-up data with a known answer. Does it return that answer?
- Give the sensor something known: a known mass, a known distance, a still object.
- Channels swapped? Columns shifted? Degrees and radians, mm and m?
- Does changing a filter or window setting change the conclusion?

A loading and unloading loop of a passive object should lose energy. If it appears to create energy, suspect sign, timing or zero before announcing a discovery.

## Recurring plots

Choose one to three.

| Question sounds like | Plot |
|---|---|
| What happened, when, how fast? | Value against time |
| How stiff, how much is lost, does it come back the same way? | Force against distance, with loading and unloading marked; the loop area is energy lost per cycle |
| Where did it go? | Trajectory: 2D with equal axes, 3D if height matters; mark start and direction |
| Does A beat B? | Both on the same axes with every repeat visible, then mean and spread |
| How much do repeats differ? | Every trial overlaid, then the spread at each condition, and the result against trial order |

Two families cover most of it. **Time series:** every angle, force and position against time on one clock. **Against a physical quantity:** force or torque against angle or distance, which shows hysteresis. Offer these without being asked; many users have not thought of plotting one channel against another.

Then say what the data can carry: one sentence on the conclusion it supports now, one on what it cannot show yet, and how much the trials vary. These kinds are a starting point, not a complete list; ask what the user's field usually plots.

Draw the expected result lightly behind the measured one. Label processed plots with what was done to them.

For the look of plots worth keeping, use the palette, sizes and export habits of the [scientific-figure-making sub-skill](../../scientific-figure-making/SKILL.md) (Chen Liu, figures4papers, CC BY-NC 4.0). It covers bars, lines, trends and heat maps; force-distance loops and trajectories are drawn here in the same style. Its style is for finished figures, so do not use it to prettify raw data.

Force against distance is the plot that timing errors damage most: a delay between the two channels opens a false loop. Recheck latency before believing hysteresis.

## Asking for approval

After raw data: "Does this look right to you?" After the result: "Does this answer what you wanted?" Two separate questions. A yes to the first is not a yes to the second.
