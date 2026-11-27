# Kinds of experiment

Ask two things: **what do we control, and what do we measure?** The machine is a detail. These three kinds have full templates and cover very different hardware. Others, and how to add one: [more-kinds.md](more-kinds.md).

| | 1. Motion-controlled test | 2. Moving robot | 3. Characterization |
|---|---|---|---|
| We control | Displacement, angle, speed | What the robot is told to do | The input: voltage, heat, pressure, load, light |
| We measure | Force or other response | Where it goes, and what it feels on board | What the object does |
| Typical question | How much force at this position, angle, speed? | How far, how fast, how stable, at what cost? | What is the input-output curve, limit, speed, lifetime? |
| Hard part | Many sensors at high rate; a repeatable environment | Two worlds in sync: external tracking and on-board sensors | Knowing everything done to the sample |
| Reset | Usually by the machine | Usually by the user | Often impossible; the sample remembers |
| Start mode | Primed | Easy | Easy, with a rest baseline |
| Main plot | Force against displacement or angle | Trajectory, speed, sensor against time or cycle | Output against input, loop, against cycle number |
| Template | [motion](../assets/protocol-motion.md) | [robot](../assets/protocol-robot.md) | [characterization](../assets/protocol-characterization.md) |

**Telling 1 and 3 apart:** if a machine imposes the motion, it is 1. If the object makes its own motion or is only observed, it is 3. **They often meet:** repeated loading of a sample is the machine of 1 and the sample of 3 ([characterization.md](characterization.md)). The kinds are baselines built from shared blocks, and can be combined up to a whole mission ([combine.md](combine.md)).

## Extends to

| Kind | The same rules apply to | What to add |
|---|---|---|
| 1 | Robot arm, linear stage, XY platform or gantry, rotary stage, tensile tester, CNC or 3D-printer frame, hexapod | Homing and soft limits; actual position from an encoder, since a stepper can lose steps; backlash and stiffness of the machine itself |
| 1 | Force-controlled instead of motion-controlled | Swap the roles: control force, measure displacement; add a displacement limit |
| 2 | Walking, running, climbing, crawling, swimming, wheeled, **drones**, underwater vehicles, boats, exoskeletons | Which frame each quantity is in; lost-tracking behavior; energy source; space limits |
| 2 | Outdoors, no motion capture | GPS, on-board odometry, cameras on tripods, drone video; note the accuracy |
| 3 | Actuator, motor, artificial muscle, spring, sensor calibration, battery, adhesive, fabric, food, plant | Input measured at the sample; history; surroundings |
| 3 | An object only watched: camera plus sensor, no input | Baseline, reference object in view, scale bar, long recording |

A mix takes the stricter rule of each. An actuator inside a stage: 1 for the machine, 3 for the sample. An arm on a moving base: 1 and 2.

## 1. Motion-controlled test

**Control.** Commanded motion is not actual motion. Record both. Separate the deflection of the machine and fixture from the deflection of the object: test a rigid piece once.

**Sensors.** One reader per device that only reads, stamps and stores.
- Sockets: timeouts; compare packet counts with the device's own counter; a lost connection makes the trial bad and stops the set; close cleanly between trials, since leaking connections fail after hours.
- High rate: check the achieved rate; write to disk while running; estimate gigabytes first. A block read arrives after its first sample: [high-rate.md](high-rate.md).
- Sync: [timing.md](timing.md).

**Environment.** Reset is part of the experiment. Bring it to the same state, then *measure* that it got there.

**Each trial:** reset, zero in the free state, approach to contact with a force limit, settle, move, rest, retract, zero again. An empty run without the object gives the background.

**Geometry.** Sensor axes turn with the tool. Record mounting, frames, sign and gravity; test by pushing by hand in a known direction.

## 2. Moving robot

**Two worlds.** Tracking sees the robot from outside, on its own clock and in the room frame. On-board sensors (IMU, encoders, current, force, camera) live on the robot's clock and in the body frame, and are often downloaded later.

- **Sync:** one start signal to both, then the first signal of each. If on-board data is streamed to the script, that is enough. Only when it is stored on the robot, add an event both can see: a short known motion, or a light plus an IMU tap, at the beginning and the end.
- **Frames:** measure once how the tracked body sits relative to the on-board sensors; write it down; check it by rotating the robot by hand.
- **Join by time, then by frame.** Compare one quantity both can measure (yaw rate, speed). If they disagree, fix that before anything else.

**No motion capture?** Most people have a robot on Bluetooth or WiFi and one camera from above. Best: the script records a webcam, and nothing else is needed. Only if the camera cannot be connected and the video will be measured, add a quick clap ([unsynced-camera.md](unsynced-camera.md)).

**Simple case:** one program controls the robot and the recorder. The user resets and gives one command; the robot runs a fixed number of cycles and says it is done.

- Repeatable reset for a person: marked start, jig, photo, surface preparation.
- Ends safely at the edge of the space, on lost tracking, on low battery.
- Log supply voltage and current, cycle count, firmware, surface.
- Leave out the first cycles by a rule decided beforehand.
- Repeats before new conditions.

**Drones and fast robots:** independent kill switch, geofence, net or tether, propeller guards, defined action on lost link or tracking, nobody inside, local flight rules. Tune and test hovering or standing before the experiment.

## 3. Characterization

Purely what goes in and what comes out, so **recording is the experiment**. Inputs, outputs, test machines, high-speed and witness cameras, and a hundred samples: [characterization.md](characterization.md).

- **In:** measured at the sample, not as commanded: voltage *and* current, pressure, temperature, load.
- **Out:** displacement, force, camera; thermal image if heat is involved.
- **Camera:** fixed, scale bar in the plane of motion, locked exposure and focus, known frame rate, markers if it will be measured.
- **Around:** temperature, humidity, mounting, preload.
- **History:** sample ID, batch, age, every cycle since made, rests, repairs.
- **Precondition** by a fixed rule. Rest baseline before and after. Repeat the first condition at the end.
- Several samples, order mixed across samples, mild to severe.
- Heat build-up looks like fatigue; record temperature to separate them.
- **Single shots:** dummy rehearsal, two independent recorders.
- Heat, high voltage or pressure: limits in firmware and hardware.

With a feedback loop: stop when the measurement is too old, jumps, or disagrees with the command; test on a simulated sample first; log the loop's real timing.
