# Syncing only what is not synced

**Add sync only when the question needs a timing comparison.** A camera kept as a witness can remain separate, labeled with the trial. One script and computer puts receipt times on one clock; it does not remove buffering, exposure or sensor delay. Skip an extra marker only after the timing check shows stable alignment within tolerance ([timing.md](timing.md)).

This page covers a phone, action camera, independent logger, second computer or vendor recorder, and any other channel whose timing remains uncertain.

## Ask in this order, stop at the first yes

1. **Is it only a witness,** to show what happened? Then no sync. Film everything and hold the trial name into the picture.
2. **Can it be connected after all?** Webcam, HDMI into a capture card, OBS, an API, a trigger wire. This can simplify logging; still measure the timing under real load ([camera-only.md](camera-only.md)).
3. **Is the same event directly visible in both?** A safe visible tap on a load cell can mark camera and force data without changing Arduino firmware. Check event-detection and propagation uncertainty. Do not align a command with its later effect, or remove the material response being studied.
4. **Otherwise the cheapest clap that is good enough.** For position, speed × timing uncertainty must be below the allowed position error. An LED works only for channels that can actually detect it; a force channel needs a shared physical or electrical event.

## Quick and dirty claps

| The odd one out | Cheapest fix | Roughly | Costs |
|---|---|---|---|
| Camera | clap hands, tap the table or touch the robot in view, at start and end | a frame or two | nothing |
| Camera | phone or screen that changes color when the script starts | a frame plus the screen's delay | nothing |
| Camera with sound | beep or clap, found in its sound track | some ms, plus loudspeaker delay for a beep | nothing |
| Camera, many measured trials | **LED box**, below, only if needed | frame timing plus LED/log delay | controller, LEDs and setup time |
| Motion or IMU logger | tap or shake it three times, in view of something synced | one sample | nothing |
| Force or load logger | tap the sensor with a marked stick | one sample | nothing |
| Logger with a spare input | a wire from the script's start pulse | best of all | a wire; check voltage |
| Robot with its own memory | a short, known motion at start and end | one sample | a few lines |
| Second computer | same network time on both, checked by one shared event | some ms | nothing |
| Vendor program, no access | a shared recorded event; file time helps identify the take | measure uncertainty | depends on available event |

These precision estimates are starting guesses, not specifications. **Use events at start and end when drift matters:** one locates an offset; two estimate a linear clock mapping. Long recordings or variable frame timing may need intermediate events. Short, slow trials can use one if the remaining uncertainty is acceptable.

Suggest one fix, the cheapest that is good enough, and say in a line what it buys. Do not add it to a setup that does not need it.

## The LED box

For a camera that cannot be connected, whose video will be measured, and where a hand clap is not good enough or would be forgotten: many trials or tighter timing. A small microcontroller on USB with two LEDs in the picture. It is a clapperboard that the script holds.

```
script --USB--> LED box --light--> camera (recording by itself)
script --Bluetooth / WiFi--> robot --moves--> camera
```

| LED | Means |
|---|---|
| **A** (one color) | on from start to end, with a short dark blink at a fixed interval |
| **B** (another color, other place) | on for one second at the end |
| **A and B blinking together** | the script stopped answering: the trial did not end properly |

1. The user starts the camera once, before everything, and lets it run through many trials.
2. The script logs the LED command send and acknowledgment, then separately logs the robot command. Check what the acknowledgment confirms; it may not timestamp the physical LED edge.
3. During the trial A blinks dark briefly, every 5 s for example. Long trials and cameras that drop frames need this.
4. At the robot's "done", the script commands B on and logs send and acknowledgment. Actual motion ending is a separate observed event.
5. The box keeps its own watch: no word from the script for 2 s and it shows the failure pattern. The video then tells the truth about a crash.

**An extra check:** LED A and the robot's first motion are in the same video. Their interval includes the wait and command dispatch after the LED, not just actuator latency. To estimate command-to-effect delay, use the separately logged robot command and calibrated video mapping, and include both uncertainties.

Better still, if the robot's board has a spare pin: a third LED on the robot that lights when it really begins.

## A coded pattern before the start

An idea, not yet tried on a setup. For an action camera, a phone or a sound recorder that cannot be triggered, the script plays a short pattern of long and short pulses just before the trial, like a few letters of Morse code: `.----` or `---..`, on an LED, a lamp or a buzzer.

- **Why a pattern and not one flash.** One flash looks like a reflection, a door or a clap from the next table. A distinctive pattern is easier to identify automatically and gives several edges for a fit. Check for false matches and missed pulses before relying on it.
- **It can carry the trial number.** A different pattern per trial ties the video to its data even if the file names are lost.
- **It checks the device's clock.** If the actual pulse times are measured or generated by a verified device clock, they can check the recording clock. Software command times alone include dispatch delay. Play it again at the end to catch drift and dropped frames.
- **Light and sound together.** A buzzer driven with the LED puts the same pattern in the sound track, where the timing is far finer than one video frame. That places the sound track; the offset between sound and picture inside a phone or action camera is not specified, so measure it once with an event both seen and heard. A sound-only recorder needs only the buzzer.
- **Several devices.** Give each its own color or its own tone, so one camera seeing two boxes, or one microphone hearing two, can tell them apart.

Limits: each pulse lasts at least three frames of the slowest camera; sound travels about 3 ms per metre, so write down the distance; log each command edge and, when available, the device's actual edge time; account for transport and output delay when mapping to the recording. The stop does not depend on any of this.

## Lining it up

Use the video's actual frame timestamps, especially for variable-frame-rate video. Find the transition around A and B, accounting for exposure and rolling shutter. The midpoint between adjacent dark and bright frames is an estimate with uncertainty, not an exact exposure time. Relate these events to measured LED times in the host clock; command send and acknowledgment can help bound them only if their device semantics are known.

Two corresponding event times give a linear mapping:

`log time = log A + (video time − video A) × (log B − log A) / (video B − video A)`

This assumes the relative clock rate is stable between the events. Check intermediate blinks and residuals; do not stretch over unexplained gaps. Retain presentation timestamps and frame counters rather than assigning every received frame `index / nominal fps`.

As a scale estimate, half a frame is about 17 ms at 30 fps, 8 ms at 60 and 2 ms at 240. It is not a guaranteed error bound: exposure, marker detection, clock mapping and LED-to-log delay also contribute. Put the LED near the object's image height to reduce rolling-shutter skew, and validate the remaining error. A faster camera helps only if these other delays are controlled.

## Making it work

- Full on or off. Dimming by PWM flickers in video.
- Bright, in focus, in a corner that nothing crosses; a paper shade against sunlight; not pointing into the lens.
- On for at least three frames. Different color **and** place, so grayscale and color-blind viewing work.
- Lock exposure, so the LED does not change the picture's brightness.
- Film 5 s before the first trial and after the last. Do not cut the file.
- The script can also blink the trial number at the start, so a lost note does not matter.
- Several cameras: prefer the same physical marker in all pictures. Separate boxes sent the same command may flash at different times; measure that difference.
- It also works for a sensor logger that cannot be synced: give it a light sensor, or the same wire.

A clap by hand or a screen that changes color does the same with less. A screen adds rendering and refresh delay; measure it if that delay matters.

## After the recording

The script that reads the video prints: both LED times found, the rate it implies, whether that rate is plausible, blinks found against blinks expected, and the first motion after A. A missing blink can mean occlusion, failed output, detection failure or lost frames. Report it and check timestamps/counters before naming the cause.
