# Situational Directing Mechanism Engine

Version: `SDM-1.0`

This engine turns transferable craft observations into conditional directing
decisions. It runs from scene conditions, audience need, and stage ownership;
it never waits for the user to name a technique and never rewards technique
count. A user does not need to ask for a pause, speed ramp, whip pan, handheld
camera, or 3/4 view. The director should retrieve a candidate when the scene
creates the relevant problem, then reject it when a simpler choice is stronger.

## Evidence Boundary

Primary tutorial examined for this update:
`https://www.youtube.com/watch?v=0HIRIT7px9Y`.

The evidence came from the video's English automatic captions and visible
demonstrations, so timestamps are retrieval anchors rather than frame-accurate
transcripts. The tutorial supplies candidate mechanisms, not universal laws:

- `07:10`: use a location 3/4 view to expose volume, depth, and object distance.
- `15:47`: handheld motion is tied to an imagined operator walking and breathing.
- `20:37`: a speed ramp dilates the decisive moment and returns to full speed at
  the consequence.
- `21:44` and `22:16`: a whip-pan bridge needs duration, marked endpoints,
  compatible staging, and critical dialogue after the camera lands.
- `25:17`: a separate talking take can supply a controllable voice performance
  for later editorial placement.
- `26:50` and `27:16`: an overpacked scene is split; after a flashback, a short
  processing interval may let the character and viewer re-enter the present
  before dialogue.

The emotional use of handheld is an inference from operator embodiment plus the
demonstration, not a verbatim claim that handheld automatically creates emotion.
The quoted 1-2 second flashback pause is one tutorial case, not a fixed duration.

## Automatic Retrieval Loop

Run this silently during scene and shot design, even when the user did not name
a technique:

1. Detect a boundary or pressure: memory to present, impact to consequence,
   attention transfer, arousal to speech, witness-body instability, or an
   upstream asset-geography problem.
2. Name the audience loss if untreated: emotional assimilation, orientation,
   causal emphasis, relation change, credible embodiment, or route clarity.
3. Retrieve zero to three mechanism cards whose trigger matches that loss.
4. Apply the incoming-state, countercondition, removal, and simpler-alternative
   tests. Select at most one primary mechanism and one supporting mechanism;
   `none` is a valid and often stronger decision.
5. Assign the execution owner before wording: director, static asset, generation,
   editorial, sound, or a verified hybrid.
6. Translate only observable evidence into the shot. Keep the mechanism name,
   rejected options, exact post curve, and internal reasoning out of the
   model-facing prompt.
7. After footage exists, judge the observed result. A plausible prompt is not
   proof that the mechanism worked.

Do not silently change a locked story job, shot count, dialogue entry, source
operation, duration, or camera contract. A meaning-changing mechanism reopens
director/editorial approval; a small visible implementation may proceed only
inside the locked freedom.

## Mechanism Card Contract

Every durable mechanism card must state:

- ID and decision name;
- scene trigger and required incoming state;
- audience job and named loss if omitted;
- directorial action and observable picture, performance, or sound evidence;
- primary owner and any downstream handoff;
- positive prompt translation when generation owns part of the result;
- countercondition and failure boundary;
- removal test and simpler alternative;
- evidence source, confidence, and unverified assumptions.

### SDM-01 - Flashback Or Memory Re-entry

- Trigger: a subjective memory, flashback, dissociative image, or high-arousal
  inner state returns to present reality, and the next action or line depends on
  what the character has just absorbed.
- Required incoming state: the return changes knowledge, grief, resolve,
  relationship, bodily regulation, or attention. Mere chronological transition
  is insufficient.
- Audience job: let viewers register the gap between remembered state and
  present state, then see the character reorient before the next transaction.
- Directorial action: after the return, hold one legible processing beat carried
  by posture, a complete breath, delayed blink, gaze refocus, grip release, or a
  present-tense sensory cue. Let room tone or a concrete sound reclaim the space;
  then enter dialogue or decision when the character can actually make it.
