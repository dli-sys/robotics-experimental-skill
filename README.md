<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY--NC%204.0-2ea44f" alt="license"></a> <a href="#start-here"><img src="https://img.shields.io/badge/install-Claude%20Code-1f2328" alt="install"></a> <a href="robotics-experiment/references"><img src="https://img.shields.io/badge/references-29-1f9bd1" alt="references"></a> <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/language-English%20%7C%20%E4%B8%AD%E6%96%87-1f6feb" alt="language"></a></p>

<p align="center"><a href="#why-this-exists">Why</a> · <a href="#what-i-see-in-labs">What I see</a> · <a href="#the-exp-hour">Exp hour</a> · <a href="#an-experiment-is-a-symphony">The idea</a> · <a href="#how-a-session-runs">Session loop</a> · <a href="#three-questions-three-experiments">Examples</a> · <a href="#safety">Safety</a> · <a href="#start-here">Quick start</a> · <a href="#status">Status</a> · <a href="README.zh-CN.md">中文</a></p>

<p align="center"><img src="docs/figures/hero.png" alt="You say: I want to test my soft gripper. The skill asks what you want to know and what you expect. A camera, a gripper and a force sensor are recorded after one start signal." width="100%"></p>

`robotics-experiment` is a skill for coding agents such as Claude Code. You tell it what you're curious about, and it helps you plan a physical experiment, run it with a tested stop, record everything and check the result. You don't need to know how experiments are usually done.

It starts with a conversation. You say what you want to find out, what you have and what you expect. If you don’t know what to expect yet, that’s fine. The agent helps you pick one small test and writes a script only if you need one.

## Try it with an Arduino and a webcam

> My Arduino prints force readings over serial. I’m pressing a silicone finger by hand and filming it. I want to know if pressing deeper takes more force.

The first question is how you’ll tell how deep each press went. A ruler in the same plane as the finger may be enough. The next is what you expect the force to do on the way back.

Keep the working Arduino code. A short logger can save each line from the same port, add the time it arrived and give the video and readings a matching trial name. If the video only shows what happened, that’s enough. If you need to match force to a frame, first check an event both can detect, such as a visible tap directly on the unloaded sensor when appropriate.

Look at the full raw trace and video together. Check the rate, gaps, timing and a known reading against what the logger saved. Only after you approve the recording do you compare force with measured depth. If depth wasn’t measured, keep the force trace and change one thing for the next trial. Once the test works, automate naming and recording while you still make each press.

