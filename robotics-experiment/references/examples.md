# Worked examples

General and made up. Each shows the objective, how the hardware connects, one trial, and the outcome. Pictures: [1](../assets/example_1_motion.png), [2](../assets/example_2_robot.png), [3](../assets/example_3_characterization.png), and the variants [2b](../assets/example_2b_unsynced.png), [3b](../assets/example_3b_test_machine.png), [4](../assets/example_4_mission.png).

In all: the user reviews the script and, when anything can hurt, holds a tested stop that works without it. The agent writes the script and reads its log; only the script touches hardware and data ([script-layer.md](script-layer.md)). An agent start in a diagram is allowed only when the hub's start conditions are met; otherwise the user runs it.

## 0. Start here: an Arduino sensor and a webcam

**User** — My Arduino prints sensor readings. I have a webcam and want to record a test, but I don’t know where to start.

**First reply** — What would you like to learn? What change do you expect? What does the sensor measure? It’s fine to be unsure. Send a few lines it already printed. We can keep the board code as it is and start with one short recording. We’ll check the timing and look at all the raw readings and video together before plotting the result.

**User** — I press a soft silicone finger by hand against a force sensor. I think it pushes back less on the way out.

**Next reply** — Let’s compare force on the way in and out **at the same depth**. How can we tell how far the finger moved? If you have a ruler, we could film it beside a mark on the moving part, both in the same plane.

**Agree on one press.** Check what could hurt before planning any action. For a harmless hand press, keep it small. Start at rest, press and release once, and finish at rest. Agree where to stop. A logger can save every original line from the same serial port, add receipt times separately and name the video to match. Check whether opening the port resets the board. Close the serial monitor if it holds the port. Offer to walk the user through running the reviewed logger. On the connected computer, the agent may start it with permission under the [start conditions](safety.md#who-may-start-it).

**Decide what the camera is for.** A matching trial name works if the video only shows what happened. Measuring depth from frames takes more. Check the scale and viewing angle. Match the recordings with an event both detect, such as a visible tap on the unloaded force sensor if appropriate. Check again near the end. Will the finger move too far in the remaining timing uncertainty to compare depths?

**Pause at the raw recording.** Show the full unfiltered trace, original video and a strip of frames. Check units, zero, sample and frame rates, missing readings, timing and whether the logger read a known value correctly. Ask “Does this recording look right?” and wait.

**User** — Yes. But my hand hid the ruler on the way back.

**Next reply** — We can see when the force changed, but we can’t tell whether it was lower at the same depth. Let’s keep this recording and move the ruler to the visible side in the same plane. Can we try that one change?

**After reviewing the new recording**, if the user approves it and the depth and timing checks pass, show force against measured depth. Mark the direction of travel and compare at a depth observed on both passes. Ask whether this answers the question. A loop by itself cannot tell us whether the material dissipated energy.

**Make repeating easier.** If they want “20 presses at three depths”, check whether they mean 20 total or 20 at each depth. Agree on the list, reset and stops. Automate file naming, logging and counting. The person still makes each press. Pause after three repeats to check the new recordings together.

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

**Outcome.** Force against displacement and against angle, every repeat visible. The answer: how much, at which angle, how repeatable. Also how many were kept of how many tried, the bench hours per exp hour, and the result against trial order.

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

**One trial.** The user resets and says go; check robot and tracking; start recording; start the robot; N cycles until it says done; stop, save; show native recordings, then align copies using verified timestamps or events. One script coordinates commands but does not eliminate device latency or clock drift. When clocks are not already mapped, use a shared observable event, preferably at start and end, and report the remaining timing error. Match frames by their timestamps, not merely by frame number.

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

**Outcome.** Position and speed on the mapped clock, with mapping uncertainty. LED A to first motion is the observed interval from that marker; it is not automatically command-to-motion latency. To estimate the latter, record the command time too and account for the LED's physical delay and video resolution. Details: [unsynced-camera.md](unsynced-camera.md).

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

**Outcome.** How far each mission came, observed success per phase, and completed missions out of those attempted. Do not multiply marginal phase success rates unless independence is justified; sequential success can instead be expressed using conditional rates for missions that reached each phase. Details: [combine.md](combine.md).

## Using them

Start from the nearest one, cross out what is not there, and add only what the question needs. With no arm, no tracking and no heater, what is left is a camera and a script: [camera-only.md](camera-only.md).
