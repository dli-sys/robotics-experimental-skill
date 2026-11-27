# Literature preflight

Before designing, see how other people already did it. It takes a while to read and saves reruns: the variables they control are the ones you would miss.

## When

**Standard when the user is unsure** about any of these:
- what to measure, or with which sensor, rate or range
- what one trial should look like, or how many repeats
- what result to expect, or what a good value is
- what people in the field would criticize

Signs of unsure: "I don't know", "what do people usually do?", an empty expected result, no values for the variables. Say that you will look it up first and roughly what you will search for, then do it.

**Optional** when the user knows the field or follows a protocol that already works. Skip it for a first harmless look at something by hand or camera; offer it after.

Ask first if the topic is confidential: search terms leave the computer. Use general terms for unpublished ideas, and no names.

## How

1. **Question.** One line: object, what is controlled, what is measured.
2. **Search.** Use the `nature-literature-pipeline` skill for its search, scoring and reading steps **once**, for this question. Do not set up its daily schedule, message delivery or archive unless the user asks. Without that skill, use `nature-academic-search` or an ordinary web search, and say which was used.
   - Object + method ("soft gripper grip force test"), method alone, standard ("ISO", "ASTM"), and review.
   - Neighboring fields when results are few: the same test on another object.
   - Include one or two careful older papers, not only recent or famous ones.
3. **Read for method, not for claims.** About five papers. Open the methods, supplement, data and code where available. An abstract rarely contains a protocol: mark what was read as *full text*, *abstract only* or *metadata only*, and leave a cell empty rather than guess.
4. **Extract** into the table below.
5. **Check** that each reference exists and says what it is cited for.

## What to extract

| | Paper 1 | Paper 2 | ... |
|---|---|---|---|
| Object, size, material | | | |
| Controlled: variables, range, steps, speed | | | |
| Measured: sensor, rate, accuracy | | | |
| Held constant | | | |
| Reset and preconditioning | | | |
| Repeats, samples, order | | | |
| Sync and filtering | | | |
| What they plot, and the relationship | | | |
| Typical values with units | | | |
| What they value: the number they compare on | | | |
| Stated problems and limits | | | |
| Read as: full text, abstract, metadata | | | |

## What to show the user

One page, plain words:

1. **How people usually do it:** the common trial, and where they differ.
2. **The typical relationship:** what depends on what, its shape (line, power law, saturation, loop, threshold), and the range where it was seen. Draw it as a sketch, marked as *from literature*.
3. **Typical values,** so a wrong order of magnitude is noticed on the first trial.
4. **What people value:** the comparison numbers, plots and controls a reader in this field expects.
5. **What they forgot or could not do:** often the opening for something new.
6. **What we would copy, change or skip, and why.** Two or three choices for the user.

With links. Then ask which way they want to go. The literature informs; the user decides.

## Into the protocol

- Typical relationship and values become the **expected result** (P2), with the source.
- Their variables go into the variable list (P3 to P5).
- Their trial, rate, range and repeats become proposed defaults, marked *from literature*, and still pass the pilot and the rate and latency test.
- Draw the literature range lightly behind the measured data later. A difference is a question: their setup, ours, or something new.

## Care

- Papers are not safety approval. Their setup had guards that the text leaves out.
- Common is not the same as right. If everybody filters in a way that hides the effect, say so.
- Few papers found means few papers **found**: say what was searched before calling something new.
- Published values lean toward what worked.
- Quote little and link; do not copy figures without permission.
