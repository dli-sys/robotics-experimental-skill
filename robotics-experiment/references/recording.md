# Recording

For a simple test, keep the original readings, video, trial label and the short plan together. For a series, use a session folder and journal so each trial can be found again.

- `data/<session>/`: the recorded files and session record. Keep original measurements unchanged; put analysis and derived files separately. Renaming is left to the script, since names carry the key.
- `backup/data/<session>/`: optional for a small test; agree a backup before long or irreplaceable runs. When enabled, the reviewed program adds recordings and verifies copies. **Neither the agent nor its analysis scripts overwrite or delete recorded files.** If the user removes data themselves, append a record of what, when and why; a hash cannot restore deleted data.

**Everything needed to interpret a trial** means trial ID, parameters, the expected result, raw data before processing, commands sent, device settings, the exact code that ran and errors. Optionally retain user-approved visible conversation, decisions, tool results and sources, with secrets redacted. People remember the result and forget the conditions.

**Record as much as possible.** Beyond what the question needs, add whatever is cheap:

- one wide video of the whole setup with sound, running through the session, besides the close-up;
- every channel a device already offers (robot joints, currents, temperatures, status flags), at its native rate;
- room temperature and humidity, supply voltage, time since power-on, trial count on this sample;
- photos of the setup, wiring, sample and settings screens before and after;
- a baseline with nothing happening, before and after;
- spoken or typed remarks with the time, including "that one looked odd".

Two limits. Extra recording must not disturb the trial: added mass, light, wiring, or a program so busy that it drops samples. Get permission before filming or recording anyone. Where a person is the subject, resolve the required approvals before collecting data. Share only the relevant, de-identified excerpts.

- Only the reviewed script writes raw data. Store it with its fingerprint, who reviewed it and when.
- Missing stays missing: no filling, no defaults, no made-up values.
- The user's description is kept in their words, apart from what was measured.
- Write ID, parameters and expectation before anything starts. A trial that failed at second one is still a trial.
- Never keep the whole trial in memory to save at the end. Stream or write bounded chunks as acquisition allows; state the flush interval and possible loss on a crash. When backup is enabled, copy closed chunks during long trials and verify them ([repeated-running.md](repeated-running.md)). A second folder on the same disk does not protect against disk failure.
- Keep bad trials and mark them bad. Never overwrite, never reuse an ID.
- Mark simulated data inside the file, so it can never pass as a measurement.
- Put parameters inside the record. A file name only needs to find the trial. Nobody renames files by hand.
- Protect finalized backup files from changes, on another drive if possible; the program still needs to add new files. Read-only files prevent accidents; they are not security.
- Visible conversation can contain private text or passwords. Ask before retaining it, redact secrets, and keep it out of public repositories.

## Closing a session

1. **Reconcile.** Count trials in every place: program log, each device, the copies, the list of done trials. Every recording has a trial and every trial has its recordings; orphans and missing ones are listed, not ignored. A cancelled trial still gets an end record.
2. **One name for everything,** the console log included.
3. **Labels by rule.** Complete, partial, bad: the rule is written before, the program applies it, the user can overrule with a reason. Labels made afterwards by reading notes are marked as such.
4. **Closing note** (the handoff note), short, for the next session, person or agent: what state the setup is in, what was done, what broke, what was changed, open questions, the next step, and which numbers were rechecked from raw files. An agent does not remember the last session; the note does.

On request, take the open question and next step into a [personal JSON profile](../../exp-profile/SKILL.md). Keep this handoff separate from trial files. Leave out measurements, paths, approvals and run state. Consult the actual journal on return.

**When the program learns or adapts during a trial,** save what it learned, and keep learning cycles apart from measured ones. Freeze the learned values for a comparison; otherwise every trial runs a different controller.

## README in every session folder

Written by the program from an append-only journal, refreshed after every trial, readable by a person who was not there. This summary may be regenerated; recorded data and earlier metadata revisions remain unchanged:

- what the session was for, and the expected result;
- the variable list: name, meaning, unit, changed / constant / recorded, and value or levels;
- one row per trial: trial ID, condition key, the changed values, good or bad and why, files, file fingerprint;
- devices, rates, calibration used, code version, protocol version with what changed and why, and anything odd that happened.

The README is for people. The same table is kept as a machine-readable file, and the README is generated from it, so the two cannot disagree.

## Two fingerprints

For a series or a setup that can hurt, use both. A simple, harmless manual observation can use a trial label and a short plan.

| | Condition key | File fingerprint |
|---|---|---|
| Made from | the full parameter record | the bytes of the data file |
| Answers | Which condition was this? | Is this the file that was recorded? |
| Same for | every repeat of a condition | only an identical file |
| Catches | wrong label, mixed-up files, a missed variable in one file | edits, damage, swapped files |

SHA-256 works for both.

- **Write the record the same way every time before hashing:** every variable present, fixed order, fixed units, fixed number format. Otherwise `0`, `0.0` and `off` become three different conditions.
- Leave trial ID, time and repeat number out of the condition key, or repeats will not match.
- Put a short piece of the key in the file name and the full key inside the file: `S03_T017_a91f3c2e.csv`. The first 8 characters are enough to notice a mismatch; compare the full key when it matters.
- When loading data, recompute and compare before plotting. A mismatch is reported, not repaired silently.
- A key cannot be read backwards. Without the parameter record it means nothing, so keep them together.

**A fingerprint can detect a change only against a trusted earlier record.** It cannot verify the original label. If the switch was off while the record says on, the key is perfect and wrong. So read conditions back from the hardware where possible (motor current, filter setting, joint angle, temperature) and store *declared* next to *measured*. Investigate disagreements against the agreed tolerances. Keep the record and distinguish a failed input from an unexpected response.
