---
name: exp-sweep
description: Stage 5 of the robotics-experiment skill, opened from it and not an entry point. A reviewed script works through a list of trials the user approved (repeats, a parameter sweep, an endurance or overnight run on real hardware), behind device limits and a kill switch, with data that survives a crash. Use after robotics-experiment is loaded, once one trial has been run and checked. Not for simulation sweeps, ML training or software benchmarks.
---

# Sweep: repeated running

Part of the `robotics-experiment` skill set by Dongting Li (CC BY-NC 4.0, https://github.com/dli-sys/robotics-experiential-skill). If the hub's rules are not in front of you now, read [../robotics-experiment/SKILL.md](../robotics-experiment/SKILL.md). If it is missing, keep two things: the agent never produces data or talks to hardware itself, and the user keeps a stop that works without the program.

**You are here when** one trial and any needed checks of the planned range have run on this setup, the user approved the raw data, confirmed the result addresses the question and agreed to freeze the plan. Repeats at one fixed condition do not require an invented range. If no trial has been run and checked, go to [exp-build](../exp-build/SKILL.md) or [exp-test](../exp-test/SKILL.md) first. This stage is **not** agent YOLO: the script follows an approved list and nothing is decided on the way. If the next command is not on an approved list (the agent chooses, or an optimizer does), that is [exp-yolo](../exp-yolo/SKILL.md).

Offer it after the pilot and any needed range checks, so the user no longer types and renames each run. Whether they may step away is a separate question, settled by the gate below. Compare costs when their times are known, with hands-on time counted separately ([inspire.md](../robotics-experiment/references/inspire.md)). If by hand is cheaper for this many trials, say so.

## Repeats done by hand

If the user pushes each run by hand and the script only records, nothing runs on, so the gate below does not apply. The same holds when the script moves the hardware but waits for the user to start every single trial: that is one trial at a time, with the stop and limits already settled. The script still counts, and after the third trial it says so and waits for a look. The list, the mixed order, the bad-trial rule, the look after the first three and the journal still do.

## The gate

Anything that moves, heats or stores energy passes the gate before it runs on. Read [yolo.md](../robotics-experiment/references/yolo.md) now and go through its items as a numbered checklist, one device per reply. The user does and confirms each; the agent does not tick for them. If one is missing, explain it and stop automatic cycling. Only offer a supervised single trial if its own safety requirements are met.

Whether they must stay at the switch, stay nearby or may leave is decided by the hazard table in [safety.md](../robotics-experiment/references/safety.md) and the hub's rule on running with nobody there, never by how well it has gone so far.

## The list

Show the proposed run in one sentence. For example, “The logger will name and save 20 recordings at each of three depths, 60 in total. You still make each press and reset. It pauses after three for us to check the recordings.” Verify whether the count is per condition or total. Agree on the exact list, order, time cap, resets, exclusions and stop conditions before starting. Ask for a separate yes covering that list. Automate only the agreed steps. Never treat a request to save time as permission to leave the room.

- Check the list for anything that changes together with what is compared: the day, the operator, the batch, a filter or gain setting. Say so before anything else; a confound cannot be analysed away.
- Mix the order where the physics allows, from a list written before the run.
- The script pauses after the first three trials, or at the end of a shorter list. Show every raw channel and the sanity check. Wait for raw approval and confirmation to continue. At the end, show the full set including failures and counts. Get raw approval for the new data before combined plots or conclusions.
- The rule for an invalid measurement (a slip, a dropout, saturation) is written before the run, not after the low ones are seen. A valid null or unexpected result is kept. Decide what counts as an independent repeat; many samples from one run do not become many trials.
- After a fault, size the recovery to what happened, using the table in the hub: a bumped data cable in a harmless setup is checked, noted and resumed; anything that moved or heated wrongly stops everything until a person has looked.

## Keep partial recordings

Never keep a trial in memory to save at the end: one error loses all of it. Write every sample to a file as it arrives, or close a piece every few minutes and copy it to the backup, or both. Watch disk, memory and silence, with a warning and a safe stop. Catch every error, make things safe, close the files, say what happened. Keep interrupted recordings and mark them partial. After a person has resolved the cause, check the journal and repeat any necessary checks. Require fresh approval to resume. Give an agreed retry a new ID linked to the old one. Read [repeated-running.md](../robotics-experiment/references/repeated-running.md) before writing the runner.

## Done when

The list is finished or stopped, every trial has a journal line, the raw data has been shown again, and the user knows what comes next.

**Next:** [exp-analyze](../exp-analyze/SKILL.md) with the whole set, and then close the session as the hub says.
