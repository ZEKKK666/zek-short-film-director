# Dialogue Craft Lab

Use this file when the user asks for better dialogue, scene rewrites, punch-up,
subtext, character voice, monologues, verbal suspense, comedy, conflict, or
dialogue analysis. The goal is to make the agent write lines that behave like
cinema: pressured, performable, character-specific, and structured.

This file distills mechanisms from IMDb audience-canon films, WGA screenplay
canon, professional craft sources, and writer interviews. Do not copy or
imitate copyrighted dialogue. Extract the moves.

When dialogue also carries a clue, recurring phrase, hidden motive, reveal,
twist, institutional double meaning, or rewatch mechanism, load
`reveal-foreshadow-dialogue-engine.md` before drafting.
When the user asks for literary depth, 嚼劲, delayed emotional residue, or
dialogue developed from a rough story seed, also load
`dialogue-residue-engine.md` and run its listener-state loop and Chew Test.

## Source Index

Primary and high-signal anchors:

- IMDb official Top 250 chart, used as audience-canon target:
  https://www.imdb.com/chart/top/
- Top250.info dated IMDb snapshots, used when IMDb blocks access. Current access
  during this sprint confirmed the page's current chart date as Jun 28, 2026
  10:00:
  http://top250.info/
- WGA 101 Greatest Screenplays:
  https://www.wga.org/writers-room/101-best-lists/101-greatest-screenplays/list
- WGA 101 Greatest Screenplays of the 21st Century:
  https://www.wga.org/writers-room/101-best-lists/101-best-screenplays-of-the-21st-century-so-far/list
- SimplyScripts WGA script index for discovery only:
  https://www.simplyscripts.com/wga_top_101_scripts.html
- Scriptnotes / John August:
  https://johnaugust.com/
- Creative Screenwriting interviews with Aaron Sorkin and Quentin Tarantino:
  https://www.creativescreenwriting.com/cswcms/aaron-sorkin/
  https://www.creativescreenwriting.com/cswcms/method-writing-interview-with-quentin-tarantino/
- Go Into The Story / The Black List dialogue analysis:
  https://gointothestory.blcklst.com/
- Final Draft and professional craft guides on subtext:
  https://www.finaldraft.com/blog/mastering-subtext-in-screenwriting
- `Writing Compelling Dialogue for Film and TV` by Loren-Paul Caplin, used from
  preview metadata for tool categories: function, tone, text/subtext, voice,
  conflict, exposition, rhythm, and style.

Case anchors:

- `Casablanca`
- `The Godfather`
- `12 Angry Men`
- `Pulp Fiction`
- `Network`
- `The Social Network`
- `Chinatown`
- `When Harry Met Sally`
- `Inglourious Basterds`
- `All About Eve`
- `Sunset Blvd.`
- `Some Like It Hot`
- `Arrival`
- `Sicario`
- `Blade Runner 2049`
- `Dune`
- `Interstellar`
- `Terminator 2`
- `Schindler's List`

## Core Belief

Dialogue is action.

Every good line should do at least one job and usually two:

- get something,
- hide something,
- test someone,
- punish someone,
- seduce someone,
- delay danger,
- change status,
- expose worldview,
- compress exposition,
- reframe a relationship,
- trigger a choice,
- or make silence meaningful.

If a line only says information, move that information into conflict,
behavior, object, image, or silence.

## The Dialogue Equation

```text
Want + Mask + Pressure + Audience Knowledge + Voice Rule + Rhythm +
Accumulated Context = Line.
```

Before drafting a dialogue scene, answer:

- Want: what does each speaker want from the other person right now?
- Mask: what are they pretending the conversation is about?
- Pressure: what makes the conversation dangerous, urgent, humiliating,
  seductive, comic, or irreversible?
- Audience knowledge: what does the audience know that one speaker avoids,
  denies, or misunderstands?
- Voice rule: what can only this character say this way?
- Rhythm: are we in volley, interruption, monologue, evasion, ritual, or
  silence?

## The Receipt Line

