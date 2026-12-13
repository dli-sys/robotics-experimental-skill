# Changelog

## Unreleased

- Add three optional skills for [learning personal preferences](exp-habits/SKILL.md), [extracting experiment templates](exp-template/SKILL.md) and [moving profiles between computers](exp-profile/SKILL.md). A versioned JSON file can carry selected defaults, blank plans and one optional project handoff. Device state and permissions stay local.

- Start with an Arduino and webcam. Ask what the user hopes to learn, what they already have and what they expect. Work through one press together, including what to do when the camera misses the measurement.
- Show all raw channels, frames, gaps and recording checks. Wait for approval before comparing results. Ask whether the plot answers the question before changing the test or proposing repeats.
- Distinguish a start command, first data arrival and an event shared by the sensors. Check the logging program, correct only measured offsets and keep the original recordings.
- Separate automatic recording from automatic motion. Agree on a bounded list, pause for review after three repeats and keep interrupted trials.
- Add [conversation rehearsals](robotics-experiment/evals/README.md) for a hand press, missing data, tracking and interrupted runs. Testing used simulated replies and synthetic recordings only. Real hardware and automatic skill selection remain unverified for this revision.

The profile rehearsal used two isolated folders and fresh chats. The second chat restored a fictional user's Chinese preferences, template and open question. Its full re-export matched the first file byte for byte. A separate habits-only export left out the project, template and a removed preference.

The six first replies at `8b73d89` met 38 of 48 checks. Three drafts met 43, 45 and 47 respectively. Each round used one simulated reply per prompt and a separate agent scored the unchanged checks. A baseline writer saw grader filenames for three prompts. This small development exercise used the same prompts to guide edits, so the figures describe those replies only. The last timing reply left implicit that resampling preserves offsets. The text now says so explicitly. The scores predate that clarification.

## v0.1.0 (2026-12-07)

First tagged version. Tested in simulation only; not yet run on real hardware.

- A hub skill, `robotics-experiment`, and seven stage skills: understand, build, sync, test, analyze, sweep, and agent-chosen trials.
- 29 reference notes and five protocol templates.
- The workflow: size the request first; every stage ends with something to look at, then one offer; every reply says what comes next; every session is closed with a note.
- Two first principles: synchronized timestamps and high-fidelity recording. Score kept in exp hours.
- One list of what the agent never starts, shared by the hub, the safety note and the protocol card.
- README in English and Chinese, and a landing page in `docs/`.
- Licence: CC BY-NC 4.0. Versions up to commit 834f865 were released under MIT.

Testing behind this version: four full sessions on simulated hardware (the last passed eight of eight acceptance checks), a technical fact-check, a safety review, and a consistency check of the notes.

Known limits: no session on real hardware; the skill loads by itself for fewer than half of suitable requests, so call it with `/robotics-experiment`.
