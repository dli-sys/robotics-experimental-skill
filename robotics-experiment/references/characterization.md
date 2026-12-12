# Characterization in depth

Give an object an input, record what it does. The kind with the most variety, so build it from three choices: **what goes in, what is recorded, how the machine is reached.**

## 1. What goes in, what is recorded

| In | Measure at the sample | Danger to the result |
|---|---|---|
| Force or stretch | force, length between marks | machine and grip stretch counted as sample |
| Heat or cooling | temperature on the sample, power | gradient, next cycle starts warmer |
| Voltage, current | both, at the terminals | leads, heating, charge left over |
| Pressure, vacuum, flow | pressure at the sample | leaks, delay in the tube |
| Light, magnetic field, humidity, chemical | level at the sample | shadow, aging, history |
| Nothing: only watched | surroundings | nothing to blame but the surroundings |

| Out | Good for | Watch |
|---|---|---|
| Force | stiffness, strength, fatigue | zero drift, range |
| Displacement sensor, tracking | stroke, speed | mounting, lost markers |
| Camera at normal speed | shape, strain by marks, what went wrong | scale bar, lens, real frame rate |
| **High-speed camera** | snap, impact, crack, vibration | see below |
| Thermal camera | where the heat is | emissivity, reflections, calibration |
| Microscope, image correlation | local strain, cracks | focus, pattern, light |
| Electrical | resistance, capacitance, self-sensing | contacts, cross-talk |

Choose one main output that answers the question and one independent one that could disagree with it.

## 2. Where kinds 1 and 3 meet

Pulling a sample in a tensile tester or on a stage is both: the **machine** is a motion-controlled test, the **sample** is characterization. Take the machine rules from [motion](../assets/protocol-motion.md) and the sample rules from [characterization](../assets/protocol-characterization.md).

| | Comes from kind 1 | Comes from kind 3 |
|---|---|---|
| Control | displacement, speed, force limits, homing | |
| Geometry | alignment, frames, machine stiffness | gauge length, cross-section, mounting |
| Trial | approach, contact, zero, move, return | baseline, precondition, recovery, baseline |
| Repeats | same environment | same sample **cycled**, or a **new** sample: never confuse them |
| End | distance or force limit | break, cycle count, loss of stiffness |
| History | | every cycle since made |

Outcome plots for both: force against displacement with the loop, stress against strain when the size is known, peak and loop area against cycle number, life against load.

**"100 times" means two things.** 100 cycles on one sample: the machine does it alone. 100 samples: somebody swaps them, and the swap is where errors happen.

## 3. Reaching the machine

Many people press Start in the vendor's program, export, rename and press again. Go as high on this ladder as the machine allows:

| | Connection | Script does | Person does |
|---|---|---|---|
| **A** | vendor API, SDK, network or serial commands | everything: method, start, live data, stop | swaps the sample |
| **B** | trigger input, analog or digital output | starts it, records force and position itself through a DAQ | loads the method |
| **C** | method file, command line, watched export folder | sets the method, waits for the file, checks and names it | presses Start |
| **D** | nothing | asks for the sample, logs the time of Start, records the camera | presses Start, exports |

D is still far better than by hand: every sample has an ID, a time, a video and a checked file. The vendor's limits and guards stay on at every level; the script never replaces them.

## 4. The witness camera

When permitted and useful, keep a wide view of the session. When trial 63 looks strange, the film shows the slip, the bubble, the hand, the cable. It is started by the script ([camera-only.md](camera-only.md)) or marked by the LED box ([unsynced-camera.md](unsynced-camera.md)).

## 5. High-speed cameras

- They record into memory around a **trigger**. Decide how much before and after, and what triggers: the script, a force level, a light gate, a break wire.
- Put the camera's frame or exposure pulse into a channel of the fastest sensor: check the edge timing against the exposure, pairing and remaining uncertainty ([high-rate.md](high-rate.md)).
- A second of film is many gigabytes; saving takes minutes and often is the longest part of the bench hour. Save only the window.
- Much light means heat on the sample. Record it, switch it off between trials.
- Check: playback rate is not recording rate; write both. Rehearse the trigger on a dummy.
- Keep a normal-speed witness as well. The high-speed film misses everything outside its window.

## 6. A hundred samples

The script leads, one screen at a time:

1. "Sample S063, batch B, next in the mixed order." Scan or type the ID; refuse one that was tested.
2. Photo from the fixed camera. Enter size, or read the gauge.
3. "Mounted? Hands clear?" Check: force near zero, position at start, camera sees it.
4. Zero, baseline, run, baseline, return.
5. Show raw curve and one picture. Good or bad by the rule, reason if bad.
6. Save all under one name. Next.

Every 10th sample: the reference piece (a spring or metal strip that does not change). It shows drift of the machine, the gauge and the person.

## 7. A good set of plots

Raw first: every channel against time. Then one or two of: output against input with the loop; peak output against cycle; response time against input level; life against load; all samples of a condition overlaid, with the number kept of the number tried.

## 8. What usually goes wrong

Slip in the grip counted as stretch; machine stretch counted as sample; first cycle different from the rest and averaged in; heating taken for fatigue; tested twice by mistake; size measured once for a whole batch; the one that broke at the grip counted as a result; export overwritten; film stopped before the break.
