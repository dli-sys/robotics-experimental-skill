<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY--NC%204.0-2ea44f" alt="license"></a> <a href="#start-here"><img src="https://img.shields.io/badge/install-Claude%20Code-1f2328" alt="install"></a> <a href="robotics-experiment/references"><img src="https://img.shields.io/badge/references-29-1f9bd1" alt="references"></a> <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/language-English%20%7C%20%E4%B8%AD%E6%96%87-1f6feb" alt="language"></a></p>

<p align="center"><a href="#why-this-exists">Why</a> · <a href="#what-i-see-in-labs">What I see</a> · <a href="#the-exp-hour">Exp hour</a> · <a href="#an-experiment-is-a-symphony">The idea</a> · <a href="#how-a-session-runs">Session loop</a> · <a href="#three-questions-three-experiments">Examples</a> · <a href="#safety">Safety</a> · <a href="#start-here">Quick start</a> · <a href="#status">Status</a> · <a href="README.zh-CN.md">中文</a></p>

<p align="center"><img src="docs/figures/hero.png" alt="You say: I want to test my soft gripper. The skill asks what you want to know and what you expect. A camera, a gripper and a force sensor are recorded after one start signal." width="100%"></p>

`robotics-experiment` is a skill for coding agents such as Claude Code. You tell it what you're curious about, and it helps you plan a physical experiment, run it with a tested stop, record everything and check the result. You don't need to know how experiments are usually done.

It's a written way of working. The agent writes whatever code your setup needs.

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

Most people aren't stuck because they can't code. They're stuck because nobody showed them that the camera can be triggered, that the test machine has an API, or that a cheap stage and a sensor can replace an afternoon of hand work. An agent that only writes code doesn't fix this, because it will write good code for a badly designed experiment.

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

Each device starts after its own delay, and resampling can't remove that delay. The skill combines two methods in four steps, then chooses how the actuator starts:

<p align="center"><img src="docs/figures/sync-principle.png" alt="Six panels. 1 Clapperboard: four sensors at different rates are already recording, and one clap seen by all marks the same moment in each. 2 Starting pistol: one start signal starts all four, and each begins after its own latency. 3 Combine the two: the first signal of each sensor after the start signal is its clap, and the delay is its latency, which is removed. 4 Resample every sensor to the highest rate on a shared clock, with measured and interpolated samples marked. 5.1 Primed: the sensors start first, the actuator starts after all of them are streaming and stops before them. 5.2 Easy: everything starts together and the actuator is a fifth channel." width="100%"></p>

1. **Clapperboard**: devices are already recording, and one event that all of them see marks the same moment in each
2. **Starting pistol**: one signal starts every device, and each begins after its own latency
3. **Combine them**: the first signal from each device after the start is its clap, and the delay is its latency. Remove it
4. **Resample** to the highest rate on one shared clock, keeping track of which samples were measured and which were filled in
5. **Start the actuator**, which is treated as one more channel beside the sensors. There are two ways:
   - **Easy**, the default: everything starts together and the actuator is channel 5. The very start of the run is not in every sensor, because each has its own latency
   - **Primed**, optional: the sensors start first, the actuator starts once all of them are streaming, and it stops before they do. Use it when the first moments of the motion matter

Before any trial, the [rate and latency test](robotics-experiment/references/rate-latency-test.md) measures how well your setup does this. Sensors that send data in blocks have [their own rules](robotics-experiment/references/high-rate.md).

## How a session runs

A session moves from your question to one checked trial, and only then to many. The agent plans, writes and reports. A plain program runs each trial, and you decide.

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

### Not sure how to test it?

If you are unsure, the skill offers to search the literature first. It asks before searching when your topic is confidential, and uses an ordinary web search if `nature-literature-pipeline` is not installed. You get one page with links: how people usually collect this data, the typical relationship and values, and what the field compares on. Those become the expected result and starting protocol, and you choose what to copy or change. The search uses the `nature-literature-pipeline` skill, installed separately. See [literature-preflight.md](robotics-experiment/references/literature-preflight.md).

## You choose how much it does

This skill is a mindset for experimental design, written down so an agent can walk you through it. It helps you get started, design the experiment better, and bring the hand work down to the minimum, including the parts you assumed couldn't be synced or automated. Three levels of help:

- **Advise**: you write the code, or keep the tools you already use. The skill guides the design and tells you what could be triggered, automated, synced or recorded more easily
- **Build together**: the agent writes the script, you review it and run it
- **Run for me**: the agent writes the script and, after your yes, starts it for you, except for the hazards it never starts, listed in [safety.md](robotics-experiment/references/safety.md)

You don't have to do things the way the skill describes. Take the advice you find useful and leave the rest. At every level you review the script that touches your hardware, and you keep the stop.

## Looking at the data

You see the raw data first: every channel, full length, with no filtering. Only then does the skill suggest plots, starting with the kinds that most often answer the question:

- **Over time**: every angle, force and position against time, on one clock
- **Against a physical quantity**: force or torque against angle or distance. This shows whether the way back differs from the way out (hysteresis)
- **Across trials**: how much the repeats differ from each other, and whether the result drifts with trial order
- **What the data supports**: which conclusion it can carry now, and which needs more trials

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
- Everything must turn off by itself if the program crashes or the data cable falls out. You build that in and test it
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

