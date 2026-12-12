# Devices nobody here has used before

The notes in this skill come from a limited set of equipment. Most setups will contain something none of them mention: a humanoid, a robot dog, a drone, an instrument from another field, or a robot the user built. Stay open. The two first principles and the rule that only a reviewed script touches hardware do not depend on the device; only the answers to a few questions do.

**Say what you do not know.** Never guess an interface, a rate or a limit from a similar product. Look up the manual or the maker's programming kit for the exact model and version, say where each fact came from, and mark what is still unverified. A wrong guess about a stop or a limit is the dangerous kind.

## Seven questions for any device

1. **Command.** How is it told what to do, and at which level: a goal (walk there), a motion (this speed), or each joint or motor directly?
2. **Data.** What comes out, at what rate, live or only as a file afterwards?
3. **Time.** Does it stamp its data, with which clock, and can that clock be set or compared with the computer's?
4. **Start.** Can the script start and stop it, name its recording, or receive a signal from it ([acquisition.md](acquisition.md))?
5. **Stop.** What stops it without the program: a remote, a switch, a tether, a net? What does it do by itself when the link is lost or the battery is low?
6. **Limits.** Which limits are built in, who sets them, and can the script reach past them?
7. **Rules.** Does anything outside the lab apply: flight rules, a required safety officer, the maker's conditions?

Write the answers in the protocol. If 5 or 6 has no answer, nothing moves yet ([safety.md](safety.md)).

## A brand-name device: how to connect it

If the device has a maker and a model number, read the maker's own programming interface and manual first, for that exact model and software version. Forum posts and code written for a sibling model come second and are marked as unverified. Then take the first rung that exists:

| Rung | What the maker offers | What the script does |
|---|---|---|
| 1 | A full interface that delivers the data | Preserve device times and counters as well as receipt times. Verify relative timing with a [shared event](timing.md) before comparing channels |
| 2 | A partial interface: start, stop, perhaps a file name or a state | Starts and stops the device, names its recording or matches it by time, and confirms it started. The device records by itself ([acquisition.md](acquisition.md)) |
| 3 | No programming interface, but a hardware way in or out | Uses a trigger input, a sync output, a digital line, a serial port (USB, RS-232, RS-485), or a remote or foot-switch socket. A relay or a small board closes the contact; a sync output is recorded as a channel |
| 4 | Nothing at all | Treats it as an unsynced device and uses the cheapest quick fix ([unsynced-camera.md](unsynced-camera.md)) |

- Always look for rung 1 first, even if the user says the device "has no API". Many do and the owner was never told. Say which rung was found and where it is documented.
- A device can sit on two rungs: a live stream for a rough copy and its own file for the raw data.
- On rung 3, a hardware line is often better timed than any software call. Do not treat it as second best when timing matters.
- Driving the maker's window by simulated clicks and keys is a last resort between rungs 3 and 4. It breaks when a dialog appears or the software updates, so the script must confirm each action took effect.
- Whatever the rung, the stop and the limits are answered separately (questions 5 and 6). An interface that can start a machine is not a way to stop it safely.

## Robots bought ready-made

Humanoids, robot dogs, drones, mobile bases, arms.

- **Use the highest level that answers the question.** The maker's own walking or flight controller keeps the machine upright and inside its limits. Commanding joints or motors directly removes that protection and is a different experiment, with its own safety review.
- **Never switch off or work around the maker's safety functions** to make a trial easier. If the experiment seems to need it, stop and tell the user plainly.
- **Assume it has its own clock and its own log.** Record its log as raw data, stamp the live stream on arrival, and measure the offset between the two clocks in the rate and latency test.
- **Things that fall or fly** change the fear order in practice: a person nearby comes first. Tether, net, clear floor, a second person on the stop. Start with the machine supported or the propellers off.
- **Wireless links drop.** Know what the robot does when that happens before the first trial, and test it once on purpose in a safe state.

## Robots the user built

A board such as an Arduino or an ESP32 running the user's own code. Here the control code itself can be changed, which a bought robot does not allow. That makes the best sync possible and it is also the user's own work, so **ask before touching it**:

> "Your board's code could do the syncing itself. May I propose changes to it, or would you rather keep it as it is and sync from outside?"

Both answers are fine. From outside means the script only listens and uses the cheap fixes in [unsynced-camera.md](unsynced-camera.md).

If the answer is yes:

- **Keep the working version first.** Copy the current code, unchanged, into the session and the backup before any edit. Going back must take one step.
- **Add, do not rewrite.** Small hooks around the user's control code, which stays theirs and stays readable:
  - a start and a stop command from the script, answered with the board's own time
  - a time stamp and a running sample number on every line sent, so lost samples show
  - one line at start that states the code version and the settings in use
  - an output pin that marks start and stop, for a light or another device
  - a watchdog: no word from the script for a set time and the board makes itself safe
- **Do not weaken what protects.** Limits and time-outs already in the code stay, and new ones belong on the board, not only in the script ([safety.md](safety.md)).
- **The user reviews and loads it.** Changed board code is a changed script: shown as a difference from the working version, explained, reviewed, and loaded by the user, with actuator power off. Repeat the relevant timing and safety checks before the next approved trial.
- **Check that the hooks cost nothing.** Printing more can slow a control loop. Compare the loop time before and after, and send less or send in blocks if it moved ([high-rate.md](high-rate.md)).

## When a device fits no note

Use the template for a new kind ([more-kinds.md](more-kinds.md)) and write the seven answers into it. After the session, the user may keep that page as their own device note for next time.
