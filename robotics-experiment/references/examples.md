# Worked examples

General and made up. Each shows the objective, how the hardware connects, one trial, and the outcome. Pictures: [1](../assets/example_1_motion.png), [2](../assets/example_2_robot.png), [3](../assets/example_3_characterization.png), and the variants [2b](../assets/example_2b_unsynced.png), [3b](../assets/example_3b_test_machine.png), [4](../assets/example_4_mission.png).

In all: the user reviews the script and holds a stop that works without it; the agent writes the script and reads its log; only the script touches hardware and data ([script-layer.md](script-layer.md)).

## 1. Motion-controlled test

**Objective.** How does the force depend on angle, for designs A and B?

```
user --stop, built-in limits----------------> arm or stage
user --yes--> SCRIPT --Ethernet: move-------> arm or stage --moves--> object
agent-starts-> |  <--Ethernet: position------ arm or stage
agent<--log--- |  <--Ethernet: fast blocks--- force sensor <--feels-- object
               |  <--USB: frames------------- camera       <--sees--- object
               |  --relay or digital out----> reset        --resets-> setting
               +--> data + backup
```

**One trial.** Reset and measure it; zero; start signal, all streaming; approach with a force limit; settle and check the state; move; rest, retract, zero again; check.

**Outcome.** Force against displacement and against angle, every repeat visible. The answer: how much, at which angle, how repeatable. Also how many were kept of how many tried, the setup hours per exp hour, and the result against trial order.

**Watch.** Fast sensor in blocks; the same environment every time; machine stiffness.

## 2. Moving robot

**Objective.** Which gait moves the robot farthest?

```
user --kill switch--------------------------> robot
user --yes--> SCRIPT --wireless: command----> robot board --drives--> robot
agent-starts-> |  <--wireless: done, battery- robot board
agent<--log--- |  <--after the trial--------- on-board sensors
               |  --Ethernet: start, stop---> tracking cameras <--see-- robot
               |  <--Ethernet: position------ tracking cameras
               |  <--USB: frames------------- video camera     <--sees- robot
               +--> data + backup
```

**One trial.** The user resets and says go; check robot and tracking; start recording; start the robot; N cycles until it says done; stop, save; join by time, then by frame; check. Everything is on one script, so no clap. Only if the on-board data stays on the robot: a short known motion at start and end.

**Outcome.** Path from above, and distance per cycle with every repeat. The answer: which gait, by how much, in how many repeats. Also the cross-check between tracking and the on-board sensor.

**Watch.** Two clocks and two frames; a hand reset that drifts; many conditions with one take each.

## 3. Characterization

**Objective.** How far, how fast and how often can this actuator move?

```
user --supply switch, thermal cutoff--------> power switch
user --yes--> SCRIPT --USB: input, all-off--> board --> power switch --acts on--> sample
agent-starts-> |  <--USB: state-------------- board (own time limit)
agent<--log--- |  <--live position----------- displacement sensor <--sees-- sample
               |  <--temperature, frames----- sensors and cameras <--see--- sample
               +--> data + backup, sample logbook
```

**One trial.** Sample ID, history, photo; rest baseline; start signal, input on; record input and output; input off, record the recovery; rest baseline again; update the logbook; check.

**Outcome.** Input and output against time, and peak output against cycle number. The answer: stroke, speed, and how they change with use. Also which limits were reached and what was not recorded.

**Watch.** The sample remembers; heat build-up looks like fatigue; the stop must cut the power, not only the program.

## 2b. The unusual case: the camera cannot be connected

Only when the video will be measured and the script cannot record the camera. Otherwise use example 2. A hand clap may already be enough.

**Objective.** How far does it go, and when did it really start?

```
user --kill switch--------------------------> robot
user --yes--> SCRIPT --Bluetooth, WiFi------> robot board --drives--> robot
agent-starts-> |  <--done-------------------- robot board
agent<--log--- |  --USB: start, end---------> LED box --lights--> the picture
user --record, once-------------------------> action camera <--sees-- robot and LEDs
               +--> data + backup
```

**One trial.** Camera already running; user resets and says go; LED A on and confirmed; command to the robot; A blinks dark during the run; robot done, LED B on; find A and B in the film; check.

**Outcome.** Position and speed on the script's clock, and the robot's real latency: LED A to first motion. Details: [unsynced-camera.md](unsynced-camera.md).

## 3b. Repeated load on a material

**Objective.** How does the material change when it is loaded again and again?

```
user --machine stop, its own limits---------> test machine
user --swaps samples when the script asks
user --yes--> SCRIPT --API, trigger or file-> test machine --loads--> sample
agent-starts-> |  <--force, position--------- test machine
agent<--log--- |  <--frames, trigger--------- main or high-speed camera <--sees-- sample
               |  <--frames, all session----- witness camera <--watches-- everything
               |  <--temperature, 2nd force-- extra sensors
               +--> data + backup, sample logbook
```

**One trial.** Script asks for the next sample; ID, photo, size; mounted, hands clear; zero and baseline; cycles or until it breaks; baseline, save; raw curve and picture; good or bad.

**Outcome.** Loops that change with cycles; every sample, kept or not, with the film of the odd ones. Details: [characterization.md](characterization.md).

## 4. Everything combined: robot dog with an arm

**Objective.** Can it finish the mission, and where does it fail?

```
user --wireless stop, and one without-------> robot
user --yes--> SCRIPT --WiFi: phases---------> robot dog (own balance loop) --walks--> room
agent-starts-> |  --one master at a time----> arm and gripper --handles--> object, door
agent<--log--- |  <--recorded on board------- cameras, IMU, force
               |  --same start event--------> room cameras <--see-- robot
               +--> mission record: phases, rules, time limits
```

**One mission.** Room reset by list and photo; clocks synced; phases, each with a rule and a time limit; stop, download; every phase good or bad.

**Outcome.** How far each mission came; success per phase, their product, and the whole. Details: [combine.md](combine.md).

## Using them

Start from the nearest one, cross out what is not there, and add only what the question needs. With no arm, no tracking and no heater, what is left is a camera and a script: [camera-only.md](camera-only.md).
