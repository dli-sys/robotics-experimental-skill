# Designing the setup

The setup is part of the measurement. Whatever bends, slips, shakes, warms up or pulls on the sample ends up in the data, and no script or filter takes it out afterwards. This note lists what to think about when the setup is still on paper. It is general mechanical practice, kept short; it is not a design handbook, and it says little about designing the robot or the device under test.

Use it in stage 2 as questions, two or three that fit the setup, and again when a result looks strange and the program has been ruled out.

## Stiffness and the load path

- Draw the path the force takes, from the actuator through the sample and the sensor to the frame. Everything on that path deforms. The setup should be much stiffer than the sample, about ten times as a starting aim, or its bending is counted as the sample's.
- Measure it: run the test with a rigid dummy in place of the sample. What is recorded is the setup.
- Printed plastic parts creep and soften with warmth; bolted joints settle. Use them, but check again after a day and re-tighten.

## Where the sensor sits

- In the load path, with **nothing in parallel**: no cable, tube, guide rail or second support carrying part of the force around the sensor.
- As close as possible to what is being measured. A pressure sensor at the regulator reads the regulator; a long thin tube to a soft actuator delays and smooths the pressure, so measure at the actuator.
- Loaded the way it was built for. A single-axis load cell pushed off-centre or twisted reads wrong and can be damaged; use a ball joint, a flexure or a guide to keep the load on its axis.
- Measure displacement in line with the point of interest. An offset between the measuring axis and the point turns a small tilt into a position error.
- Leave a place to hang a known weight or set a reference block, so calibration is a one-minute job ([verify.md](verify.md)).

## Position, alignment and repeatability

- The sample must go back to the same place every time. Pins, hard stops, a corner to push against or a simple jig do this; clamping by eye does not. This is often the largest hidden source of scatter.
- A robot's start pose needs the same: a printed outline or a jig on the floor.
- Give the motion a reference: a homing switch or a hard stop, used at the start of every session.
- Backlash and friction: approach a position always from the same direction; preload if possible; note the free play.
- Align the axis of motion with the axis of the force. A few degrees off costs little in magnitude but adds side load.

## Vibration and moving masses

- Keep sources away from sensors: motors, pumps, compressors, fans, valves. A separate frame or table for the source is the cheapest isolation; soft mounts or pads under it are next.
- Tubes and cables carry vibration too. Add a slack loop or clamp them to something heavy on the way.
- Every setup rings. Tap it and look at the raw signal: the ringing frequency should be well above what the experiment is looking for, or it will be mistaken for the result. Stiffer and lighter raises it.
- Anything mounted on a force sensor has mass, and accelerating it shows as force. Keep tooling light, move slowly enough, or record an empty run to subtract.
- For small signals, the table matters: a heavy one, away from doors, pumps and foot traffic.

## Heat, air and the test bed

- Keep heaters, motors and power supplies away from load cells and strain gauges, or shield them. Air drafts move small forces and temperatures; a simple cover helps.
- The environment the sample acts on must be the same every trial: a granular bed levelled and packed the same way, water at a recorded temperature, a walking surface cleaned of dust. If it cannot be reset by hand reliably, design the reset first ([exp-hour.md](exp-hour.md)).
- A container or track that is too small changes the result. Keep walls and the bottom several object sizes away, or record that they are close.

## Cables, tubes and tethers

- A stiff cable or tube is a spring attached to the sample or the robot ([hardware-signals.md](hardware-signals.md)). Use the lightest that works, support it from above, leave slack, and keep its routing the same in every trial.
- Strain relief at both ends, so a pull never reaches a connector or a sensor.

## Cameras and tracking

- Mount the camera on something that does not shake with the setup, square to the plane of motion, with a scale in that plane.
- Plain background, steady light, fixed exposure and focus. Put markers where they stay visible through the whole motion and do not change the sample's stiffness or mass noticeably.

## Actuators and mechanical safety

- Size with margin: an actuator run near its limit heats, stalls and drifts.
- Physical end stops, guards and a weak link that breaks before the sensor does. Limits in software come on top of these, not in their place ([safety.md](safety.md)).
- Room for a hand on the stop, and a clear view for the witness camera.

## Built for many trials

- Count the seconds a sample change and a reset take; over a sweep they outweigh everything else. Quick clamps, a jig, or an automatic reset pay back fast.
- Make the setup modular where the question may change: sample holder, sensor range, actuator stroke.

## Soft materials and soft robots

- The first few cycles of a soft material differ from the rest. Run a fixed number of conditioning cycles and keep them, marked. Condition at or just above the largest level the sample will see: the softening holds only up to the largest stretch reached so far, so stepping from mild to severe on one sample restarts it at each level.
- It remembers: rest time between trials, rate of loading and temperature all change the response. Fix them and record them.
- Air and fluid lines have their own volume and springiness. Tube length and diameter are conditions; a slow drop at held volume can be a leak, the material relaxing, or the air cooling; against a plugged rigid end a leak keeps falling and the other two level off.
- Samples age and differ from batch to batch. Keep a logbook per sample ([characterization.md](characterization.md)).

## Record the setup

Photos from fixed angles, key dimensions, part versions and the changes made on the setup are conditions like any other ([recording.md](recording.md)). A setup that was rebuilt between sessions is a different setup until the reference condition says otherwise.
