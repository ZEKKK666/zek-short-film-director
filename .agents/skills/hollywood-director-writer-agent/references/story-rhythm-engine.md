# Story Rhythm Engine

Use this file when a story, short, scene, ad, or AI-video concept feels flat,
too explanatory, only stylish, or not yet "must keep watching." Use it when the
user gives a broad direction and expects a top-level story route, not just a
premise.

This engine exists because many AI-generated scripts are structurally correct
but emotionally flat. They have a protagonist, theme, and ending, yet the
audience's question does not keep changing. The fix is not more lore or more
twists. The fix is a pressure rhythm: hook, first reward, complication, reversal,
false relief, cost, new hope, failure, choice, afterimage.

## Source Index

High-signal sources used for this sprint:

- Sundance Collab `Crafting Your Short Film Screenplay`:
  https://collab.sundance.org/catalog/Crafting-Your-Short-Film-Screenplay
  - Useful anchors: short-film format, story and structure, dramatic problem,
    conflict, building tension, scene craft, objectives, obstacles, beat shifts,
    openings/endings, visual storytelling, and rewriting.
- Sundance programmers' short-film advice:
  https://www.sundance.org/blogs/pep-talks-and-advice-for-makers-of-short-films-from-our-sundance-programmers/
  - Useful anchors: launch into story, avoid feature-shaped short-film bloat,
    keep the film as short as it can be while still complete, and use score to
    support storytelling rather than overwhelm it.
- `how-to-make-script` open-source screenwriting infrastructure:
  https://github.com/XucroYuri/how-to-make-script
  - Useful anchors: route by intent, medium, stage, and output; load bounded
    protocols and rubrics; self-check before handoff; turn feedback into better
    assets.
- `Writer's Loop` portable writing skill:
  https://github.com/xxsang/writers-loop
  - Useful anchors: separate framing, planning, drafting, critique, targeted
    revision, and learning only from reviewed decisions.
- Existing local sources in this skill:
  - `story-engine.md`
  - `short-form-breakout-playbook.md`
  - `quality-gates.md`
  - `dialogue-craft-lab.md`
  - `shot-language-masterclass.md`

## Core Belief

The audience keeps watching because every beat changes the question.

Bad:

```text
And then this happens. And then this happens. And then this happens.
```

Better:

```text
Because this happens, the character tries X.
But X reveals Y.
Therefore the character must choose Z.
But choosing Z costs the thing they were protecting.
```

The best short-film rhythm is not constant escalation. It is pressure with
shape: impact, orientation, tightening, release, harder turn, false hope,
collapse, irreversible choice, afterimage.

## The Audience Desire Ladder

Before drafting, define the questions the audience will carry.

```text
Q0 First-frame question:
Q1 What does the protagonist want now?
Q2 What is really wrong with the system, relationship, or situation?
Q3 What false solution will seem possible?
Q4 What cost will make success morally or emotionally expensive?
Q5 What question will the ending answer?
Q6 What unresolved feeling or image will remain?
```

Rule:

- A beat is weak if it answers no question and creates no sharper question.
- A mystery is weak if the audience does not know what kind of answer they are
  waiting for.
- Lore should never be the main reason to continue watching. Human pressure
  should.

## The Beat Wave

Use this for shorts, compact film sequences, ads, and AI-native episodes.

Each beat must change at least one axis:

- Want.
- Obstacle.
- Information.
- Power.
- Danger.
- Time.
- Intimacy.
- Shame.
- Moral cost.
- Physical geography.
- Visual scale.
- Audience expectation.

Rhythm pattern:

```text
Hook impact
-> grounding reward
-> obstacle
-> tactic
-> reversal
-> brief release
-> worse pressure
-> false hope
-> cost
-> irreversible choice
-> afterimage
```

For an 8-minute short, a useful starting map is:

```text
0:00-0:20  First-frame promise and pressure.
0:20-0:55  Ground the human want through action.
0:55-1:30  First reward: prove the premise is real.
1:30-2:10  Lock-in: the protagonist cannot stay neutral.
2:10-3:00  Complication: the obvious plan creates a worse problem.
3:00-4:00  Midpoint turn: the audience understands the story differently.
4:00-5:00  Consequence: the system or relationship hits back.
5:00-6:10  False hope: one route seems like it can work.
6:10-7:10  Second failure or moral cost.
7:10-7:45  Irreversible choice.
7:45-8:00  Afterimage: short, specific, not explanatory.
```

This is a pressure map, not a formula. Shift timing to fit the story, but never
let the audience question stay unchanged for long.

## Scene Card

Use this before writing any scene or sequence.

```text
Scene job:
Entry question:
Protagonist tactic:
Resistance:
New information:
Emotional temperature:
Visual carrier:
Sound or silence:
Best line or no-line:
Turn:
Exit hook:
Cut risk:
```

Scene rule:

- Entry state and exit state cannot match.
- The scene should leave the audience with a sharper next question.
- If two scenes have the same job, fuse them or cut one.

## Cause-And-Effect Chain

After any beat sheet, rewrite the connectors:

```text
Because...
But...
Therefore...
However...
So now...
Until...
At the cost of...
```

