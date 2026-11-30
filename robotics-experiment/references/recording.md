# Recording

Two folders.

- `data/<session>/`: the working copy. The user may open, edit and delete. Renaming is left to the script, since names carry the key.
- `backup/data/<session>/`: optional. Nobody touches it, neither the user nor the agent, except to add new recordings. When it is used, it records everything. **The agent never deletes or changes anything in either folder.** If the user wants data removed from the backup, they do it themselves by hand, and the removal is written in the folder README: what, when, why.

**Everything** means trial ID, parameters, the expected result, raw data before processing, commands sent, device settings, the exact code that ran, errors, the user's prompts and the agent's context. People remember the result and forget the conditions.

**Record as much as possible.** Beyond what the question needs, add whatever is cheap:

- one wide video of the whole setup with sound, running through the session, besides the close-up;
- every channel a device already offers (robot joints, currents, temperatures, status flags), at its native rate;
- room temperature and humidity, supply voltage, time since power-on, trial count on this sample;
- photos of the setup, wiring, sample and settings screens before and after;
- a baseline with nothing happening, before and after;
- spoken or typed remarks with the time, including "that one looked odd".

Two limits. Extra recording must not disturb the trial: added mass, light, wiring, or a program so busy that it drops samples. And tell people who may be filmed or heard, and get their agreement before recording sound.

- Only the reviewed script writes raw data. Store it with its fingerprint, who reviewed it and when.
- Missing stays missing: no filling, no defaults, no made-up values.
- The user's description is kept in their words, apart from what was measured.
- Write ID, parameters and expectation before anything starts. A trial that failed at second one is still a trial.
- Never keep the data in memory to save at the end. Append it to the raw file as it arrives, and write the backup while the trial runs, so a crash loses seconds and not the trial ([repeated-running.md](repeated-running.md)).
- Keep bad trials and mark them bad. Never overwrite, never reuse an ID.
- Mark simulated data inside the file, so it can never pass as a measurement.
- Put parameters inside the record. A file name only needs to find the trial. Nobody renames files by hand.
- Make the backup read-only, on another drive if possible. Read-only prevents accidents; it is not security.
- Prompts and agent context can contain private text or passwords. Ask before turning that recording on and keep it out of public repositories.

## Closing a session

1. **Reconcile.** Count trials in every place: program log, each device, the copies, the list of done trials. Every recording has a trial and every trial has its recordings; orphans and missing ones are listed, not ignored. A cancelled trial still gets an end record.
2. **One name for everything,** the console log included.
3. **Labels by rule.** Complete, partial, bad: the rule is written before, the program applies it, the user can overrule with a reason. Labels made afterwards by reading notes are marked as such.
4. **Closing note** (the handoff note), short, for the next session, person or agent: what state the setup is in, what was done, what broke, what was changed, open questions, the next step, and which numbers were rechecked from raw files. An agent does not remember the last session; the note does.

**When the program learns or adapts during a trial,** save what it learned, and keep learning cycles apart from measured ones. Freeze the learned values for a comparison; otherwise every trial runs a different controller.

## README in every session folder

Written by the program, updated after every trial, readable by a person who was not there:

- what the session was for, and the expected result;
- the variable list: name, meaning, unit, changed / constant / recorded, and value or levels;
- one row per trial: trial ID, condition key, the changed values, good or bad and why, files, file fingerprint;
- devices, rates, calibration used, code version, protocol version with what changed and why, and anything odd that happened.

The README is for people. The same table is kept as a machine-readable file, and the README is generated from it, so the two cannot disagree.

## Two fingerprints

They answer different questions. Use both.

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

**A fingerprint proves the label was not changed. It does not prove the label was true.** If the switch was off while the record says on, the key is perfect and wrong. So read conditions back from the hardware where possible (motor current, filter setting, joint angle, temperature) and store *declared* next to *measured*. Disagreement makes the trial bad.
