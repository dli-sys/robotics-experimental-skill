# Running on without a yes: limits and kill switch first

Anything that moves, heats or stores energy may run on without a yes each time only when **the worst thing that could be commanded is already harmless.** Not because the agent or the script is careful, but because the equipment cannot do worse.

What must not happen, in this order: **a person is hurt; heavy equipment or a robot goes out of control; the sample or device is broken.** Lost data comes after all of these.

## Two kinds

| | Who runs on | Needs |
|---|---|---|
| **Repeated running.** Not YOLO: nothing is decided | the reviewed script, through an approved list | this page, and [repeated-running.md](repeated-running.md) to limit data loss; alone only if the hazard table in [safety.md](safety.md) allows it |
| **Agent YOLO** | the agent, choosing the next step without asking | this page, **and a person who can reach the kill switch the whole time** |

In both, the agent still never talks to hardware and never edits a script that is running; a changed script is reviewed before it runs ([script-layer.md](script-layer.md)). Agent YOLO with nothing powered (writing, simulating, plotting copies) needs none of this: everything there can be undone.

## The gate

All of it before automatic cycling. Single trials still require their own protections. The user does and confirms each item; the agent asks, one device at a time, and does not tick for them.

1. **Worst case.** For each device, say the worst thing it could be told (full speed, full heat, farthest reach, all at once, at the wrong moment), the worst single failure (a switch stuck on, a sensor lost, a regulator failed open), and the worst sequence with no rest between. Who or what is there?
2. **Strict limits on the device itself,** set by the user, tight around what the approved list needs and not at the factory maximum: safety planes, joint, speed, force and power limits; current limit on the supply; over-temperature cutoff; travel stops; pressure relief; time limits in firmware. A number in the script is not a limit.
3. **Tested, on the day.** Lower each adjustable limit to a harmless value and approach that slowly, with the sample or actuator disconnected where possible; the device refuses or stops; restore and read back. A limit that cannot be lowered and restored (a trimmer on a driver) is checked by measuring what it allows. One-shot parts (fuse, thermal fuse, burst disc) are checked by rating and a photo, never by tripping them. Firmware written in this project does not count alone. Write value, date, who.
4. **No built-in limit?** Add a physical one: end stop, fuse, current-limited supply, thermal fuse, tether, cage, lighter part. If that is not possible, this device runs one trial at a time.
5. **One kill switch for everything that has energy** (below). Tested today in a harmless state following the approved procedure.
6. **Nobody in reach.** Guard, cage or adequate separation. A tape line alone cannot keep someone out. Closed against people who do not know.
7. **The sample can take it.** Force, travel and heat limits below what breaks it; first on a sacrificial sample. A sample that cannot be replaced runs one trial at a time.
8. **Safe when alone.** Test loss of the data connection, computer sleep and script failure using the approved procedure with hazardous outputs isolated. Confirm a safe state for each case.
9. **The approved list:** script version, trials, order, upper limits, total time, what stops it.
10. **A person at the switch:** name, where they are, for how long. Always for levels 1 and 2 below and for agent YOLO.

The gate belongs to this setup. Each new day the short version is repeated: use the kill switch once, read back the limits, the short timing check, and the reference trial at level 0. What sends it back through the gate is in the change table in the hub.

## The kill switch

One thing to hit, without thinking, that takes the energy out of **everything** at once.

| Setup | Enough |
|---|---|
| Small setup: microcontroller, small motors, low-power heater | one switched power strip or supply switch that feeds all of them, within reach. No load powered through the computer's USB, or the board stays alive after the switch |
| Robot arm, stage, test machine, anything heavy | its real emergency stop, wired to its safety input, and the other devices on the same stop or a second one beside it |
| Several machines | one emergency-stop circuit for all, by someone qualified |
| Battery robot, drone | it is not on the mains: its own kill, on the robot and by radio, plus safe behavior when the radio is lost |
| Laser, high voltage, pressure | interlock and release; power off is not enough while energy is stored |

- **Reach it from outside the danger,** without walking past it. Not on the screen, not on the computer, not a hotkey.
- **Off must be safe.** Ask what power-off does: an arm without brakes drops, a gripper opens, a dog falls, a valve stays where it is, a heater stays hot. Fix that first, choosing the unpowered state on purpose: brakes, supports, soft ground, and for pneumatics a valve that shuts the supply and vents the actuator. A valve that only closes keeps the pressure in; hold it only where dropping the load is worse, and then say how it is let out by hand.
- **Power back on must not restart anything.**
- **Keep the recording computer off that switch,** so the last seconds are kept.
- **Test it at the start of each day** in a harmless state, following the approved procedure. Record how each device reaches its safe state.
- Show everybody in the room where it is.

A kill switch nobody can reach is not one. If the person has to leave, agent YOLO stops.

## Opening up in steps

| Level | Runs | After |
|---|---|---|
| 0 | one trial, one yes | always the start |
| 1 | a few in a row, person beside it | gate passed, raw data approved |
| 2 | the whole list, person near the switch | level 1 without a surprise |
| 3 | script alone, nobody there | independent protection, the hazard table allows it, and the person responsible for the room agrees (not the agent, not the user alone). Never for battery charging or hazardous voltage. Only in an appropriate lab for heat or gas pressure. Never agent YOLO |

Limits stay strict at every level; they are not loosened because it went well. **Back to level 0** after anything that moved or heated wrongly, an unplanned stop, an alarm, a limit reached, an odd noise or smell, or a change that the hub's table sends through the gate. For a data-only failure, mark it and follow the approved stop rule. The default is to stop after one invalid trial ([repeated-running.md](repeated-running.md)).

## During

In both repeated running and agent YOLO, the agent may read the log, plot, warn, and ask the script to stop. It may never change a script, a limit or the approved range, restart after a fault, or clear an alarm.

In repeated running it also may not change a parameter or the list, or add trials: the list is the whole of what runs. In agent YOLO it chooses the next values, but only inside the range the user approved and only through the reviewed script, which checks the range itself and refuses anything outside it. A limit that was reached is a finding, not an obstacle. After a fault everything stays stopped until a person has looked.

## Refusing

If an item is missing, explain what would fix it. Stay stopped until the requirements for at least one supervised trial are met. Do not accept "it will be fine", "I'll watch it", or "it worked yesterday" in place of an item.

This page reduces risk and does not remove it. Lab rules, training and the safety officer come first.
