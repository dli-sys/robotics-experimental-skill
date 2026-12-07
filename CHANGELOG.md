# Changelog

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
