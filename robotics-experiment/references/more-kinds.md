# More kinds of experiment

The three in [kinds.md](kinds.md) have full templates. These do not yet. Use the base protocol plus the row here, and build a template with the user when a kind comes up twice ([new kind](../assets/protocol-new-kind.md)).

Two questions are separate, and a real experiment answers both:
- **Kind:** what is controlled, and what is measured?
- **Design:** how are the trials compared?

## Other kinds

| Kind | Control | Measure | Hard part | Must record |
|---|---|---|---|---|
| **4. Task performance** (grasping, assembly, navigation, rescue) | Task, objects, start states | Success, time, errors, retries | What counts as success; tiring of tuning to the test set | Definition of success before starting; every failure with video; objects and start poses, some kept unseen until the end |
| **5. Dynamics and control** (system identification, tracking, disturbance) | Reference signal, disturbance, controller | Response, error, bandwidth, stability margin | Exciting the system without breaking it; delay inside the loop | Command and response on one clock; controller version and gains; saturation; loop timing |
| **6. Sensing and perception** (calibration, accuracy, datasets) | The truth: known positions, loads, scenes | What the sensor says | The reference must be several times better than the sensor | Reference and its accuracy; lighting, temperature; order, up and down; labels and who made them |
| **7. People** (exoskeleton, teleoperation, haptics, shared control, user study) | Condition the person meets | Performance, body signals, opinion | People learn, tire, guess and differ | Ethics approval and consent; order balanced across people; practice; anonymous IDs; stop by the person at any time |
| **8. Learning on hardware** (demonstrations, reinforcement learning, policy tests) | Policy, data, seed | Return, success, data needed | Training and test mixing; resets; luck of the seed | Data and code version of every policy; seeds; fixed test protocol; all runs, not the best one |
| **9. Endurance and failure** | Load or cycles | When and how it degrades or fails | Long, often alone; failure is the data | Periodic identical check-up; first sign of change; photos; failure recorded by two devices |
| **10. Field** (outdoors, real sites) | Little | Everything | Conditions cannot be repeated | Weather, ground, light, place, time; permission; what was not planned; a reference run at the start and end |
| **11. Many robots** (swarm, team, docking) | Number, rules, links | Group outcome, each member | Many clocks; messages lost; one fault spreads | One clock per robot tied to a common one; message log both ends; who was replaced |
| **12. Flow and environment imaging** (fluid, granular, smoke, terrain) | What moves in it | What the environment does | Seeing it: light, seeding, depth, file size | Exposure, calibration image, seeding, trigger to motion, empty run |
| **13. Making** (printing, casting, assembly settings) | Process settings | Properties of the result | Result comes later; batches differ | Every setting, material batch, machine state, position on the plate, sample ID that follows the part |
| **14. Model or simulation check** | Same input to model and hardware | Difference | Fitting on the data used to judge | Parameters fixed before the test; separate data for fitting and checking; measurement uncertainty |
| **15. Living things** (animals, plants, tissue) | Stimulus or device | Response | Variation, welfare, time of day | Approval first; individual, age, condition; randomization; scoring without knowing the condition |

Several at once: [combine.md](combine.md).

## Designs: how trials are compared

Any kind can use any of these.

| Design | Use when | Watch |
|---|---|---|
| **Sweep** | How does the output depend on one thing? | Enough points where it bends; up and down |
| **Grid or map** | Two or three things together | Grows fast; repeat a few cells |
| **Screening** | Many suspects | Finds the few; confirm them after |
| **A against B** | Which is better? | Alternate or mix; same conditions; enough repeats |
| **Ablation** | Which part matters? | Remove one at a time **and** put back; timing as well as presence |
| **Before and after, dose** | Does a change act, and how much? | A control that gets no change |
| **Endurance** | How long does it last? | Same check-up at fixed counts |
| **Benchmark** | Compare with others | Same protocol, same objects, report all trials |
| **Adaptive** | Search for the best setting | Never judge the winner on the data that found it |
| **One-off demonstration** | Show that it can happen | Say how many tries; do not call it a rate |

## When none fits

1. What do we control? What do we measure? What else could change the result?
2. What does one trial look like, and how does it end?
3. Who or what resets, and how do we know it worked?
4. What is the worst that can happen?
5. Which existing kind is nearest, and what is different?

Write the answers in [protocol-new-kind](../assets/protocol-new-kind.md). The base protocol still applies in full.

## People and animals

Experiments on people or animals need approval from the responsible board, and people need to agree, **before** any data is taken, including pilots and including yourself or labmates where the rules say so. The skill helps to prepare; it does not start, and does not judge that approval is unnecessary. Data about people is stored without names, and video of them only with their agreement.
