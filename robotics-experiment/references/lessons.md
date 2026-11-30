# What real campaigns taught

General lessons from several campaigns of a few hundred trials each. Figures are rounded and anonymous.

## Rules

1. **One question, one small balanced matrix** that can be finished in days.
2. **Three time scales, three owners.** The program owns milliseconds to one trial. The agent owns a set of trials: start, watch, diagnose, report. The user owns hardware changes, the next set, and what it means.
3. **A trial ends by itself:** a fixed number of cycles or distance, and a time cap.
4. **Simulate, then preflight, then move.** Refuse to start without live data, a reply from the device and the right starting pose.
5. **Every trial starts from the same state.** Reset, zero before and after, settle.
6. **Guard the effect, not the command.** "On" was sent is not "on" happened.
7. **One bundle per trial, one shared name,** saved even when the trial fails. Raw files never change.
8. **Checkpoint, stop on failure, resume.** A fault costs one trial, not the set.
9. **Improve the protocol early, then freeze it.**
10. **Analyze the same day; the user decides.**

## What improves when these are followed

- Bench hours per exp hour fall as the protocol settles, in one case from about 5 to about 2.
- Completed trials per day about double once the trial is standard.
- Shortening the trial helps, but only where the pilot shows that the shorter one still reaches the state being measured. A value still creeping at the end means the trial measures the approach, not the state. Say which window is used.
- Failed attempts nearly vanish on a stable setup. After that the trial itself is the limit: time each phase and shorten the longest one that is not data ([exp-hour.md](exp-hour.md)).

## What goes wrong

1. **Failures come with change.** Nearly all failed attempts happen in the first pass after something new: a part, a mode, a power source, a sample. Preflight and run one full trial after any change. Plan the first day as slow.
2. **Guards give false alarms** when their baseline is wrong. Test each guard on a good trial and on a bad one.
3. **Links fail:** wireless, sockets, a recorder pointed at a folder that does not exist.
4. **The setup fails, not the software:** a speed setting left low, a fixture that shifted, wires shaken loose, power cut by an earlier stop. **An unplanned stop is a change too:** preflight again after every emergency or safe stop.
5. **Volume is not evidence.** Hundreds of trials with one per condition.
6. **Blocks by day.** Conditions run on different days with a different setting look like an effect.
7. **Conditions not written down,** or written down wrongly.
8. **Data lost:** kept in memory, partial files deleted, code outside version control.
9. **Nothing protects below the program.**
10. **The agent overreaches or is wrong.** It tests only in simulation, moves hardware only after a yes, and headline numbers are recomputed from raw files.

## A cheap habit: the daily reference

Run the same simple condition at the start and end of every day at the setup and after every hardware change. It shows drift, catches a silent change within minutes, and makes days comparable.
