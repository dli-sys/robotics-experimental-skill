# The simplest case: film it and mark it

No sensors, no robot control. A camera records; somebody marks where each trial begins and ends. Many good experiments need nothing more, and it is the fastest way to start today.

## Five words

| Say | Means |
|---|---|
| **start** | begin recording; confirmed only when frames really arrive |
| **trial** *name, values* | a trial begins here (an open one ends first) |
| **end-trial** *good or bad, why* | it ends here |
| **pause / resume** | a break |
| **end** | stop, save, list all trials |

Also **mark** (a remark with its time), **clap** (a sound for lining up cameras) and **status**.

The user says these in their own words; the agent passes them to the reviewed script, which alone runs the camera and writes the files. Marking a trial a second late harms nothing. If the exact moment matters, use a clap, a light or a sensor.

**Pause keeps recording by default** and only marks the break: one file, one time line, and the unexpected thing during the break is on film. A real cut saves space and starts a new part; parts are never joined as if nothing happened.

## Which camera, which connection

Choose the first that works.

| Camera | Connection | Pause | Notes |
|---|---|---|---|
| **Webcam, USB camera** | Python directly | mark or cut | Every frame gets a time. The best start |
| **Any camera through OBS Studio** | its built-in websocket | mark or cut | One switch for webcam, capture card, several cameras, screen; has start, pause, resume, stop and chapter marks |
| **DSLR or mirrorless with HDMI** | HDMI capture card, then as a webcam or in OBS | mark or cut | Check for clean live HDMI output and recording limits on this model |
| **Action camera** | maker's network API (some models) | usually stop and start | Check the exact model |
| **DSLR or mirrorless, direct** | maker's SDK or network API; tethering tools | usually stop and start | Photo control is common, movie control is not: test it first |
| **Shutter or remote jack** | relay or opto-isolator from a microcontroller | toggles only | Cannot tell whether it is recording: check by eye |
| **Anything else, a phone** | the user presses record once | mark | Leave it running; clap at the start and end |

Movie control over USB differs by model and is often missing, so do not promise it before trying. When remote control is unavailable, see if manual recording with a trial label or a shared marker will work.

Build a small controller with these words for the camera at hand: one background process owns the camera and the log, and the agent, Python and a window all send it the same commands. Layout for the window: [gui-layout.md](gui-layout.md). Start is confirmed only by real frames; the frame rate is measured; a stalled camera makes the trial bad; a forgotten recording ends by itself.

## Before recording

- Fixed camera, locked focus, exposure and white balance; frame rate written down, since many cameras vary it in low light.
- A ruler or scale in the plane of motion; enough light; a plain background.
- **Measure the frame rate; do not believe the one reported.** Many webcams say 30 and deliver 10 at larger sizes unless they are set to a compressed format such as MJPG. A file written with the wrong rate plays too fast or too slow, and every speed measured from it is wrong by the same factor.
- Let it run a few seconds first: exposure and color are still moving at the start.
- Opening a camera can take ten seconds or more. Start it well before the trial.
- Camera numbers can differ between programs. Check the picture before recording.
- Battery, card space, file size limit (some cameras stop after about 30 minutes or split files), auto power-off, overheating.
- Ten seconds of test: play it back. Is it sharp, bright, complete, the right rate?

## Lining it up

- **Witness only.** Use a trial label. Keep the original video and its timing.
- **Measured against a sensor.** Even a webcam on the same computer can buffer frames. Check a [shared event](rate-latency-test.md) visible in both recordings. Measure uncertainty under the actual recording load. A clap in audio alone does not timestamp a separate sensor.
- **Separate clock.** Use [markers](unsynced-camera.md) near the beginning and end to check relative drift. Test more often if timing varies.
- **Several unsynced cameras:** the same clap in all of them.
- The delay of a loudspeaker is unknown, tens of milliseconds. A clap made by hand or a light is better when it matters.

## During

- Look at **status** now and then: frames still arriving, rate, space left. A camera that stopped silently is the classic loss.
- Say remarks aloud or type them. They land on the time line.
- The slate at the start of each trial can be a sheet of paper with the trial name held into the picture. It survives everything.

## After

A table of trials: name, values, start, end, frames, good or bad, pauses, remarks. Show it with one frame from the start, middle and end of each trial, and ask whether it looks right. Then measure, or not: sometimes the film is the result.

When film is not enough, the next step up is one sensor: [kinds.md](kinds.md), characterization.

## Numbers from a video

When a number is read from the picture (an angle, a distance, a position), plan it before filming:

- A marker with strong contrast on the moving point and one on a fixed point, both in view through the whole motion. If a marker can leave the picture at the largest setting, move the camera back before the first trial.
- The camera square to the plane of motion, with a ruler or a known angle in that plane, filmed once at the start. Check the method on that known value before trusting any other.
- A frame where the marker is not found is a missing value, never an interpolated one, and a trial with too many of them is a bad trial.

