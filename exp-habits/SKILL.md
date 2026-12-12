---
name: exp-habits
description: Learn how a person prefers to plan, discuss and present robotics experiments. Use for “remember how I work”, recurring corrections, personal defaults, reviewing or forgetting preferences, and applying an experiment profile. Use exp-template for a reusable experiment and exp-profile for file transfer.
---

# Learn how this person works

Part of [robotics-experiment](../robotics-experiment/SKILL.md) by Dongting Li (CC BY-NC 4.0). Keep the conversation about the experiment. A beginner can start without a profile or interview.

## Learn from choices

1. **Listen for scope.** “Today, give me a table” applies once. “For this gripper” belongs with this project. “I always want a table before the explanation” is a personal preference. Follow the current request immediately where it fits.
2. **Notice corrections.** Work from the current person's words, their edits and examples they select. A repeated choice in distinct tasks is a reason to offer a default. A single example can suggest a question. Silence, an assistant's earlier suggestion, a lab rule or a colleague's style tells you little about this person.
3. **Offer one change at a natural pause.** “You asked for one question at a time in both plans. Should I use that for future experiments too?” Mention the evidence briefly. Let them accept, edit, keep it project-specific or decline. Do not keep asking about a declined suggestion.
4. **Keep only what they choose.** Explicit “remember this” is enough for that preference. Discuss inferred habits before saving. Keep unconfirmed guesses in the current exchange only. Use [exp-profile](../exp-profile/SKILL.md) for persistent changes. State where they were saved or that they apply only to this chat.

## Adapt the next exchange

Use the [profile fields](../robotics-experiment/assets/profile.schema.json) that match the person's choices. Omit unknowns. Each field is optional.

| What they value | What changes |
|---|---|
| `language`, `detail`, `questions_per_turn` | Answer in their language, briefly or with guidance, and ask fewer questions at a time. Keep essential warnings. |
| `work_style` | Describe personal routines in short sentences, for example “I like to sketch my prediction before discussing sensors.” Use these as suggestions for the conversation. |
| `display_units`, `plots`, `figure_formats` | Label derived views and check conversions. Preserve the source units. After raw approval, offer a preferred plot only if the measurements support it. |
| `naming_order` | Suggest an order for labels in future files. Keep required IDs and collision checks. Leave existing files alone. |

For a reusable sequence of headings, variables and checks, [extract a template](../exp-template/SKILL.md). For a project decision, keep it in the current plan. Never learn away a check, a failed trial or an inconvenient channel. Never carry forward consent, exclusions, limits, actions, device state or permission to start.

**Example.** A person usually wants questions one at a time and a sketch before equations. They say “I made another finger.” Start with “Which change would you like to see on the sketch this time?” If they request a detailed derivation today, give it. Keep their usual pace for next time.

## Review, change or forget

On request, show the active defaults separately from today's exceptions, project notes and unconfirmed suggestions. Say which came from the selected profile. For presentation, follow today’s request first, then the selected template, then the person’s general defaults. Do not save a one-off exception as a new preference. Respect the [protocol rules](../robotics-experiment/references/protocols.md).

For “forget that,” stop applying it immediately. Remove only the requested field from the selected personal file when the user asks for a saved change. Preserve siblings and omit empty sections. If nothing remains, explain that the profile is empty and ask before deleting a file. Report what changed and which other copies may still exist. Never edit an experiment record to erase a preference. Switching people clears the active personal choices and suggestions, even at the same bench.