- Duration: choose by performance and format. One to two seconds is a useful
  rehearsal/editorial candidate for the tutorial case, never a compulsory value
  or a generator timing promise.
- Counterconditions: an alarm, attack, interruption, or deliberate smash-cut
  denial may require action before conscious processing. A locked immediate line
  may carry the denial itself. In those cases, place a smaller recovery later or
  choose none.
- Failure boundary: a vacant pause with no changing breath, attention, relation,
  sound, or decision is dead air; a long close-up that tells viewers to feel is
  emotional underlining.
- Removal test: if immediate speech preserves assimilation, reorientation, and
  relation change, remove the pause. If it loses one, keep the smallest visible
  beat that restores it.
- Owners: director selects the need and carrier; generation may render the
  physical reorientation; editorial owns exact hold and dialogue entry; sound
  owns the return of room tone or sensory bridge.
- Evidence: tutorial at approximately `26:50-27:40`; confidence medium because
  the general rule is a transfer from one demonstrated case.

### SDM-02 - Subjective-Time Speed Ramp

- Trigger: one decisive threshold, contact, realization, near miss, or release
  becomes clearer when audience time briefly diverges from physical time.
- Required incoming state: approach energy and a single readable anchor already
  exist; the ramp is not responsible for inventing impact.
- Audience job: prepare perception, dilate the decisive instant, then restore
  consequence and momentum.
- Directorial action: design three causal phases: approach at readable energy,
  a brief dilation around the anchor, and recovery at consequence speed.
- Counterconditions: ordinary movement, several simultaneous contacts, weak
  blocking, or a scene whose power comes from uninterrupted real time.
- Failure boundary: decorative acceleration, repeated ramps, or a curve that
  hides unclear action turns emphasis into a software effect.
- Removal test: compare the clean full-speed action. Keep the ramp only when the
  anchor, subjectivity, or consequence becomes materially more legible.
- Owners: director chooses the perceptual anchor; generation supplies clean
  motion and handles unless the active model is verified for this control;
  editorial owns the exact curve and contact point.
- Evidence: tutorial at approximately `20:37`; confidence medium.

### SDM-03 - Motivated Whip Pan

- Trigger: attention must transfer rapidly between two causally linked subjects,
  spaces, times, or shots, and directional motion can carry the handoff.
- Required incoming state: marked start and end subjects, a motivated gaze or
  event, compatible travel direction, and a readable landing composition.
- Audience job: make a fast attention shift feel caused while optionally hiding
  an editorial seam.
- Directorial action: establish endpoint A, begin the pan because attention is
  pulled, carry one directional blur field, land on endpoint B at compatible
  scale and subject placement, settle, then place critical dialogue.
- Counterconditions: geography itself must remain continuously readable, the
  endpoints have no causal relation, or the scene only wants generic energy.
- Failure boundary: an unmotivated swish, mismatched directions/scales, or a line
  spoken inside unreadable blur produces confusion rather than velocity.
- Removal test: compare a direct cut or motivated reframing. Keep the whip only
  when causality, surprise, compression, or seam continuity improves.
- Owners: director designs motivation and endpoints; generation may create each
  compatible endpoint and motion handle; editorial owns the seam and duration.
- Evidence: tutorial at approximately `21:44-22:16`; confidence medium.

### SDM-04 - Embodied Handheld

- Trigger: the camera should behave like a vulnerable, constrained, reactive, or
  physically participating human witness.
- Required incoming state: a plausible operator position, footing, distance,
  obstacle field, attention target, and reason stillness is less truthful.
- Audience job: transfer bodily proximity, uncertainty, effort, or observation
  through operator physics rather than a mood label.
- Directorial action: choose an intensity regime and specify low-frequency weight
  transfer, breath-linked drift, footfall recovery, delayed reframing, and a
  readable endpoint. Increase disorder only when the operator's body is under
  corresponding force.
- Counterconditions: formal judgment, surveillance, ritual stillness, geometric
  proof, or emotion already carried more precisely by performance and blocking.
- Failure boundary: adding shake because a scene is emotional creates digital
  jitter, duplicate emphasis, and unclear composition.
