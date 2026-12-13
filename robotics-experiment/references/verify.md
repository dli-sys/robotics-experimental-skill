# Checking facts, preventing mistakes, verifying data

Three different things can be wrong: what the agent **says**, what the people and the script **do**, and what the data **shows**. Each has its own checks. The aim is not zero mistakes; it is that a mistake is caught while the setup still stands.

## 1. What the agent says

A language model states wrong things in the same confident voice as right ones. So every statement falls in one of four classes, and the reply shows which:

| Class | Example | How it is given |
|---|---|---|
| **Read** | "the manual for this model lists a trigger input, page 12" | with the source |
| **Measured** | "latency of the camera was 41 ms in ten starts" | with the file it came from |
| **Told** | "you said the range is 50 N" | as the user's words |
| **Believed** | "sensors of this kind usually drift when warming up" | marked as unverified, with how to check |

- A number about a device (range, rate, pin, limit, voltage) is never given from memory as if read. Look it up for the exact model, or mark it unverified. Limits and stops are always verified by the user on the device.
- Numbers about the data come from a script reading the source files, preferably raw recordings, never from the agent reading or remembering them ([script-layer.md](script-layer.md)). If only processed exports exist, record their provenance and which checks cannot be performed.
- When a later fact contradicts an earlier statement, say so plainly and correct the record.
- A literature claim comes with its link, and "I did not find this" is a valid result ([literature-preflight.md](literature-preflight.md)).

## 2. Preventing mistakes

Make the wrong action hard and the right one the default.

- **Names and keys by rule,** never typed. The script builds them from the condition and refuses to overwrite ([recording.md](recording.md)).
- **Conditions from a list,** not edited in the code. The script writes the row it used into the record.
- **Read back before acting.** Before each trial the script prints what it is about to do in one line: condition, sample, limits. For a hand step it asks, waits for a confirmation, and logs the time: "mount sample 3, then press enter".
- **Confirm delivery, not the prediction.** Check that a command was carried out: the device reports its state, the frame counter moves, or independent feedback confirms the intended input. Commanded motion alone does not prove actual motion. Keep this check separate from the response being studied: no response can be a valid finding.
- **Preflight** before the first trial: devices answering, disk space, baseline, and any required limits and stop tested. After a change or stop, use the hub's change table to repeat the affected checks ([lessons.md](lessons.md)).
- **Refuse outside the range.** Inputs beyond the approved range stop the script instead of being clipped silently.
- **Fail loudly, keep everything.** An error stops safely, says what happened, and leaves the data already written ([repeated-running.md](repeated-running.md)).
- **One change at a time,** with the protocol version raised, so a new problem has one suspect.

## 3. Verifying the data

A plot that looks right proves little. Ask the data questions whose answers are already known.

- **Known input.** A dead weight on the load cell, a ruler in the camera's view, a block of known length for the stage, a fixed resistor for the amplifier. The reading must match within the stated error, at more than one point, at the start and the end of the day.
- **Baseline.** Record an appropriate no-load or no-motion state with the sensor correctly connected; an open input can float. This helps estimate noise and offset, not every source of measurement uncertainty.
- **Two ways to the same number.** Measured position from an encoder against calibrated camera position; force from the cell against a known weight. Check that they do not share the suspected error. Agreement is evidence; disagreement needs explanation before an affected conclusion. A command is a requested value, not an independent measurement.
- **Counts and times.** Samples received against rate times duration; frames against time; packet numbers without gaps; the latency of this trial against the tested value ([rate-latency-test.md](rate-latency-test.md)).
- **Bounds and signs.** Check saturation, sign conventions and physically plausible limits against known inputs ([hardware-signals.md](hardware-signals.md)). A surprising sign or a zero response triggers investigation, not automatic rejection.
- **Recompute from raw.** Every headline number is produced again from the raw files by a script, ideally a second, simpler calculation. The two must agree within numerical tolerance. If only processed exports exist, recompute from those and state that this cannot verify the unavailable acquisition or processing steps.
- **File integrity.** The key of each file is checked against the record, and the backup against the working copy.
- **Order and repeats.** Plot the result against trial order to look for drift; one take per condition cannot establish repeatability ([results.md](results.md)).
- **The reference condition.** The same simple condition at the start and end of each day at the setup; if it moved, the day's comparisons are in doubt.

## When a check fails

Pause affected collection. Say which check failed and what it puts in doubt. Check the program, then the hardware, before interpreting the physics. Keep the data, marked; do not call it failed merely because it contradicts the prediction. Never smooth, trim or drop data to make a check pass, and never rerun silently. Resolve the fault or explicitly narrow the question to what the data can support; user approval alone is not evidence that a failed check passed.

## When the script itself was wrong

Sooner or later a script that already ran turns out to have a mistake, and the agent wrote it. Do not patch it quietly.

- Say it at once, plainly: what is wrong, since which version, and which trials it touched.
- Write an erratum file in the session: the mistake, the affected trials, and whether the raw data is still good (a wrong plot or conversion) or not (a wrong command, rate or channel).
- Keep the affected data, marked. Recompute what can be recomputed from raw; rerun only what cannot.
- The corrected script is a new version, reviewed again as a difference from the old one.
- A mistake in a limit, a stop or a guard is a safety event: everything stops, and the user checks the hardware before anything runs again.

## What stays the user's

The user approves the raw data, judges whether the result makes physical sense, and sets and tests every limit. The agent can be wrong about all three and says so.
