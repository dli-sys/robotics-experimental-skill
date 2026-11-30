# Syncing only what is not synced

**If everything is recorded by the same script on the same computer, there is nothing to do here.** No LEDs, no clapping. The start signal, the first signals and the latency ([timing.md](timing.md)) already put it on one clock. Say "all synced" and move on.

This page is for the odd device out: a phone, an action camera, a logger with its own memory, a second computer, a machine with its own program.

## Ask in this order, stop at the first yes

1. **Is it only a witness,** to show what happened? Then no sync. Film everything and hold the trial name into the picture.
2. **Can it be connected after all?** Webcam, HDMI into a capture card, OBS, an API, a trigger wire. One start, one clock, done ([camera-only.md](camera-only.md)).
3. **Is something already visible in both?** The robot's first motion, a force spike at contact, a switch that clicks. Use it. It costs nothing.
4. **Otherwise the cheapest clap that is good enough.** Good enough: speed × timing error is below the error the question tolerates.

## Quick and dirty claps

| The odd one out | Cheapest fix | Roughly | Costs |
|---|---|---|---|
| Camera | clap hands, tap the table or touch the robot in view, at start and end | a frame or two | nothing |
| Camera | phone or screen that changes color when the script starts | a frame plus the screen's delay | nothing |
| Camera with sound | beep or clap, found in its sound track | some ms, plus loudspeaker delay for a beep | nothing |
| Camera, many trials, or an exact start | **LED box**, below | half a frame | an Arduino and two LEDs, half an hour |
| Motion or IMU logger | tap or shake it three times, in view of something synced | one sample | nothing |
| Force or load logger | tap the sensor with a marked stick | one sample | nothing |
| Logger with a spare input | a wire from the script's start pulse | best of all | a wire; check voltage |
| Robot with its own memory | a short, known motion at start and end | one sample | a few lines |
| Second computer | same network time on both, checked by one shared event | some ms | nothing |
| Vendor program, no access | its file time, plus the first visible motion | seconds to a frame | nothing |

Precision is a rule of thumb; check it once. **Do it at the start and at the end:** one clap finds the offset, two also find a clock or frame rate that is off. Short and slow trials can live with one.

Suggest one fix, the cheapest that is good enough, and say in a line what it buys. Do not add it to a setup that does not need it.

## The LED box

For a camera that cannot be connected, whose video will be measured, and where a hand clap is not good enough or would be forgotten: many trials, or an exact start. A small microcontroller on USB with two LEDs in the picture. It is a clapperboard that the script holds.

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
2. The script turns A on, waits for the box to confirm, logs the time, and only then sends the robot its command.
3. During the trial A blinks dark briefly, every 5 s for example. Long trials and cameras that drop frames need this.
4. At the robot's "done", the script turns B on and logs the time.
5. The box keeps its own watch: no word from the script for 2 s and it shows the failure pattern. The video then tells the truth about a crash.

**A free gift:** LED A on and the robot's first motion are in the same picture. The time between them is the robot's real latency, start signal to first effect, without any other sensor.

Better still, if the robot's board has a spare pin: a third LED on the robot that lights when it really begins.

## A coded pattern before the start

An idea, not yet tried on a setup. For an action camera, a phone or a sound recorder that cannot be triggered, the script plays a short pattern of long and short pulses just before the trial, like a few letters of Morse code: `.----` or `---..`, on an LED, a lamp or a buzzer.

- **Why a pattern and not one flash.** One flash looks like a reflection, a door or a clap from the next table. A pattern cannot be confused with anything else, a program can find it without a person scrubbing the video, and it has several edges, so the fit is better than from one.
- **It can carry the trial number.** A different pattern per trial ties the video to its data even if the file names are lost.
- **It checks the device's clock.** The pulses have known lengths, so the frame rate or sound rate can be measured from the pattern itself. Play it again at the end to catch drift and dropped frames.
- **Light and sound together.** A buzzer driven with the LED puts the same pattern in the sound track, where the timing is far finer than one video frame. That places the sound track; the offset between sound and picture inside a phone or action camera is not specified, so measure it once with an event both seen and heard. A sound-only recorder needs only the buzzer.
- **Several devices.** Give each its own color or its own tone, so one camera seeing two boxes, or one microphone hearing two, can tell them apart.

Limits: each pulse lasts at least three frames of the slowest camera; sound travels about 3 ms per metre, so write down the distance; the script logs the time of every edge it sent, because the pattern syncs nothing unless the other side of it is in the data. The stop does not depend on any of this.

## Lining it up

Find the frame where A turns on and the frame where B turns on. The event lies between the last dark and the first bright frame; take the middle. Two known times in the video and the same two in the log give offset **and** rate:

`log time = log A + (video time − video A) × (log B − log A) ÷ (video B − video A)`

How much it helps, simulated at 30 frames per second, 60 s; 95% of errors are below this (start only: near the end of the trial; both: in the middle):

| Situation | Start LED only | Start and end |
|---|---|---|
| Frame rate exactly as stated | 16 ms | 13 ms |
| Frame rate off by 0.1% (29.97 read as 30) | 75 ms | 14 ms |
| 10 minutes, off by 0.03% | 195 ms | 14 ms |
| 0.5% of frames dropped | 490 ms | about 100 ms: use blinks |

With dropped frames **and** a wrong rate, two LEDs left about 80 ms; a blink every 5 s left about 30. The floor is half a frame (17 ms at 30, 8 at 60, 2 at 240 frames per second) plus two things that matter for fast cameras: the delay between the light and the logged time, and a rolling shutter that exposes the LED's corner at another moment than the object. Log send and confirm times and put the LED at the image height of the object. A faster camera, not a better LED, makes it finer.

## Making it work

- Full on or off. Dimming by PWM flickers in video.
- Bright, in focus, in a corner that nothing crosses; a paper shade against sunlight; not pointing into the lens.
- On for at least three frames. Different color **and** place, so grayscale and color-blind viewing work.
- Lock exposure, so the LED does not change the picture's brightness.
- Film 5 s before the first trial and after the last. Do not cut the file.
- The script can also blink the trial number at the start, so a lost note does not matter.
- Several cameras: the same box in all pictures, or one box each on the same command.
- It also works for a sensor logger that cannot be synced: give it a light sensor, or the same wire.

A clap by hand or a screen that changes color does the same with less. A screen adds its own delay of tens of milliseconds.

## After the recording

The script that reads the video prints: both LED times found, the rate it implies, whether that rate is plausible, blinks found against blinks expected, and the first motion after A. If a blink is missing, frames were lost there; say so.