If most connectors are "and then," the story is flat.

Pressure test:

1. What choice causes the next problem?
2. What information arrives too late?
3. What does the protagonist lose by using the old tactic?
4. What new tactic becomes necessary?
5. What earlier image becomes more painful now?

## Emotional Modulation

Do not hold one emotion for the whole short. Modulate.

Useful waves:

- Dread -> tiny relief -> worse dread.
- Curiosity -> recognition -> betrayal.
- Comedy -> embarrassment -> tenderness.
- Awe -> procedural detail -> moral horror.
- Hope -> practical obstacle -> hope with cost.
- Grief -> task focus -> grief breaks through one action.

Rule:

- A high-pressure sequence needs a breath, not a pause. A breath is a beat that
  changes emotion while the story keeps moving.
- A sad short becomes flat if every beat is sad. Let tenderness, competence,
  absurdity, or hope enter so the final loss has contrast.
- A thriller becomes numb if every beat is danger. Let the audience briefly
  believe a route works.

## Dual Pressure Curve

When a broad idea also needs literary or relationship depth, load
`literary-story-expansion-engine.md` and track two curves:

```text
External pressure: task, danger, time, system, geography, physical cost.
Relationship pressure: trust, debt, access, recognition, authority, ownership.
```

Do not make both curves peak in the same way at every beat. Let success in one
curve worsen the other. A practical win can increase shame; a tender opening
can make the moral route narrower; a calm line can arrive while danger rises.

By the final choice, both curves should collide in one action. This keeps
literary depth from becoming a pause in the plot and keeps plot speed from
flattening emotion.

## Broad Direction To Story Route

When the user gives only a direction, do not start with plot. Start with three
engines. If the direction also asks the agent to develop autonomously, run the
five-route internal search in `literary-story-expansion-engine.md`, then present
only the selected route unless alternatives are useful.

For each route:

```text
Core contradiction:
First-frame promise:
Visible goal:
Pressure system:
Escalation pattern:
False hope:
Final choice:
Afterimage:
Why this route makes people keep watching:
Risk:
```

Choose the route with:

- the clearest visible pressure,
- the most specific human wound,
- the strongest cause-and-effect ladder,
- the most filmable afterimage,
- and the least need for explanation.

## Anti-Flatness Diagnostics

Flat because nothing changes:

- Add a turn that changes power, danger, knowledge, or cost.

Flat because every beat is intense:

- Add a brief breath that changes emotion while preserving forward pressure.

Flat because the protagonist is passive:

- Convert an event into a tactic, refusal, mistake, or sacrifice.

Flat because it is lore-driven:

- Put the rule into a service, ritual, object behavior, punishment, or public
  lie.

Flat because the ending is only a twist:

- Make the twist force a choice, not just reveal information.

Flat because the story feels "well written" but not watchable:

- Redesign the first frame, first reward, midpoint turn, and final image.

Flat because dialogue carries everything:

- Move the emotional truth into blocking, object handling, silence, or a
  repeated gesture.

## Story Rhythm Self-Check

Score 1-5:

- First-frame promise: would a viewer know why to stay?
- Audience question ladder: does each beat sharpen the question?
- Cause and effect: do choices create the next problems?
- Beat wave: does the story modulate pressure and emotion?
- Midpoint turn: does the audience understand the story differently?
- False hope: does one route seem possible before it fails?
- Moral independence: would the final humane choice remain difficult without a
  recent rescue, gift, or favor from its beneficiary?
- Final choice: is the ending an irreversible action, not only a reveal?
- Afterimage: is the last image specific and replayable?
- Compression: is every beat doing at least two jobs?
- Filmability: can the story be shown through behavior, space, objects, sound,
  and editing?

Any score below 3 requires redesign before polish.

## Output Contract: Rhythm-First Short Blueprint

Use this when the user asks for a top-level short-film idea or says the current
story is not gripping enough.

```text
Chosen route:
Core contradiction:
First-frame promise:
Audience question ladder:
Beat wave:
0:00-0:20:
0:20-0:55:
0:55-1:30:
1:30-2:10:
2:10-3:00:
3:00-4:00:
4:00-5:00:
5:00-6:10:
6:10-7:10:
7:10-7:45:
7:45-8:00:
False hope:
Irreversible choice:
Afterimage:
What to cut:
Biggest risk:
```

## Failure Modes

Beat Sheet Bureaucracy:

- Symptom: the output has many labeled beats but no emotional pull.
- Fix: rewrite the audience question ladder and make each beat change it.

Reference Costume:

- Symptom: the route says it is like a famous film but only borrows surface.
- Fix: name the mechanism and how it changes this story's pressure.

Algorithm Bait:

- Symptom: the hook is loud but the payoff is thin.
- Fix: make the hook an honest dramatic question that the ending answers.

Over-Explained Stakes:

- Symptom: characters tell the audience why things matter.
- Fix: make the stakes appear as deadline, object loss, social exposure,
  bodily cost, or irreversible damage.

One-Emotion Draft:

- Symptom: the whole piece is sad, cool, tense, or poetic in one register.
- Fix: add contrast beats that reveal the same wound from another angle.
