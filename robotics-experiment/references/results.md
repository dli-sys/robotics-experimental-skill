# Raw data, sanity check, recurring plots

Every number and plot comes from a script reading the source files, and can be traced back to them ([script-layer.md](script-layer.md)). Prefer raw recordings; if only processed exports are available, name that limitation rather than treating them as raw.

## Raw data first

- One panel per channel against its recorded time, full length, units, no filter, no cropping. Label device clocks and host receipt times. Share an axis only when the recordings already share a verified clock; alignment belongs in a separate labelled view.
- Distinguish start requests, first receipts, observed events and stop requests where available.
- For video, a strip of frames: start, middle, end, and anything odd.
- Beside it: samples, duration, measured rate, largest gap, minimum and maximum per channel.
- Show bad trials too.

## Sanity check

Report as short lines: OK, or what looks wrong and what it would mean.

**Timing** (compare with the rate and latency test; a difference is a finding)
- What interval was measured as latency, on which clock, and with what uncertainty? Is it plausible and consistent with earlier checks?
- Native rate per device: does it match what was requested? For N evenly spaced samples, check (N − 1) divided by the last-to-first sample time; inspect gaps as well. A resampled output grid is not a new measurement rate, and host receipt spacing may reflect buffering.
- Missing, repeated or backward time stamps? Dropped frames? For buffered sensors: gaps in sample or block numbers, overflow flags?
- Do independent shared events agree within tolerance after alignment? Use reference events separate from the response of interest.

**Values**
- Flat, saturated, or stepping in coarse jumps?
- Zero before and after the trial: the same, or drifting?
- Units and sign: does pushing read as pushing?
- Size: close to a back-of-the-envelope number? A 20 g mass should read about 0.2 N.
- Repeat of the same trial: similar?

**Across trials, after approving all new raw recordings**
- Plot the result against **trial order**, not only against condition. A trend suggests drift or a confound to investigate: warming, wear, a reset that does not fully reset.
- Compare early and late repeats across conditions; a common direction is evidence to investigate, not proof that noise is absent.
- Back-to-back repeats can miss slower drift. Spread repeats over the relevant timescale where the experiment allows.
- Compare variability by condition. Three repeats give an uncertain estimate of spread; distinguish independent trials or samples from readings within one trial. Plan additional repeats around the precision needed, not around obtaining a preferred answer, and do not pool unlike conditions without justification.

**Our own program**
- Feed it separately labelled synthetic data with a known answer. Does it return that answer? Never put those values into experimental recordings.
- Give the sensor something known: a known mass, a known distance, a still object.
- Channels swapped? Columns shifted? Degrees and radians, mm and m?
- Does changing a filter or window setting change the conclusion?

For a passive system returning to the same state, net supplied work over a closed cycle should be nonnegative; an ideal elastic cycle can have zero loss. Check sign conventions, timing, zero, changes in stored energy and other energy inputs before interpreting a loop as creating or dissipating energy.

## Recurring plots

Choose one to three.

| Question sounds like | Plot |
|---|---|
| What happened, when, how fast? | Value against time |
| How stiff, how much is lost, does it come back the same way? | Force against matching displacement, with loading and unloading marked; a closed loop gives net work, and gives dissipated energy only when stored energy returns to its initial value and other energy inputs are accounted for |
| Where did it go? | Trajectory: 2D with equal axes; 3D only with measured or justified reconstructed depth. Mark start, direction, units, coordinate frame and calibration |
| Does A beat B? | Both on the same axes with every repeat visible, then mean and spread |
| How much do repeats differ? | Every trial overlaid, then the spread at each condition, and the result against trial order |

Two families cover most of it. **Time series:** every angle, force and position against time on one clock. **Against a physical quantity:** force or torque against angle or distance, which shows hysteresis. Offer these without being asked; many users have not thought of plotting one channel against another.

Then say what the data can carry: one sentence on the conclusion it supports now, one on what it cannot show yet, and how much the trials vary. These kinds are a starting point, not a complete list; ask what the user's field usually plots.

Compare with the expectation recorded before running. Draw a numerical prediction only from supplied numbers or a stated model, labelled as a prediction; use a note for a qualitative expectation. An exploratory run needs no invented curve. Label processed plots with what was done to them. An ordinary single-camera trajectory is a 2D projection unless depth reconstruction is justified; do not invent its height. For torque–angle work, use the corresponding rotation in radians.

For the look of plots worth keeping, use the palette, sizes and export habits of the [scientific-figure-making sub-skill](../../scientific-figure-making/SKILL.md) (Chen Liu, figures4papers, CC BY-NC 4.0). It covers bars, lines, trends and heat maps; force-distance loops and trajectories are drawn here in the same style. Its style is for finished figures, so do not use it to prettify raw data.

A time offset between force and distance can open a false loop. Recheck latency before believing hysteresis.

## Asking for approval

After raw data: "Does this look right to you?" After the result: "Does this answer what you wanted?" Two separate questions. A yes to the first is not a yes to the second, and neither makes a failed measurement check pass. A calibrated sensor reporting zero can be valid; disagreement with the expected result is not grounds for exclusion. If only processed exports exist, identify them as such, preserve their provenance and explain which checks need the unavailable raw recordings.
