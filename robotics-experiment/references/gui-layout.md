# A window for the experiment: layout only

Some people think better with buttons than with a command line. A window is optional and is built for the setup at hand, small and disposable. This page gives the layout and the rules, not a program.

## Six zones, always in the same place

```
+--------------------------------------------------------------+
| 1 STATE   what is happening, trial, protocol version   [STOP]|
+--------------------------------------------------------------+
| 2 HEALTH  each device: rate, last sample | saving | limits   |
+-------------------------------------+------------------------+
| 3 SEE                               | 4 DO                   |
|   the one live number, large        |   what this machine    |
|   its curve, with the limit line    |   can do               |
|   picture                           +------------------------+
|                                     | 5 TRIAL                |
|                                     |   name, values, run    |
|                                     |   good, bad            |
+-------------------------------------+------------------------+
| 6 LOG     every trial: values, result, key, good or bad, why |
+--------------------------------------------------------------+
```

Only SEE and DO change:

| | SEE | DO | TRIAL |
|---|---|---|---|
| **Camera only** | live picture | record, pause, end | start trial, good, bad |
| **Motion-controlled** (arm, stage, XY) | load cell large, force against time, force against distance, position, camera | joystick or arrows, Z, step, speed, frame, home, start position, zero force | run one, good, bad, cycle (locked) |
| **Moving robot** | path from above, speed, one on-board sensor, battery | command line, start, safe stop, lost-link state | reset done, run N cycles, good, bad |
| **Characterization** | input and output together, loop, temperature, picture | input sliders with limits, ramp, off, rest timer | sample ID, cycle count, run, good, bad |
| **Anything else** | the number that answers the question | the fewest controls that work | run, good, bad |

## Example: arm with a joystick and a load cell

```
| JOG     trial T012 ready | protocol v3              [ STOP  Space ] |
| o Arm 125 Hz  o Load cell 1000 Hz  o Camera 29.8  o Saving  o Limits|
| Load cell          6.42 N     | Move the arm   hold to move          |
|   ---- stop at 10 N ----      |        +Y          Z  Step  Speed    |
|      ____/\                   |    -X  (O)  +X     |  Frame Turn     |
|  ___/      \___               |        -Y          |  Home Start Zero|
| Force-distance | camera       | Trial  press  depth=2mm  2 of 3      |
|   loop         |              | [RUN ONE] [GOOD] [BAD] [CYCLE locked]|
| T011 press depth=2mm  7.6 N  good | T009 bad  dropped 40 samples     |
```

## Rules for any window

1. **State in words and color,** large: READY, OPENING, JOG, RECORDING, PAUSED, STOPPED. Never color alone.
2. **STOP is always visible, top right, and one key.** It is not an emergency stop: the real one is a physical switch, and the window says so once at the start.
3. **Only what makes sense now is enabled.** Buttons that cannot be used are grey.
4. **The window shows what the device reports,** not what was asked. A number without fresh data turns grey and shows its age.
5. **Slow work never freezes it.** Drawing is slower than recording and never holds it up.
6. **Window and agent use the same commands and the same log.** Either can start a trial; both see it.
7. **Closing the window is not ending the recording** unless the user says so.
8. **The values typed are the parameters saved.** Nothing important lives only on screen.

## Extra rules when it moves something

- **Hold to move.** Letting go, losing the window, losing the link or a stale sensor stops it. No click-and-it-keeps-going.
- **Locked until armed:** built-in limits confirmed by the user, the stop tested, the rate and latency test passed.
- **Slow by default.** Raising the speed limit is a separate action. Small steps near contact.
- **The load cell guards the joystick, as a help and not as protection:** motion toward the object stops at the limit, after the reading and stopping delay, so the approach is kept slow and a mechanical stop stays in the path; moving away stays possible.
- **One master.** Joystick, program and agent never command at the same time. The state bar says who has it. During a trial the joystick is off.
- **Home and start moves** show the path or height first, are slow, and need holding too.
- **The agent does not jog.** It may run an agreed trial after a yes.
- **CYCLE (repeated running) is grey** until the gate in [yolo.md](yolo.md) has been passed.

## Building one

Ask which number they watch, which two or three things they adjust, and what they do most often. Draw the layout first and get a yes. Build it against a pretend device, press every button, then connect one real sensor, and only then anything that moves. Keep recording in a separate process, so a crashed window loses nothing.