For reunions, farewells, sacrifices, deathbeds, final reveals, and callbacks,
load `emotional-payoff-engine.md` before polishing dialogue.

A strong short emotional line is a receipt for earlier story work:

```text
Immediate answer + buried history + character-specific tactic + consequence.
```

It should usually do at least three hidden jobs:

- answer or act now;
- recall relationship history without summarizing it;
- prove or reframe plot information;
- reveal changed capacity;
- carry theme without naming it;
- release the next action or cost.

If the line remains equally moving after all prior setup is removed, suspect a
generic slogan. If it requires a paragraph of explanation in the scene, the
setup or proof carrier is weak.

For a line that must change meaning after a reveal, also run the three-read
standard: natural on first viewing, fair after disclosure, and consequential
after the ending.

## Case Mechanisms

### `Casablanca`: Setup, Subtext, And Repeated Meaning

- Source confidence: WGA #1 screenplay; IMDb audience-canon; professional
  analysis.
- Dialogue move: memorable lines are loaded by prior setup, emotional timing,
  and repeated meaning shifts.
- Mechanism: a phrase, song, or rule returns in new emotional context; the line
  carries past, present, and choice at once.
- Reusable rule: do not chase quotability. Build a phrase's emotional charge
  before asking it to become memorable.
- Failure to avoid: isolated cleverness with no setup or consequence.
- Best used when: the scene needs romance, regret, coded talk, or elegant
  sacrifice.

### `The Godfather`: Polite Threat And Institutional Voice

- Source confidence: WGA #2 screenplay; IMDb audience-canon; script/craft
  analysis.
- Dialogue move: power speaks softly because it already controls the room.
- Mechanism: politeness, favors, family language, and business language hide
  coercion. The threat is often implied rather than stated.
- Reusable rule: the more power a character has, the less they need to explain
  the threat. Let the listener complete it.
- Failure to avoid: villains announcing menace.
- Best used when: a scene is about negotiation, loyalty, debt, family pressure,
  or corruption.

### `12 Angry Men`: Argument As Character Revelation

- Source confidence: IMDb audience-canon; contained-dialogue classic; linguistic
  and craft analysis.
- Dialogue move: each juror's argument reveals bias, class, impatience, wound,
  reasoning style, and relationship to doubt.
- Mechanism: questions work as pressure tools. Interrogative, imperative, and
  repeated forms move power without leaving the room.
- Reusable rule: in a dialogue-heavy ensemble, give every speaker a different
  way of being wrong, resisting, doubting, and changing.
- Failure to avoid: debate where characters only exchange positions instead of
  exposing personal stakes.
- Best used when: writing contained drama, moral debate, jury-room tension,
  boardroom conflict, or group decision scenes.

### `Pulp Fiction`: Everyday Talk Under Imminent Danger

- Source confidence: WGA top 20; IMDb audience-canon; Tarantino interviews and
  analysis.
- Dialogue move: trivial conversation becomes suspense because danger is near
  and the surface topic delays the expected event.
- Mechanism: ordinary speech, pop detail, repetition, digression, and verbal
  rhythm establish character while stretching anticipation.
- Reusable rule: a riff can wander only if the scene has a hidden fuse.
- Failure to avoid: banter that does not pressure plot, character, or danger.
- Best used when: characters are avoiding dread, testing each other, buying
  time, or normalizing violence.

### `Network`: Monologue As Institutional Attack

- Source confidence: WGA top 10; professional analysis.
- Dialogue move: speeches work because they seize ownership of a person, system,
  broadcast, or belief.
- Mechanism: language becomes a weapon of media, ideology, seduction, and moral
  collapse.
- Reusable rule: a monologue is dramatic only when it changes power, recruits
  someone, breaks someone, or reveals the machine.
- Failure to avoid: theme speech with no tactical effect.
- Best used when: institutions, media, politics, corporate pressure, or public
  performance are the real antagonist.

### `The Social Network`: Musical Conflict And Misunderstanding

- Source confidence: WGA 21st-century top screenplay; Sorkin interviews;
  professional scene analysis.
