# Kind template 3: characterization

Give an object an input and record what it does, or only watch it. Actuator, material, sensor, mechanism, with camera and sensors.
Goes on top of `protocol-base.md`. Delete what does not apply.

**T4 Start mode:** primed, with a rest baseline. **T3 Reset:** recovery or cooling by rule; what cannot be reset is recorded as history.

**T1 One trial**
1. Write ID, parameters, sample ID and its history so far.
2. Photo of sample and mounting.
3. Rest baseline: all channels, nothing applied.
4. Start signal, apply the input.
5. Record input and output at the sample.
6. Input off. Keep recording the recovery.
7. Rest baseline again.
8. Check, mark good or bad, add to the sample logbook.

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| C1 | Input recorded as | measured at the sample, not commanded; or "observed only" | | ask |
| C2 | Sample ID, batch, age, every cycle since made | logbook | | ask |
| C3 | Preconditioning | fixed rule, reported | | ask |
| C4 | Recovered when | a measured condition, not only a time | | ask |
| C5 | Samples per condition | 3, order mixed across samples | | ask |
| C6 | First condition repeated at the end | yes | | free |
| C7 | Surroundings | temperature, humidity | | free |
| C14 | Camera | fixed, scale bar in the plane of motion, locked exposure and focus | | free |
| C15 | Reference object or channel that should not change | one in every recording | | free |
| C8 | Severe tests | last | | ask |
| C9 | Single shot | dummy rehearsal, two recorders | | ask |
| C10 | Limits in firmware and hardware for heat, voltage, pressure | (required if used) | | locked |
| C16 | Main output, and an independent one that could disagree | (required) | | ask |
| C17 | Witness camera on the whole session | yes | | free |
| C18 | Reference piece | at the start, every 10 samples, at the end | | free |

**When a machine applies the load (tester, stage), also** rules A1, A3 to A8, A11 and A12 of `protocol-motion.md`, and

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| C19 | Connection level | A API, B trigger and DAQ, C method file and export, D script leads the person | | free |
| C20 | One sample cycled, or new samples | say which; never mixed in one average | | ask |
| C21 | Sample swap | led by the script: ID, photo, size, force near zero, hands clear | | ask |
| C22 | Length measured on the sample, not the machine | yes, or machine stretch measured and subtracted | | ask |
| C23 | End of a test | distance, force, cycles, loss of stiffness or break; break at the grip is not a result | | ask |
| C24 | Limits and guards of the machine | stay on; set by you | | locked |

**With a high-speed camera, also**

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| C25 | Trigger, time before and after | (required), rehearsed on a dummy | | ask |
| C26 | Frame pulse recorded in the fastest sensor | if the camera has one | | free |
| C27 | Recording rate and playback rate | both written down | | ask |

**With a feedback loop, also**

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| C11 | Stop when the measurement is older than | (required) | | ask to raise |
| C12 | Stop when it jumps more than | (required) | | ask to raise |
| C13 | Controller tested on a simulated sample | before every new version | | ask |
