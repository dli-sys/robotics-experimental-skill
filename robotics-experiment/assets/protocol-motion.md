# Kind template 1: motion-controlled test

Control displacement or angle, measure force or response. Arm, linear stage, XY platform, rotary stage, tensile tester.
Goes on top of `protocol-base.md`. Delete what does not apply.

**T4 Start mode:** primed. **T3 Reset:** by the machine, then measured.

**T1 One trial**
1. Write ID and parameters.
2. Roll call: every sensor is delivering; machine homed; position right.
3. Reset the environment or sample. Measure that it worked.
4. Zero in the free state.
5. Start signal; all sensors streaming.
6. Approach until contact, with a force limit.
7. Settle.
8. Confirm the effect is really on (if something is switched).
9. Move: path, distance or angle, speed, direction, orientation, number of cycles.
10. Rest, retract, zero again.
11. Stop, save, check, mark good or bad. Return to start.

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| A1 | Controlled quantity | displacement or angle; commanded **and** actual recorded | | ask |
| A2 | Readers | one per device; reading never waits for plotting | | free |
| A3 | Connection lost | bad trial, stop the set | | ask |
| A4 | Achieved rate | checked against requested, within 5% | | ask |
| A5 | Contact force limit and maximum force | (required) | | ask to raise |
| A6 | Travel, angle and speed limits; homing | (required) | | ask to raise |
| A7 | Difference between the two zeros allowed | (required after the pilot) | | ask |
| A8 | Reset accepted when | (required after the pilot) | | ask |
| A9 | Run without the object, and with a rigid object | once per setup | | free |
| A10 | Mounting, frames, sign, gravity | recorded; tested by pushing by hand | | ask |
| A11 | Built-in limits of the machine | set by you on the machine | | locked |
| A12 | First motion | free space, slow, without the part | | locked |
| A14 | Buffered data | every block carries sample number, block number, rate, status and host time | | ask |
| A15 | Fast stream | full data written at the source, native rate; only a summary is sent | | ask |
| A16 | Overflow or missing block | bad trial | | ask |
| A13 | Force-controlled version | swap roles; displacement limit required | | ask |