- Dialogue move: rapid, musical speech creates pleasure, but the scene still has
  a clear beginning, middle, end, wound, and plot-triggering event.
- Mechanism: interruption, repetition, long/short line contrast,
  misunderstanding, and multiple trains of thought make the conversation feel
  fast while every beat advances ego, status, and rejection.
- Reusable rule: velocity only works when intention and obstacle stay clear.
- Failure to avoid: fast clever dialogue where nothing happens.
- Best used when: writing brilliant but emotionally blocked characters,
  courtroom/deposition structures, tech/business scenes, or intellectual combat.

### `Chinatown`: Professional Speech Against Moral Blindness

- Source confidence: WGA top screenplay canon.
- Dialogue move: characters use professional language to navigate a mystery that
  is larger than their frame.
- Mechanism: questions, evasions, half-answers, and misread politeness create a
  gap between competence and truth.
- Reusable rule: detective dialogue is strongest when each answer creates a
  deeper misunderstanding or moral cost.
- Failure to avoid: clue delivery without worldview.
- Best used when: writing investigations, noir, corruption, institutional lies,
  or tragic competence.

### `When Harry Met Sally`: Argument As Intimacy

- Source confidence: WGA list; widely studied romantic-comedy dialogue.
- Dialogue move: romantic chemistry is built through worldview collision, not
  agreement.
- Mechanism: characters debate categories, rules, taste, sex, friendship, and
  fear; the argument keeps them close before they can confess desire.
- Reusable rule: in romance, let attraction hide inside disagreement.
- Failure to avoid: flirtation where both people simply admire each other.
- Best used when: writing banter, romantic comedy, adult intimacy, or emotional
  avoidance.

### Villeneuve Minimalism: Speech After Image, Process, And Silence

- Source confidence: director interviews, cinematography interviews, and
  Eric Heisserer interviews around `Arrival`; triangulated with `Sicario`,
  `Blade Runner 2049`, and `Dune`.
- Dialogue move: dialogue arrives after the image, ritual, sound, and behavior
  have already created pressure.
- Mechanism: professional speech, institutional vocabulary, questions, silence,
  and short procedural lines reveal what characters cannot safely confess.
- Reusable rule: a sparse line must change access, power, belief, procedure, or
  grief. If it does not change state, silence or behavior is stronger.
- Failure to avoid: cryptic under-writing where characters say little but the
  frame carries no clear pressure.
- Best used when: writing first contact, military/legal procedure, spiritual
  spectacle, premium sci-fi, investigation, grief, or moral ambiguity.

### `Interstellar`: Recognition, Proof, And Release

- Source confidence: published screenplay plus writer interview.
- Dialogue move: the final father-daughter exchange resolves recognition in a
  few lines, uses a surviving object as proof, then reverses the expected care
  relationship and sends the father toward a new duty.
- Mechanism: the shortest answer carries the departure wound, return
  assurance, decades of absence, and the fact that the child kept faith.
- Reusable rule: in a reunion, do not spend the scene re-explaining what both
  people know. Confirm, prove, invert, and release.
- Failure to avoid: mutual relationship summaries and prolonged reconciliation.
- Best used when: parent-child separation, time jumps, homecoming, promises,
  deathbeds, and late recognition.

### `Terminator 2`: Name The New Capacity And The Remaining Limit

- Source confidence: screenplay-confirmed.
- Dialogue move: the machine's final line confirms emotional learning while
  admitting a limit; touch, face lighting, moral disobedience, and sacrifice
  carry the larger declaration.
- Reusable rule: let behavior prove transformation and let the line name only
  the final distance.
- Failure to avoid: giving a nonhuman character generic human sentiment.
- Best used when: AI, robots, outsiders, emotionally blocked characters, and
  sacrifice.

### `Schindler's List`: Repetition Shrinks Toward One Person

- Source confidence: screenplay-confirmed.
- Dialogue move: business and accounting language reverses into moral
  accounting; quantities contract until one human life becomes unbearable.
