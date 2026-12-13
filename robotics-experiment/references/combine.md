# Building blocks, and combining experiments

The kinds are baselines. Any experiment is put together from the same blocks:

| Block | Choices |
|---|---|
| **Drive** | nothing, hand, stage, arm, robot, heater, pump, tester |
| **Feel** | force, current, temperature, pressure, on-board sensors |
| **See** | webcam, tracking, action camera, high-speed, thermal |
| **Witness** | one wide view when useful and permitted |
| **Clap** | a shared event to check relative timing. Omit in trials only when measured error stays within tolerance |
| **Reset** | machine, person, none |
| **Stop** | switch, built-in limits, firmware time limit, self-stop on lost link |
| **Script** | one, reviewed; talks to all of the above |
| **Record** | data, backup, README, keys |

Pick one or more of each. If a row is empty, say so on purpose.

## Combinations that often come up

| Combination | Made of |
|---|---|
| Repeated loading of a material | 1 (machine) + 3 (sample) + 9 (endurance) |
| Actuator inside a robot | 3 alone first, then 2 |
| Gripper on an arm | 3 (finger) + 1 (push) + 4 (pick tasks) |
| Robot on changing ground | 1 (ground strength) + 2 (robot) |
| Exoskeleton | 3 (actuator) + 5 (control) + 7 (person) |
| Robot dog with an arm crossing a room | 2 + 4 + 5 + 6, below |

## A whole mission

*A robot dog with an arm walks through a room, finds an object, grasps it, pushes a door, comes back.*

Do not test it as one thing first. Climb a ladder, and go up only when the step below is boring:

1. **Blocks.** Walking alone (2). Arm force at fixed base (1). Gripper on objects (3, 4). Cameras against known positions (6). Each with its own protocol.
2. **Pairs.** Arm moves while standing: does the body sway? Walk while carrying. See while walking.
3. **Handoffs.** The moments between phases: arrived to reaching, grasped to walking. Most failures live here.
4. **Whole mission, slow,** with a person at the stop.
5. **Repeats,** then harder rooms.

**Why not start with the whole:** assuming independent phase outcomes, five phases that each work 9 times in 10 finish together about 6 times in 10, and a failed mission says little about why. At 99% each it is 95%.

### One mission, one record

- **Mission ID, then phase IDs:** `M012`, `M012.3`. Each phase has a kind, a start, an end, a rule for success and a time limit. A phase ends by its rule, not by feeling.
- **One script runs the mission.** It starts phases and logs every event. Controllers on the robot keep their own loops; only one of them commands a part at a time, and the log says which.
- **Many clocks:** robot computer, arm, cameras, laptop. Synchronize the computers over the network before starting, measure the difference at the start and the end, and add an event several of them see.
- **The robot leaves the picture.** Record on board and download; several room cameras, with shared timing marks where needed, and a printed marker in every view; say which camera covers which phase.
- **Frames:** room, body, arm base, tool, camera. Draw them once. Most mysterious errors are a frame.
- **Record on board at native rate,** send only a summary while it moves.

### Safety is the strictest of all blocks, and more

Moving base plus arm: it can fall on what it holds, hit while turning, pull a cable. Reach is the room. Batteries, pinch points, stairs, glass, people who walk in. Wireless stop **and** a stop that works when wireless is gone; a tested action for lost link in **every** phase, since freezing while walking is falling. Arm folded while walking unless that is the test. First missions tethered or over soft ground.

### Outcome

- How far each mission came, phase by phase, as a bar per mission.
- Success per phase with numbers of tries, and measured whole-mission success. Multiply conditional rates given completion of earlier phases, or label a product of standalone rates as an independence estimate. Compare each phase tested alone with the same phase inside the mission, with counts; a phase that does worse inside the mission points to its handoff or its start state. A worse whole can also come from battery, heat or chance.
- Time per phase; energy; number of human touches.
- For every failure: phase, what was seen, what was recorded, film.
- The block tests beside it, so a failure can be traced: was it weaker than alone?

### When it fails

Go back down one step, to the smallest block that shows it. Fix there, confirm there, come up again. Do not tune the mission on the mission.
