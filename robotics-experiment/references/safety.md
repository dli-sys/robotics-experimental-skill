# Safety

The person may not know that their setup is dangerous. Finding that out is the skill's job, before anything is powered. Ask plainly: **what here can move, get hot, spin, shine, burst, shock, burn, leak, fly off, give off fumes or dust, touch skin, or catch fire?**

This skill does not replace lab rules, training, a safety officer or the device manual. The agent cannot see the setup and does not make it safe; it asks the questions a beginner may not know to ask. The tables below are general knowledge that nobody has checked against the user's equipment. When something is outside what the user is trained for, say so and stop there.

## Rules for every experiment

1. **Know the worst case.** If everything goes wrong at once, what happens to a person, then to the equipment?
2. **Independent stop.** Have the user identify how to reach a safe state without the agent, computer or program. Account for gravity, trapped pressure, heat and stored energy. Cutting power alone can drop a load.
3. **Loss of control.** Verify the equipment’s response to a crash, failed sensor, lost link or power restoration. Require independent protection for hazardous outputs. Nothing may restart motion or heat on its own.
4. **Test the stop first.** Follow the device and lab procedure in a harmless state. Simulate a lost connection with hazardous outputs isolated. Never disconnect a live motor, encoder, heater or battery lead. Verify one-shot protection by its rating and installation. Repeat the full check after wiring changes. Each day test the stop and read back the limits before the short timing check and reference trial.
5. **Start weak.** Lowest speed, force, temperature, voltage or power; nothing mounted; nobody close. Raise one thing at a time.
6. **Limits on the card.** Maximum value, maximum time, and what ends the trial. Higher limits need a new yes.
7. **Supervision.** A person who can stop the equipment stays within reach of the stop unless the [hazard table](#by-hazard), [repeat rules](yolo.md) and the person responsible for the room all permit leaving. Never leave battery charging or hazardous voltage unattended.
8. **Software reacts late.** The machine keeps moving during sensing, communication and braking. Measure stopping distance under approved conditions. Use independent limits and guards for the full travel.

## Who may start it

The agent may start only a script the user has reviewed, unchanged, and only after a clear yes **for this run**, having said what will move or heat, how far or how hot, for how long, and how to stop it. The agent cannot see the room, so before each start it also asks who is at the stop and whether anyone else is within reach, and takes the yes only from the person at the stop. A yes for one run is not a yes for the next setup. Cycling needs its own yes, covering the whole list of trials, after the built-in safety settings below are confirmed.

The agent does not start, whatever the user says: an experiment on people or animals ([more-kinds.md](more-kinds.md)), anything with a person in reach of it, a Class 3B or 4 laser or one of unknown class, anything that flies, hazardous voltage (50 V AC or 120 V DC and above, or stricter local limits), a test meant to burst, overheat or destroy something that stores energy, or anything whose independent stop has not been tested today. This is the same list as in the hub and in rule S7 of the protocol; keep the three identical. Only authorized people may consider those runs once lab requirements, protections and approvals are met.

The agent sends nothing to hardware itself, not even to recover from a fault: the user does it by hand, or a reviewed recovery script does ([script-layer.md](script-layer.md)).

The agent never disables a limit, guard, interlock or alarm to make a trial work. An alarm is a result to understand.

## Built-in safety settings: ask before repeated running or agent YOLO

Much equipment already has its own protection, often left at the factory value because nobody opened that menu. It sits below the program, so it still works when the program is wrong. Use it before inventing anything.

**Running on** means going on without a yes for each trial: a reviewed script repeating an approved list (*repeated running*), or the agent choosing the next step (*agent YOLO*). The full gate, the kill switch and the steps for opening up: [yolo.md](yolo.md).

1. List every connected device that has such settings. If unsure, check the manual of the exact model.
2. Ask the user explicitly, naming the setting: *"Please set the safety planes and joint limits on the pendant for this setup. Tell me when it is done and what values you used."*
3. **The user sets it**, on the device. The agent may explain where the menu is and suggest values to consider. It does not change safety settings itself, and does not count a limit in its own code as a replacement.
4. The user tests it when it is set and after any change to the setup (on later days, reading it back is enough): lower the limit to a harmless value, approach that slowly with the sample or actuator disconnected, see the device refuse or stop, then restore the value and read it back. A photo of the settings screen goes in the record.
5. Write the device, setting, value and who confirmed it in the trial record.
6. The user approves. Then move forward.

Ask again after a change of tool, mount, payload, position or person. Silence is not confirmation. If a required limit is unavailable, pause until suitable independent protection is verified. A single supervised trial still needs every protection for that trial. Passing it never authorizes a list by itself.

| Equipment | Settings to ask about |
|---|---|
| Robot arm | Safety planes, joint limits, speed, force and power limits, tool and payload, protective stop, password on the safety menu |
| Motor driver, servo | Current or torque limit, speed limit, position limits, stall and temperature protection |
| Linear stage, gantry | Hardware and soft limits, homing, maximum speed and force |
| Tensile tester | Force and travel limits, mechanical stops, break detection |
| Power supply, high-voltage amplifier | Current limit, over-voltage and over-current protection, output off at power-up, interlock |
| Heater controller, oven, hot plate | Over-temperature cutoff, sensor-loss alarm, maximum time |
| Laser | Interlock, key, power limit, shutter |
| Pump, pressure regulator | Maximum pressure, relief valve, stall detection |
| Microcontroller | Watchdog, maximum on-time, outputs off at reset |

## By hazard

| Hazard | What goes wrong | Before running | Alone overnight? |
|---|---|---|---|
| **Robot arm** | Crushing, hitting, dropping what it holds | Emergency stop in hand; reduced speed and force limits; safety planes; nobody in reach; dry run without the part, then slowly with it | Only if guarded so nobody can walk in, and a fault stops it and leaves it stopped |
| **Heater, hot wire, oven** | Burn, fire, fumes, runaway when a sensor falls off | Independent thermal cutoff suited to the heater; maximum on-time in firmware; stop if the temperature reading is lost or does not rise as expected; nothing flammable near; "hot" sign until cool | Only in an appropriate lab with independent protection and agreement from the person responsible for the room |
| **Spinning motor, fan, blade** | Catching hair, sleeves or cables; parts flying off | Guard; eye protection; no loose clothing and no gloves near it; check tightness and rated speed; ramp up; stand out of the plane of rotation | Only fully enclosed |
| **Stage, gripper, pneumatic or spring, anything that moves** | Pinching, stored energy, falling by gravity when power is cut | Limit switches; mechanical end stop; release stored energy first; think about what falls when power goes | If enclosed and limited |
| **Drone, fast or heavy mobile robot** | Propellers, collision, falling, running away on a lost link, battery fire | Kill switch in hand; net, tether or barrier; geofence; propeller guards; tested action on lost link and lost tracking; nobody inside; local flight rules | No |
| **Laser** | Permanent eye damage, invisible beams, reflections, fire | Read class and wavelength from the label, and treat a missing or doubtful label as Class 4; eyewear rated for that wavelength and with the optical density for that power, chosen by the responsible person; enclose the beam; below or above eye level; remove shiny objects; the responsible person's approval for 3B and 4 | Enclosed and interlocked only |
| **High voltage** (electrostatic and electrohydraulic actuators, piezo) | Shock, arc, fire; capacitors stay charged | Counts from 50 V AC or 120 V DC. Supply with a stated low current limit; enclosure with interlock; bleed resistor, discharge and check before touching; read voltage only from the supply's monitor output or a rated probe; a second person in the room | No |
| **Battery, especially lithium** | Fire, worse after damage or a short | Fuse; balance charger set to the right chemistry and cell count, attended, on a surface that cannot burn; a low-voltage cutoff per cell on the robot; retire swollen, punctured or crashed packs; never charge from a bench supply by script. In a fire: leave, raise the alarm, stay out of the smoke | No charging or stress tests unattended |
| **Pressure or vacuum** | Bursting, whipping hoses, implosion | Soft, printed and home-made chambers have no rating: a mechanical regulator and a relief valve set just above the test maximum, ahead of any electronic regulator; small gas volume; shield and eye protection at first inflation; hoses secured, cylinders chained. The stop must vent the actuator, unless venting drops a load; a valve that only closes traps the pressure. A source driven by hand (a syringe, a hand pump) has no limit either: mark the maximum and add a physical stop, such as a clip on the plunger. Liquid rather than gas for burst tests | Only well below what the weakest part has been shown to hold |
| **Water near electronics** | Shock, short, leak overnight | Ground-fault protection; tray; electronics above the water; pump time limit | With leak protection |
| **Dust, powder, smoke, solvent, resin, casting and curing agents, heated or laser-cut plastic** | Breathing it, fire, skin sensitizing | Ask for the product names and read the safety data sheet before the first pour or heating; ventilation, hood or mask, gloves; no solvent near a heater; check a plastic before heating or cutting it | Depends; ask |
| **Mains power, home-made switching** | Shock, fire; relay contacts weld and solid-state switches fail closed, so the load stays on | People without electrical training do not open or wire mains: use an enclosed, certified switched outlet or a qualified person. For low-voltage power stages: a fuse at the source, a pull-down on every gate so outputs are off during reset and upload, an independent cutoff in series | Not with a home-made switch |
| **Springs, latches, snap-through parts, break and fatigue tests** | Fragments and released parts hit an eye | Eye protection and a clear shield; parts restrained; nobody in the line of fire | Enclosed only |
| **A device worn by or touching a person** | Force, heat or voltage on the body; no way out when power fails | Approval and consent first; hardware limits on force, range and skin temperature; a stop in the wearer's hand; quick release; a second person present. The agent does not start it | No |
| **UV, bright or flashing light** | Eyes, skin, seizures | Shield; warn others before strobing | Shielded |
| **Strong magnet, cryogen, loud noise** | Pinch and implants; suffocation and cold burn; hearing | Signs and distance; ventilation; hearing protection | Ask |

An unattended run must meet every applicable condition, the [repeat requirements](yolo.md) and the room owner’s rules. A “No” for one hazard rules out leaving. Treat the voltage thresholds as conservative exclusions for agent starts, never as proof that a lower voltage is safe.

Check combinations too. An arm can drop a hot sample when its power is cut. Water can reach a supply. A moving sensor can sweep a beam outside its enclosure.

## How to say it

Calm, specific and short, next to the plan rather than as a lecture:

> "The heater is the part I would worry about. If the laptop freezes while it is on, what turns it off? Keep it off until the equipment limits, firmware timeout and independent thermal protection have been checked. Then we can plan one supervised trial and inspect the raw data before discussing repeats."

If you see no hazard in what was listed, say so in one line with the physical reason, ask them to say if anything is mains-powered, hot, pressurized, sharp, chemical or battery-driven, and move on. Never give "safe" as a verdict. A thermometer on a desk does not need a safety plan.

## If something goes wrong

Keep yourself safe. Stop the energy from outside the danger, then help people, then save data. Leave for fire or smoke and call the emergency number; do not touch someone still on a live conductor. Know beforehand where the extinguisher and the arm's brake release are. Do not restart to see if it happens again. Record it in the trial as it was, and find the cause before the next run.