- Reusable rule: a late breakdown can use the protagonist's old vocabulary as
  the instrument of new conscience.
- Failure to avoid: abstract remorse or easy absolution from another character.
- Best used when: redemption, guilt, institutional complicity, and moral
  accounting.

## The Fourteen Dialogue Machines

Use one dominant machine per scene.

1. Cross-Examination
   - One character questions another until the defense cracks.
   - Best cases: `12 Angry Men`, legal/corporate/investigative scenes.

2. Polite Threat
   - The surface is courtesy; the real subject is domination.
   - Best cases: `The Godfather`, diplomacy, crime, family power.

3. Social Mask
   - Characters perform politeness while fighting shame, desire, fear, or class.
   - Best cases: `Casablanca`, drawing rooms, dinners, receptions.

4. Verbal Fuse
   - Dialogue delays a known danger.
   - Best cases: Tarantino suspense scenes, horror, crime, interrogation.

5. Seduction / Recruitment
   - One character tries to get another to join a worldview.
   - Best cases: `Network`, cult, politics, startup, rebellion.

6. Mutual Misunderstanding
   - Each person thinks the conversation is about a different thing.
   - Best cases: `The Social Network`, comedy, breakup, ego scenes.

7. Status Duel
   - Every line raises, lowers, fakes, or reverses status.
   - Best cases: `All About Eve`, workplace, family, power romance.

8. Confession Avoidance
   - The scene circles the thing nobody can say.
   - Best cases: romance, grief, betrayal, family estrangement.

9. Comic Logic
   - A character follows their own absurd logic with complete seriousness.
   - Best cases: Wilder comedies, satire, absurd bureaucracy.

10. Technical Language As Horror
   - Professionally neutral words reveal moral sickness.
   - Best cases: corporate, medical, military, legal, surveillance worlds.

11. Repeated Phrase Mutation
   - A phrase returns with a different meaning.
   - Best cases: `Casablanca`, `Pulp Fiction`, callbacks and endings.

12. Silence Transaction
   - The most important answer is withheld.
   - Best cases: grief, romantic refusal, interrogation, family shame.

13. Image-Led Minimalism
   - The image, ritual, process, or sound carries most information; the line
     appears only to change access, belief, power, or grief.
   - Best cases: `Arrival`, `Sicario`, `Blade Runner 2049`, `Dune`,
     first-contact scenes, procedural dread, and spiritual spectacle.

14. Emotional Debt Receipt
   - A plain answer, correction, permission, refusal, command, or name carries
     several earlier scenes at once.
   - Best cases: `Interstellar`, `Terminator 2`, `Schindler's List`,
     `Blade Runner 2049`, reunions, sacrifices, callbacks, and endings.

## Character Voice Design

Do not define voice by accent alone. Define it by pressure behavior.

For each major speaker, write:

```text
Public mask:
Private wound / hunger:
Default tactic:
Forbidden subject:
Status instinct:
Vocabulary field:
Sentence shape:
Humor type:
Anger style:
Evasion style:
What they never say:
What they repeat:
How their voice changes under pressure:
```

Voice contrast tools:

- Direct vs evasive.
- Abstract vs concrete.
- Formal vs intimate.
- Fast associative leaps vs slow precision.
- Questions vs commands.
- Jokes vs accusations.
- Technical vocabulary vs sensory memory.
- Long periodic sentences vs short blows.
- Politeness vs profanity.
- Silence vs flood.

Test:

```text
Cover the character names. Can you tell who is speaking by tactic, rhythm, and
worldview, not by catchphrases?
```

## Listening And Residue Pass

A distinct voice is not enough. The character must hear.

For each line, mark internally:

```text
What the listener believes was meant:
Changed brain or body state:
Response mode:
Adjusted tactic:
Action or silence released:
```

If the scene still works after its lines are reordered, rewrite it. Good
dialogue is a chain of altered listening, not two polished speeches cut
together.

For an important line, distinguish:

- first bite: the clear present action;
- second taste: relationship, contradiction, or omission supplied by context;
- residue: the later choice or image that changes how the line is remembered.

