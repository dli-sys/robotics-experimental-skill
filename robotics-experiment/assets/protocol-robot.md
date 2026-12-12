# Kind template 2: moving robot

A robot moves; external tracking and on-board sensors are recorded in sync. Walking, running, crawling, swimming, wheeled, drones.
Goes on top of `protocol-base.md`. Delete what does not apply.

**T4 Start mode:** easy. **T3 Reset:** by the user.

**T1 One trial**
1. The user resets the robot and the surface, then gives one command with all parameters.
2. The program writes ID and parameters, and checks tracking, on-board logging and the robot.
3. Start recording on both systems. If onset matters or a marker must precede motion, use a primed start.
4. Capture a shared event when B3 requires it. Log each start command and the observed motion separately.
5. The robot runs a fixed number of cycles, distance or time, and reports done.
6. Capture a second marker if checking drift. Stop and preserve all logs.
7. Show raw data and quality checks. After approval, compare supported times in the same coordinate frame.
8. The user resets.

| ID | Rule | Default | Yours | Change |
|---|---|---|---|---|
| B1 | External tracking: system, rate, bodies or markers | (required, or "none") | | ask |
| B2 | On-board sensors, rate, where stored | (required, or "none") | | ask |
| B3 | How close must the streams be? | verify timing under load. Use a shared event per trial if offset or drift varies beyond tolerance | | ask |
| B4 | Body frame to tracked body | measured once, checked by hand | | ask |
| B5 | Cross-check quantity | one that both measure | | free |
| B6 | Length of a trial | cycles, distance or time (after the pilot) | | ask |
| B7 | Part left out at the start | decided before the campaign | | ask |
| B8 | Start position and surface preparation | marked, photo, same tool, who did it | | ask |
| B9 | Edge of the space, lost tracking, low battery | trial ends safely | | locked |
| B10 | No "done" from the robot | stop after the time cap, bad trial | | ask |
| B11 | Also recorded | supply voltage and current, cycle count, firmware, surface | | free |
| B12 | Hand steps after a trial | none; automate export and naming first | | free |
| B14 | What the video is for | witness, or measured | | ask |
| B15 | Unsynced device that must be measured | record markers both can see at start and end, then check residuals | | free |
| B16 | If an LED box is used: start only after it confirms | yes | | ask |
| B13 | Drone or fast robot: kill switch, barrier, lost-link action | (required) | | locked |