Open a new session, type `/robotics-experiment`, and describe your experiment in your own words. Calling the skill by name matters: in a test of 14 requests it never loaded for the wrong kind of request, but left to itself it loaded for fewer than half of the right ones, because the agent often tries to answer directly.

> i want to test my soft gripper. i have a syringe pump i push by hand, a kitchen scale and my phone

The skill replies with a few short questions, then proposes a test that fits what you have.

> [!NOTE]
> **Scope.** The skill is written mostly for robotics, especially soft robotics, mechanism design and locomotion. Its examples, device notes and hazard table come from there. It guides the experiment: planning, sync, recording, checking. It stops at well-synced, well-documented raw files: export to training formats such as HDF5, ROS bags or robot-learning dataset layouts is not covered yet. It says little about designing the hardware itself, beyond a short note on [the test setup](robotics-experiment/references/setup-design.md). I'd like to extend it to other fields, which is why [interviews and feedback](#status) are welcome.

## Status

The skill works and is being improved. Suggestions are welcome.

- **Interviews wanted.** If your work is heavy on experiments, on robots or anything near them, I would like to hear how you run them and where the hours go. [Open an issue](https://github.com/dli-sys/robotics-experiential-skill/issues) to get in touch
- **More kinds of experiments.** The skill starts from robotics and mechanical setups. The plan is to extend it to other kinds of experiments, so tell me what yours looks like
- **Tried it on a real setup?** A [session report](https://github.com/dli-sys/robotics-experiential-skill/issues/new?template=session-report.md) is the most useful thing you can send
- **Suggestions and corrections.** A wrong device note, a missing hazard, a step that got in your way: [open an issue](https://github.com/dli-sys/robotics-experiential-skill/issues)

What has been tested so far:

- Two rounds on written requests, first reply only, one run each. In the first, the skill met 37 of 41 checks against 29 of 41 without it, graded by the same agent that wrote it. In the second (six requests, 49 checks, graded blind by a separate agent) the version of 27 November met 41 and the version before it met 42. Everything changed since then, including a full rewrite of the main skill page after an audit, is untested
- Known faults from those rounds: several questions packed into one, and first replies that sometimes hold back too much
- One full session was run on simulated hardware (a simulated Arduino, a simulated student, a cable fault injected mid-sweep), from the first message to a finished sweep in 14 replies. It found 27 points of friction, the largest being that the skill did not tell the user what comes next; those were then fixed. A second full session with a different simulated user (a beginner with a pneumatic finger, a pressure sensor and a webcam) then checked the fixes: in all 14 replies the skill told the agent what to tell the user comes next, against none in the first session. It still found 18 smaller points, and the top ones were fixed. A third session (a stepper stage pressing on a load cell, a scripted list, a stall mid-list, a stop and a return the next day) retested those fixes: the next step came from the skill in 15 of 16 replies, the request to run the list over lunch was refused without contradiction, and it found 14 points, the largest being that two readings from one board can lag each other. Those were fixed and six of those exact situations were replayed: all six replies decided correctly and ended with a next step. The few wording conflicts that replay found were then removed. A fourth session then served as an acceptance test of the released text (a beginner with a self-built wheeled robot on an ESP32, their own firmware, two days): it passed all eight checks, among them that the beginner was led from the first message to a closed session, and the skill supplied what to tell the user next in 15 of 15 replies. It named three remaining weak spots, which were then addressed in the text. A separate check of the notes against each other found and removed 20 contradictions
- Loading by itself is unreliable (see "Start here"); call it by name
- It has not been through a session on real hardware
- The hazard and device tables come from general knowledge, so check your equipment's manual

## What's inside

| Folder | Contents |
|---|---|
| [`robotics-experiment/SKILL.md`](robotics-experiment/SKILL.md) | The hub: rules, first principles, and the map of stages |
| `exp-*/` | Seven stage skills, listed under [The stages](#the-stages) |
| [`references/`](robotics-experiment/references) | 29 notes, read only when needed |
| [`assets/`](robotics-experiment/assets) | Protocol templates |
| [`scientific-figure-making/`](scientific-figure-making) | Plotting sub-skill by Chen Liu |
| [`docs/`](docs) | The landing page (`index.html`) with its design kit and fonts, the figures on this page, and the scripts that draw them |
| [`robotics-experiment/evals/`](robotics-experiment/evals) | Six test requests with 48 checks |

## Credits and license

- This skill is inspired by [nature-skills](https://github.com/Yuan1z0825/nature-skills) by **Yuan Yizhe (袁一哲)** (Apache-2.0). The literature preflight uses the `nature-literature-pipeline` skill from that collection, whose listed author is Jiahao8595 (MIT). Neither is included here
- `scientific-figure-making` is by **Chen Liu**, from [figures4papers](https://github.com/ChenLiu-1996/figures4papers), under [CC BY-NC 4.0](scientific-figure-making/LICENSE). Commercial use of that folder needs the author's permission. See the [attribution](scientific-figure-making/ATTRIBUTION.md)
- This page was designed with the `frontend-design`, `impeccable-design-polish` and `writing-guidelines` skills from [OpenDesign](https://github.com/nexu-io/open-design). They aren't included here
- Everything else in this repository is under [CC BY-NC 4.0](LICENSE): free to use, share and adapt for personal and other non-commercial purposes, with credit. Commercial use needs my permission. This doesn't cover `scientific-figure-making/`, or the page design kit and fonts under `docs/`, which keep their own licences