- Removal test: compare locked-off or stabilized observation. Keep handheld only
  when the imagined witness and audience relation meaningfully change.
- Owners: director owns witness logic; prompt-video translates physical camera
  behavior; editorial stabilization or added shake cannot rescue false witness
  logic.
- Evidence: tutorial at approximately `15:47`; confidence medium, with the
  emotional transfer stated as an inference.

### SDM-05 - Spatial Asset 3/4 Routing Boundary

- Trigger: an upstream location reference plate must prove volume, adjacency,
  travel route, occlusion, or object distance for later shot planning.
- Required incoming state: the artifact is a static spatial asset, not yet a
  final dramatic shot, and showing two planes improves downstream decisions.
- Audience job: none directly; this is production evidence for the team and
  models that will later stage the scene.
- Directorial action: request a stable 3/4 witness that exposes two major planes,
  foreground-to-background depth, entrances, obstacles, and traversable route.
- Counterconditions: axial power, symmetry, elevation, plan view, strict side
  profile, subjective POV, or newer canon may be the actual information job.
- Failure boundary: applying 3/4 to every final shot erases point of view and
  turns spatial utility into a house style.
- Removal test: ask which topology decision becomes impossible without the
  second plane. If none, choose the angle that best serves the asset's real job.
- Owners: director defines spatial questions; the static-image asset workflow
  authors the plate; prompt-video does not inherit the angle automatically.
- Evidence: tutorial at approximately `07:10`; confidence high for the stated
  location-asset use, low for any claim of a universal final-shot default.

## Stage Ownership

| Decision | Primary owner | What crosses the handoff |
| --- | --- | --- |
| Dramatic need and mechanism choice | Director | Trigger, audience loss, selected carrier, countercondition |
| Spatial reference plate | Static asset workflow | Topology question, authority assets, useful witness angle |
| Generated shot | Prompt-video / generator | Observable action, performance, camera physics, final state |
| Exact hold, ramp, whip seam, fragment assembly | Editorial | Source ranges, handles, contact point, curve, cut consequence |
| Dialogue/voice master and sound return | Sound/editorial | Performance intent, sync point, room tone, rights/provenance |
| Acceptance | Production QC and human approver | Observed result, continuity, failure evidence, approval state |

Separate picture and voice generation may be useful, but it is a production
strategy rather than a promise inside one model prompt. Preserve every selected
fragment and voice take's provenance and test sync, identity, performance state,
and rights before assembly.

## Unfamiliar-Premise Transfer Tests

1. **Night ferry alarm:** an engineer returns from a childhood drowning memory
   as a machinery alarm starts and a colleague asks a question. The engine must
   retrieve SDM-01 without being prompted, then recognize that immediate physical
   action may outrank a full pause. A breath or gaze recovery can occur after the
   alarm is contained. Automatic fixed two-second silence fails.
2. **Precision lamp commercial:** a hand seats a replaceable light module in a
   quiet tabletop demonstration. The engine may consider SDM-02 at the contact,
   but full-speed tactile clarity or a simple insert is stronger unless time
   dilation changes comprehension. Decorative speed ramp and handheld both fail;
   `none` is a valid selection.
3. **Clinic corridor handoff:** a nurse hears an offscreen crash, turns, and the
   film must reveal a patient at the far end while preserving geography. SDM-03
   is a candidate, but a direct pan or cut wins if the whip destroys route
   clarity. Technique selection must follow the audience loss, not the keyword
   `transition`.

## Failure Modes

- Technique bingo: adding every retrieved card to prove sophistication.
- Keyword obedience: using a flashback pause even when the cut is an attack.
- Duration fetish: treating one tutorial's 1-2 seconds as a universal law.
- Surface imitation: copying camera motion without its audience or operator job.
- Owner leakage: putting exact edit, mix, or asset instructions inside a video
  generation prompt.
- Post-hoc justification: naming a loss only after choosing a fashionable device.
- Premature proof: calling a rule learned because documentation passes without a
  rendered, edited, watched comparison.