[Follow the worked example](robotics-experiment/references/examples.md#0-start-here-an-arduino-sensor-and-a-webcam) · [Install the skill](#start-here)

I am Dongting Li, currently a postdoc at UCSD's Contextual Robotics Institute (CRI). My research focuses on mechanical intelligence, soft robotics, and locomotion in granular media, using an experiment-based approach. Throughout my PhD and postdoc I kept thinking about the best practice for robotics experiments, especially high-fidelity, multi-sensor and multi-modal ones. I'm sharing my thoughts, experience and mindset here, free for non-commercial use, and I hope they are helpful.

## Why this exists

We are in the age of physical AI, and data is still what matters most. We have become good at designing algorithms and training models. Collecting high-fidelity data that can be used directly is still an open challenge, and I'd argue that good data now costs more than the model that learns from it.

Much of the field relies on standard datasets. Few people get the chance to collect high-fidelity data of their own, fitted to their own question.

The physical side also remains the hardest part. Many people working on physical AI buy a robot platform off the shelf and deploy on it without changing the hardware. Many hardware people and mechanical engineers know little about the AI side. What ties the physical and the AI together is data, and this skill exists to help you collect better data for your own purpose.

## What I see in labs

Even in top robotics labs, I still see experiments run by hand. People spend a full day collecting one set of data, and then weeks refining the experiment, one round at a time.

In the age of coding agents, are you still clicking record on your webcam by hand? Still counting "three, two, one" with a labmate so that three buttons get pressed together? Do you want to automate the experiment but worry about letting it run by itself?

Does one of these sound familiar?

| What you do today | What you are standing in for | Cheapest first step |
|---|---|---|
| An app tracks the robot, you set a digital regulator by hand, click record and write the values down | The cable between two devices, and the notebook | A short script commands the regulator and logs every command with a time |
| You type commands into the Arduino serial monitor, film on the side, copy the numbers out and name the files by hand | The logger, the clock and the file system | A few lines open the same port and write every line to a file with a timestamp |
| Arm and load cell are already in sync, but you edit parameters before every object, distance and depth, and one failure means running it all again | The settings file and the sequencer | Conditions go into a list the script reads, one row per trial, so only the failed trial is repeated |

More on these in [stuck-patterns.md](robotics-experiment/references/stuck-patterns.md).

Sometimes the hardest part is knowing what to ask for. Your camera may have a trigger input. Your software may offer an API that saves a take without a click. A device may accept commands over USB or Ethernet. The skill [checks the model and manual](robotics-experiment/references/inspire.md) and suggests one small change that saves you work.

## The exp hour

The **exp hour** keeps score. One exp hour is one hour of usable data. Count the hours at the setup it took to get it, and aim for 2 to 3 bench hours per exp hour. Three modest losses multiply into a large one:

<p align="center"><img src="docs/figures/exp-hour.png" alt="Arithmetic example: three times the trial time, one and a half times the attempts and three campaigns make one exp hour cost 13.5 bench hours. One campaign of mostly good trials gives 2.5." width="100%"></p>

Causes and remedies are in [exp-hour.md](robotics-experiment/references/exp-hour.md).

## An experiment is a symphony

Many instruments play one piece, and two things make it music.

<p align="center"><img src="docs/figures/score.png" alt="A score with five parts, one per device: force sensor, robot, total power, camera and mocap. One beat from the conductor starts them, no two enter together, and each plays notes of a different length. Rhythm stands for synchronized timestamps and melody for high-fidelity recording." width="100%"></p>

**Rhythm** only works when every part counts the same beat. The conductor gives one beat, yet no two players ever enter at exactly the same instant, and each part keeps its own tempo. In an experiment the beat is the clock, a note's place in the bar is its timestamp, and the tempo is the sampling rate.

**Melody** is every part played true and written down in full. A blurred note or a missing inner voice, and the piece can never be heard again the way it was.

These are the skill's two first principles, in this order:

1. **Synchronized timestamps.** Nothing happens at exactly the same time. Every device starts and samples at its own moment, so a recording doesn't capture what happened. It approximates it. The skill makes that approximation as good as your question needs and tells you how good it is.
2. **High-fidelity recording.** Every signal is kept raw, at its own rate, true to what happened, and the conditions around it are written down as fully and as uniformly as possible. When you change something later, the earlier trials are still a reference, and a condition you didn't think to control can be pulled out of old recordings without running them again.

One habit follows from both: improve on site. Look at the data while the setup is still standing.

## Getting devices in sync

**The starting pistol** asks devices to start. **The clapperboard** gives you one event you can find in each recording. You need both ideas because a camera can deliver a frame long after it saw the event.

<p align="center"><img src="docs/figures/sync-principle.png" alt="Shared events mark the recordings. Start requests and first receipts show readiness. Panel 3 combines the two: the measured delay is removed and the overlap is kept. Filled and hollow points distinguish measured and interpolated values. The last panels compare primed and simultaneous start requests." width="100%"></p>

1. Log the start command and when each device first delivers data. Keep its original timestamps and sample counters.
2. Find a shared physical event in the recordings. Check whether the offset changes over time or between starts. A common computer clock alone cannot tell you when a buffered sample was taken.
3. **Combine the two.** The start request shows when each device became ready, and the shared event shows how far its times are off. Remove only that measured delay, in a separate copy, and keep the part where every device was recording. Report the uncertainty that remains. Matching the peaks by eye could erase the physical delay you want to measure.
4. Resampling alone leaves a timing offset in place. If the comparison needs a shared time grid, use the corrected overlap, keep gaps visible and distinguish measured points from interpolation.

For an **easy start**, request sensor recording and motion together when the earliest moments can be missed. For a **primed start**, get every sensor streaming first, then start motion and keep recording after it stops. Use this when you need a baseline or the onset itself.

See the [rate and latency check](robotics-experiment/references/rate-latency-test.md) and [sensors that send blocks](robotics-experiment/references/high-rate.md).

## How a session runs

Start with one checked trial. When the result answers your question, agree on the number of repeats, what needs resetting and when to stop. A reviewed script can work through that list, pausing after three trials for a look at the raw data. Whether you can step away depends on the equipment and the protections you have tested.

<p align="center"><img src="docs/figures/loop.png" alt="Session loop in four rows: ask, test, look, decide. Six dark boxes are decisions made by you. If the answer is no, change one thing and go round again." width="100%"></p>

Three habits hold it together:

- **Raw data first**: you see every channel, unfiltered, before any result
- **Two separate approvals**: "does the data look right?" and "does this answer your question?"
- **One change at a time**: each new protocol version says what changed and why

### The stages

Each stage is a small skill of its own, so you can start wherever you are. The hub skill holds the rules and sends the agent to the right one.

| Stage | Skill | What it does |
|---|---|---|
| 1 | [`exp-understand`](exp-understand/SKILL.md) | Finds out what you want to know, what you have and what you expect |
| 2 | [`exp-build`](exp-build/SKILL.md) | Picks a template, writes the protocol and a short script for you to review |
| | [`exp-sync`](exp-sync/SKILL.md) | Puts every device on one clock and measures how well. Works alone too |
| 3 | [`exp-test`](exp-test/SKILL.md) | Runs one trial and shows you all the raw data |
| 4 | [`exp-analyze`](exp-analyze/SKILL.md) | Plots what answers your question, compares it with what you expected, refines |
| 5 | [`exp-sweep`](exp-sweep/SKILL.md) | The script repeats an approved list of trials, for parameter sweeps and long runs |
| 6 | [`exp-yolo`](exp-yolo/SKILL.md) | The agent chooses the next trial itself. Only on request, behind strict limits and a kill switch |

### Keep your way of working

These three optional skills work at any stage. The usual `exp-*` install includes them. You can also call them directly.

| Ask in your own words | What the agent does |
|---|---|
| [`/exp-habits`](exp-habits/SKILL.md) “I prefer one question at a time and measurements in mm. Today only, give me a longer explanation.” | Follows today's request. Offers recurring choices as personal defaults for you to accept, change or forget. |
| [`/exp-template`](exp-template/SKILL.md) “Turn this press report into my usual blank plan. Keep the sketch first.” | Extracts your headings, comparison, measurements and review questions. Leaves the old sample, values and conclusions behind. |
| [`/exp-profile`](exp-profile/SKILL.md) “Export my confirmed habits, this template and the open question for soft-finger to lin.robotics-profile.json. Use lin as my alias.” | Writes a portable file. Ask for habits alone to leave the project and templates out. |

**On the next computer**, install the same skills, copy the JSON file privately and tell the agent “Use `lin.robotics-profile.json` for my soft-finger project. Where did we leave off?” It checks the file, brings back your preferences and asks about the next unresolved point. You can switch profiles on a shared computer. Changes travel when you export and copy a new file.

The [fictional example](robotics-experiment/assets/profile.example.json) and [format](robotics-experiment/assets/profile.schema.json) show what travels. Leave private data, local device settings and approvals on the original machine. Nothing starts on import.

### Not sure how to test it?

If you are unsure, the skill offers to search the literature first. It asks before searching when your topic is confidential, and uses an ordinary web search if `nature-literature-pipeline` is not installed. You get one page with links: how people usually collect this data, the typical relationship and values, and what the field compares on. Those become the expected result and starting protocol, and you choose what to copy or change. The search uses the `nature-literature-pipeline` skill, installed separately. See [literature-preflight.md](robotics-experiment/references/literature-preflight.md).

## You choose how much it does

This skill is a mindset for experimental design, written down so an agent can walk you through it. It helps you get started, design the experiment better, and bring the hand work down to the minimum, including the parts you assumed couldn't be synced or automated. Three levels of help:

- **Advise**: you write the code, or keep the tools you already use. The skill guides the design and tells you what could be triggered, automated, synced or recorded more easily
- **Build together**: the agent writes the script, you review it and run it
- **Run for me.** On the connected computer, the agent can start a reviewed script after you verify the [start conditions](robotics-experiment/references/safety.md#who-may-start-it) and approve that specific run.

You don't have to do things the way the skill describes. Take the advice you find useful and leave the rest. At every level you review the script that touches your hardware, and you keep the stop.

## Looking at the data

You see every raw channel first, at full length and without filtering. After you approve the recording, the skill suggests the plots most likely to answer your question.

- **Over time.** Plot angle, force or position against time. Check the clocks before comparing signals.
- **Force against displacement.** Compare loading and unloading at the same depth to see hysteresis. For rotation, plot torque against angle.
- **Trajectories.** Show a 2D path with equal scales, or a 3D path when you have reliable depth. Mark the start and direction.
- **Across trials.** Compare the repeats and check for drift with trial order.
- **What the data supports.** Decide which conclusions need more trials.

These aren't the only useful kinds. For figures you want to keep or publish, the skill hands over to `scientific-figure-making`.

## Three questions, three experiments

These are the kinds of question people bring, and where the skill takes each one.

| You ask | What gets set up | What you still do by hand |
|---|---|---|
| "I have an object and I want to know the force on it as it moves through sand. How does it behave?" | A stage or arm moves the object at a set depth and speed. A force sensor and a camera record under one script, which steps through the speeds and depths you approved | Level the sand between trials, until that is automated too |
| "I have a soft material. I want its bending stiffness, and how many cycles it takes to fail." | An Arduino, a load cell and a linear stage. The script bends the sample to a set displacement, logs the force, repeats, writes every cycle to disk as it goes, and stops when the force drops. A second camera watches | Mount the sample |
| "I want to know how my robot swims or runs, and how that changes with different parameters." | The script sends each parameter set to the robot, starts the cameras, records, and works through the list in mixed order | Put the robot back at the start |

In each case the first session is one trial, checked by you, before any repeats. Worked versions with wiring are in [examples.md](robotics-experiment/references/examples.md).

## What you can test

The skill asks what you control and what you measure, then starts from a matching template:

<p align="center"><img src="docs/figures/kinds.png" alt="Three kinds: motion-controlled test measuring force, moving robot with tracking and on-board sensors, and characterization of an object with camera and input." width="100%"></p>

The smallest version is a camera with start, trial, pause and end. See [camera-only.md](robotics-experiment/references/camera-only.md).

Each template becomes a protocol you own. A blank means the default, and you change a rule by saying so, for example "use five repeats". Safety and raw-data rules can be made stricter but not weaker.

## Safety

> [!WARNING]
> This skill doesn't replace training, lab rules or a safety officer.

Before anything is powered, the skill asks what can move, heat, spin, shine, burst or shock. The skill asks the safety questions you may not know to ask. It cannot see your setup and does not make it safe. These are things you build and test, for every hazard:

- The stop works without the program, and you test it first
- The equipment must reach a safe state if the program crashes or a data link fails. You build that in and test it
- You set the limits built into your equipment, such as safety planes and joint limits
- Nothing runs unattended until the whole gate is passed, and some hazards never do: see the hazard table

The hazard table is in [safety.md](robotics-experiment/references/safety.md). Experiments on people or animals need approval before any data is taken, and the agent never starts them.

## Start here

Copy the skill folders into your agent's skill directory:

```bash
git clone https://github.com/dli-sys/robotics-experiential-skill
cd robotics-experiential-skill
mkdir -p ~/.claude/skills
cp -r robotics-experiment exp-* scientific-figure-making ~/.claude/skills/
```


On Windows, in PowerShell:

```powershell
git clone https://github.com/dli-sys/robotics-experiential-skill
cd robotics-experiential-skill
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force robotics-experiment, exp-*, scientific-figure-making "$HOME\.claude\skills\"
```

The PowerShell lines have not been tried on a real machine yet.

Open a new session and call the skill by name. For example, try

> /robotics-experiment My Arduino prints a sensor reading and I have a webcam. I’ve never run an experiment. Where do I start?

The agent will ask a few short questions and suggest one test using what you have. Automatic selection was inconsistent in [earlier tests](CHANGELOG.md).

> [!NOTE]
> **Scope.** The skill is written mostly for robotics, especially soft robotics, mechanism design and locomotion. Its examples, device notes and hazard table come from there. It guides the experiment: planning, sync, recording, checking. It covers raw recordings, checks, plots and refinement. Export to training formats such as HDF5, ROS bags or robot-learning dataset layouts is outside its scope. It says little about designing the hardware itself, beyond a short note on [the test setup](robotics-experiment/references/setup-design.md). I'd like to extend it to other fields, which is why [interviews and feedback](#status) are welcome.

## Status

The skill works and is being improved. Suggestions are welcome.

- **Interviews wanted.** If your work is heavy on experiments, on robots or anything near them, I would like to hear how you run them and where the hours go. [Open an issue](https://github.com/dli-sys/robotics-experiential-skill/issues) to get in touch
- **More kinds of experiments.** The skill starts from robotics and mechanical setups. The plan is to extend it to other kinds of experiments, so tell me what yours looks like
- **Tried it on a real setup?** A [session report](https://github.com/dli-sys/robotics-experiential-skill/issues/new?template=session-report.md) is the most useful thing you can send
- **Suggestions and corrections.** A wrong device note, a missing hazard, a step that got in your way: [open an issue](https://github.com/dli-sys/robotics-experiential-skill/issues)

Tested in simulation only so far, not yet on real hardware; details are in the [changelog](CHANGELOG.md). The hazard and device notes come from general knowledge, so check your equipment's manual.

## What's inside

| Folder | Contents |
|---|---|
| [`robotics-experiment/SKILL.md`](robotics-experiment/SKILL.md) | The hub: rules, first principles, and the map of stages |
| `exp-*/` | Seven [stages](#the-stages) and three optional [personalization skills](#keep-your-way-of-working) |
| [`references/`](robotics-experiment/references) | 29 notes, read only when needed |
| [`assets/`](robotics-experiment/assets) | Protocol templates, example profile and JSON Schema |
| [`scientific-figure-making/`](scientific-figure-making) | Plotting sub-skill by Chen Liu |
| [`docs/`](docs) | The landing page (`index.html`) with its design kit and fonts, the figures on this page, and the scripts that draw them |
| [`robotics-experiment/evals/`](robotics-experiment/evals/README.md) | Six opening prompts with 48 checks, plus follow-up scenarios for data review, timing and automation |

## Credits and license

- This skill is inspired by [nature-skills](https://github.com/Yuan1z0825/nature-skills) by **Yuan Yizhe (袁一哲)** (Apache-2.0). The literature preflight uses the `nature-literature-pipeline` skill from that collection, whose listed author is Jiahao8595 (MIT). Neither is included here
- `scientific-figure-making` is by **Chen Liu**, from [figures4papers](https://github.com/ChenLiu-1996/figures4papers), under [CC BY-NC 4.0](scientific-figure-making/LICENSE). Commercial use of that folder needs the author's permission. See the [attribution](scientific-figure-making/ATTRIBUTION.md)
- This page was designed with the `frontend-design`, `impeccable-design-polish` and `writing-guidelines` skills from [OpenDesign](https://github.com/nexu-io/open-design). They aren't included here
- Everything else in this repository is under [CC BY-NC 4.0](LICENSE): free to use, share and adapt for personal and other non-commercial purposes, with credit. Commercial use needs my permission. This doesn't cover `scientific-figure-making/`, or the page design kit and fonts under `docs/`, which keep their own licences