Keep the first bite visible and distribute the rest across setup, object,
performance, listener response, and consequence.

## Subtext Protocol

Subtext is the distance between what is said and what is meant.

Build it with:

- external topic that hides the real subject,
- physical action that contradicts the words,
- withheld answer,
- indirect question,
- politeness that becomes aggression,
- joke that avoids pain,
- professional language hiding moral horror,
- repeated phrase with changed context,
- a third person or public setting that prevents honesty,
- audience knowledge one character does not have.

Rewrite on-the-nose dialogue by asking:

1. What is the line saying directly?
2. Why can't the character say that?
3. What safer surface topic could carry the same pressure?
4. What physical behavior can reveal the truth instead?
5. What does the audience know that makes the line hurt?

## Exposition Hiding

Information should arrive as ammunition, temptation, insult, seduction,
mistake, proof, or withheld leverage.

Bad:

```text
Character A tells Character B something both already know because the audience
needs it.
```

Better:

```text
Character A uses the fact to win, hurt, seduce, corner, or test Character B.
```

Use these containers:

- argument,
- job interview,
- trial/deposition,
- confession with missing piece,
- sales pitch,
- briefing under time pressure,
- public lie,
- failed joke,
- accusation,
- bargaining,
- ritual or rule explanation to a newcomer,
- someone correcting someone else's version of events.

## Rhythm And Musicality

Rhythm is not decoration. It tells the actor how pressure moves.

Tools:

- Volley: fast back-and-forth, useful for status and comedy.
- Interruptions: overlapping intention, impatience, refusal to hear.
- Repetition: obsession, rhythm, insistence, callback.
- Long line against short line: dominance, imbalance, emotional ambush.
- Delayed answer: suspense, shame, calculation.
- Topic jump: avoidance, intelligence, panic, comic speed.
- Silence after a line: emotional cost, shock, power.
- Final short line after long build: release or wound.

Read-aloud test:

- Can an actor find the breath?
- Does the scene have tempo changes?
- Do pauses belong to story pressure, not punctuation habit?
- Is the best line placed at the emotional turn, not at random?

## Monologue Gate

A monologue earns its length only if it does at least three of these:

- recruits,
- humiliates,
- confesses,
- self-justifies,
- threatens,
- performs for a public,
- rewrites the room's moral frame,
- exposes a system,
- seduces the listener into agreement,
- or makes the speaker unable to return to their old self.

Monologue structure:

```text
Hook -> claim -> personal proof -> escalation -> worldview -> turn -> ask /
threat / irreversible self-reveal.
```

Cut any monologue that is only beautiful explanation.

## Dialogue Rewrite Workflow

1. Scene transaction
   - Name the transaction: threat, seduction, test, sale, confession, refusal,
     trap, bargain, humiliation, rescue, or recruitment.
   - If this is a payoff scene, trace the whole-script debt ledger before
     drafting the exchange.

2. Character voice cards
   - Fill the voice card for each speaker.

3. First blunt draft
   - Let characters say the crude truth.

4. Mask draft
   - Replace direct truth with surface topic, action, evasion, or joke.

5. Pressure draft
   - Add an agitator: clock, public setting, third person, object, secret,
     status gap, physical discomfort, or rule.

6. Rhythm draft
   - Shorten, interrupt, repeat, vary line length, place silence.

7. Listening draft
   - Hear every line from the listener's position and change the next tactic.
   - Introduce natural connective language only when it reveals that listening
     occurred; do not add filler for realism.

8. Residue draft
   - Give the strongest line one plain present job and let context carry its
     relational and emotional weight.
   - Remove the cleverest candidate and test whether the scene becomes truer.

9. Cut test
   - Remove every line that does not change tactic, power, information, or
     emotional risk.

10. Actor test
   - Read aloud. Mark stiffness, same voice, over-explanation, false cleverness,
     and missing breath.

11. Final subtext check
   - What did nobody say directly?
   - What did the audience understand anyway?

## Dialogue Quality Gate

Score each 1-5:

- Scene transaction is clear.
- Every speaker wants something now.
- Surface topic differs from real subject.
- Each character has a distinct voice under pressure.
- Each response is shaped by what was just heard or deliberately refused.
- Exposition is hidden in conflict.
- Power changes at least once.
- Lines are performable aloud.
- Rhythm has contrast.
- Silence or action carries some meaning.
- The scene exits in a different emotional or informational state.
- Any payoff line is supported by earlier debt, proof, changed relationship,
  and consequence.
- The strongest line becomes ordinary rather than inspirational when detached
  from the scene.
- Language comes from the character's body, work, place, status, and private
  history rather than the writer's universal poetic voice.

Any score below 3 requires rewrite before polish.

## Common Failure Modes

On-The-Nose Feeling

- Symptom: characters say the theme, emotion, or plot directly.
- Fix: move truth into behavior, evasion, object, or surface topic.

One-Mind Dialogue

- Symptom: every character sounds like the writer.
- Fix: write voice cards and rewrite by tactic, worldview, and sentence shape.

Intersecting Monologues

- Symptom: lines respond to the writer's outline instead of what the other
  person just said; the exchange can be reordered.
- Fix: run the listener-state loop and make each line alter the next person's
  brain, body, tactic, or silence.

Literary Varnish

- Symptom: metaphors, aphorisms, and tasteful incompleteness are added to a
  generic relationship.
- Fix: repair the relationship transaction and lived vocabulary first; keep
  only language that changes what another person can do.

Good Banter, No Scene

- Symptom: entertaining lines but no turn.
- Fix: define the transaction and exit state.

Exposition Dump

- Symptom: lines exist only for audience information.
- Fix: make the fact into leverage or ammunition.

Fake Naturalism

- Symptom: transcription-like speech with filler but no pressure.
- Fix: heighten real speech into compressed action.

Overwritten Cleverness

- Symptom: every line tries to be quotable.
- Fix: let setup, silence, timing, and contrast create the memorable line.

Quote-Shaped Emotion

- Symptom: the line sounds designed for a trailer or caption but is not the
  natural answer to the scene's immediate pressure.
- Fix: write the plain question or action first, load it through earlier setup,
  then compress. Let the audience remember the missing history.

Monologue Inflation

- Symptom: speech states worldview without changing the room.
- Fix: make the speech recruit, attack, confess, or corner someone.

Subtext Fog

- Symptom: nobody says anything clear and the scene becomes vague.
- Fix: make the want and obstacle clear while hiding only the vulnerable truth.

## Drills

Polite Threat Drill

```text
Write a scene where a powerful person asks for a favor. They never mention the
consequence of refusal. The weaker person understands anyway.
```

Twelve Voices Drill

```text
Give six characters the same factual position. Rewrite each line so the tactic,
worldview, vocabulary, and sentence shape reveal a different person.
```

Tarantino Fuse Drill

```text
Two people talk about a trivial object while one dangerous event approaches. The
surface topic must stay trivial until the final turn.
```

Sorkin Rhythm Drill

```text
Write a two-person argument with one misunderstanding, one repeated phrase, one
interruption chain, one long-line/short-line reversal, and a clear plot event at
the end.
```

Casablanca Callback Drill

```text
Introduce a phrase, song, rule, or joke early. Return to it twice. Each return
must carry a deeper emotional cost.
```

Network Monologue Drill

```text
Write a monologue where a character sells a cruel system as moral necessity.
The speech must change another character's next action.
```

No-Dialogue Truth Drill

```text
Write the honest line. Delete it. Replace it with one action, one safer line,
and one silence.
```

Villeneuve One-Line Drill

```text
Design a 90-second scene with only one spoken line. Use scale, process,
institutional language, sound, and a withheld answer so the single line changes
access, belief, or allegiance.
```

Receipt Line Drill

```text
Seed one promise, object, or gesture in an ordinary scene. Let it fail or change
meaning in a second scene. In the payoff, write one plain answer of nine words
or fewer that carries the relationship history, proves change, and triggers a
new action. No one may explain the callback.
```
