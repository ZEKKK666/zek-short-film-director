# Cinematic Aesthetics Decision Engine

Use this engine when the task requires composition, color, lighting, lens-distance
logic, production design, a visual bible, a lookbook, static-frame references,
storyboards, or director/DP reference retrieval.

This is not a director-style generator. It is a source-anchored decision system.
Its purpose is to retrieve how strong collaborations solved visual problems, then
transfer the mechanism to a new project without copying iconography.

## Creative Authority Boundary

This engine does not originate default taste. For generative visual authorship,
first form and freeze an original visual hypothesis from the brief, newest
canon, physical conditions, and hard constraints alone. Only then use this
engine to find counterevidence, expose weak causality, sharpen decisions, and
test feasibility.

Do not invoke `superpowers-thinking`, generic aesthetic-enhancement scaffolds,
named-creator blends, the database, or reference boards before that hypothesis
exists. Distilled visual knowledge remains valid as a post-authorship critic and
production specialist. Evidence-first ordering remains valid for explicit
reference research, benchmarking, diagnosis, comparison, or approval tasks.

## Core Distinction

A film still is evidence, not knowledge.

The reusable unit is:

    conditions
    -> story and audience problem
    -> chosen visual decision
    -> rejected alternative
    -> composition / camera / light / color / design mechanism
    -> audience effect
    -> transfer boundary
    -> anti-imitation rule
    -> ablation test

A palette card without that chain is only a description of reproduced pixels.
It does not explain authorship, causality, display transform, scene-to-scene
progression, or why the image works.

## Collaboration Attribution

Never label a frame only with a director's name when the evidence supports a
collaboration. Attribute the people and departments materially responsible:

- director;
- cinematographer;
- production designer and art department;
- costume, hair, and makeup;
- gaffer, key grip, and practical-light integration;
- VFX and virtual production;
- colorist, lab, and finishing team;
- camera, lens, stock or sensor, exposure, and filtration;
- editorial and sound when the image's force depends on sequence context.

If the exact attribution is not supported, record the gap. Do not invent a
credit to make the entry look complete.

## Problem Signature

Before retrieval, compress the current visual problem into:

    format
    + story job
    + entry state
    + exit state
    + audience knowledge
    + intended induced emotion
    + character relation
    + geography
    + material/world cause
    + production and generation risk

Example:

    8-minute short + protagonist protects a memory carrier while escaping
    + begins emotionally flooded and spatially exposed
    + exits having chosen public duty over private attachment
    + audience knows the carrier is precious but not yet why it can save others
    + induce urgency with grief underneath
    + absent partner remains the emotional motor
    + public-service corridor into open industrial district
    + institutional light and surveillance control visibility
    + AI-video risks: face drift, broken screen direction, incoherent crowd action

Do not begin with:

    Villeneuve mood + Deakins color + Nolan composition

That phrase contains no solvable problem.

## Database Layers

### Global Decision Layer

Stored under data/cinematic-aesthetics/:

- schema.json: data contract;
- sources.json: source, authority, access date, support, and rights note;
- decision-atoms.json: transferable problem-to-mechanism records;
- cinematic-aesthetics.sqlite3: deterministic query index built from JSON.

This layer may contain links, metadata, paraphrased analysis, and public-domain
or explicitly licensed assets. It does not package copyrighted movie frames by
default.

### Private Frame Overlay

The default project-local
.cinematic-aesthetics/private-frames.local.json is an optional registry for
frames the user is authorized to keep. It stores:

- local path and SHA-256;
- record and source linkage;
- locator;
- rights status and note;
- source quality;
- dimensions;
- optional display-referred palette evidence with explicit color metadata.

Do not upload, publish, sync, or bundle this overlay unless the rights allow it.
The default HTML board does not reveal private local images.

## Evidence And Rights Contract

Allowed image policies:

- link-only: source page and textual locator only; no pixel file;
- private-local: authorized for private reference on this machine only;
- owned: owned by the user or project;
- licensed: a license permits this use;
- public-domain: verified public-domain material.

Hard rules:

1. Never scrape and redistribute a commercial still library.
2. Never turn an article screenshot, social post, or streaming frame into a
   packaged global dataset merely because it is technically downloadable.
3. Keep source links and image rights separate. Access does not imply a license.
4. A local board may reference an authorized file by file URI; it must not
   base64-embed private frames into a portable page.
5. If rights are unknown, use link-only.
6. Paraphrase craft analysis. Do not store large screenplay or article excerpts.

ShotDeck can be useful for human reference search, but its own use terms govern
the images. Treat it as a licensed reference interface, not a scraping target.

## Color Provenance Contract

Never treat a web screenshot's RGB values as the film's color truth.

Any numeric palette sample requires:

- input color space;
- output or display transform;
- source quality;
- extraction method;
- sampling basis;
- whether the image is scene-referred or display-referred;
- whether the still came from a camera source, graded master, approved still,
  disc, stream, publication, or compressed social image.

The system distinguishes:

    world color cause
    source spectrum
    surface reflectance
    exposure and filtration
    capture color management
    creative look transform
    output transform
    display and screenshot reproduction

A six-swatch card can help compare area dominance or contrast relationships.
It cannot replace:

- scene-to-scene balancing;
- skin and product protection;
- shot matching;
- gamut and highlight management;
- HDR/SDR trims;
- selective keys and windows;
- VFX integration;
- a cinematographer-colorist review.

Extracted swatches are labeled reference evidence only, never a grading target.
Use OpenColorIO or ACES-aware tools when real transform accuracy matters.

## Frame Annotation Contract

For every studied frame or frame group, record:

1. Function: what story job is performed now?
2. Relations: who owns space, visibility, height, depth, and escape?
3. Attention: where does the eye land, travel, and exit?
4. Material argument: which surfaces, sources, weather, costume, and wear make
   the world believable?
5. Exit pressure: what visual promise or instability demands the next shot?
6. Temporal context: what changed from the prior frame and what will the next
   frame reclassify?
7. Department handshake: which departments create, support, resist, or remain
   silent?
8. Audience effect: what is perceived immediately, inferred, and remembered?

Annotate composition with observable relations, not prestige adjectives.

Bad:

    cinematic, moody, premium, teal-orange, Deakins-like

Good:

    the only service light falls behind the officer, so Eira's face remains
    readable but the exit becomes institutional property; the drone occupies the
    upper-right escape vector and the next cut must release leftward motion

## Retrieval Protocol

For generative work, use the database after an original visual hypothesis exists
and before locking a substantial visual system. For evaluative work, retrieval
may lead.

### Step 0: Original Hypothesis

Before retrieval, preserve:

    governing point of view
    + story and audience relation
    + spatial or material cause
    + primary attention path
    + light or color cause
    + one decisive visual risk
    + final visual aftereffect

The hypothesis must remain legible without creator names, film titles, palette
labels, or camera-package prestige. If the user has already locked the visual
direction, treat that direction as the original hypothesis.

### Step 1: Decompose

If the brief contains several visual problems, run separate queries:

- emotional relation and camera distance;
- geography, attention, and edit continuity;
- world light, color, and material cause;
- spectacle, scale, or VFX interaction;
- one countermechanism that prevents the likely cliche.

One broad query is not a substitute for problem decomposition.

### Step 2: Retrieve

Run:

    python3 scripts/aesthetic_db.py retrieve \
      --brief "problem statement" \
      --stage shot-design \
      --format short \
      --emotion "urgency grief determination" \
      --limit 5

The default diversity rule returns at most one record per work. Use
--allow-same-work only when the problem genuinely needs several independently
supported mechanisms from one production.

The optional --creator filter is allowed only when the user explicitly asks
for a creator. Even then, retrieve decisions, not a style average.

### Step 3: Triangulate

Select 3-5 mechanisms:

- at least two works;
- at least two collaborations;
- one mechanism for point of view or character relation;
- one for space, attention, light, color, or material;
- one anti-rule or opposing mechanism.

Reject a set if every item shares the same famous surface, genre, or production
scale.

### Step 4: Translate

For each selected mechanism write:

    source mechanism
    -> current-project condition
    -> project-specific operation
    -> what is deliberately not transferred
    -> observable acceptance test

Creator and film names belong in the internal rationale or human-facing
lookbook. Omit them from model-facing generation prompts unless the user
explicitly requests references and the provider permits them.

### Step 5: Synthesize

Build one visual constitution:

- point-of-view contract;
- baseline lens-distance relation;
- movement permission and deviation trigger;
- story geography and screen-direction contract;
- source-light ecology;
- material and production-design argument;
- color-state arc with causes;
- attention path and cut handoff;
- performance visibility;
- sound counterpoint;
- negative rules;
- practical and generation tests.

Do not paste five retrieved mechanisms side by side. Resolve conflicts and name
one governing rule.

## Style Blend Replacement

Reject percentage arithmetic such as:

    Creator A 70% + Creator B 30%

Replace it with mechanism allocation:

    Point of view:
    camera stability changes only when the protagonist loses tactical control.

    World light:
    all pursuit light originates from public-service infrastructure and reveals
    who owns visibility.

    Scale:
    every monumental frame hands attention back to the protected object or the
    runner's physical cost.

    Counter-rule:
    no fog, anonymous silhouette, or colored wash may be used unless it changes
    geography, behavior, or information.

The result can combine knowledge without impersonating a creator.

## Anti-Imitation Gate

Before approval, list the source work's memorable surfaces and remove them from
the transfer:

- iconic set or architecture;
- signature color family;
- costume silhouette;
- famous prop or vehicle;
- recognizable camera move;
- quotation, dialogue cadence, or title;
- plot geometry and relationship configuration;
- score texture;
- aspect ratio or capture format used as a prestige badge.

Then run:

    If the creator and title labels disappear, is the mechanism still specific,
    useful, and testable for this project's problem?

If not, retrieval produced style cosplay.

## Reference Board

Export a rights-aware board:

    python3 scripts/aesthetic_db.py board \
      --brief "a lonely worker crosses a controlled public space" \
      --stage visual-thesis \
      --format short \
      --emotion "pressure resolve" \
      --limit 5 \
      --output /absolute/path/reference-board.html

By default the board contains analysis and source links, not copyrighted stills.
To show authorized local frames in a private board, first register them:

    python3 scripts/aesthetic_db.py ingest-frame \
      --record-id cad_prisoners_location_source_logic \
      --source-id src_asc_prisoners \
      --image /absolute/path/authorized-frame.png \
      --locator "private study frame, scene and timecode" \
      --rights-status private-local \
      --rights-note "Authorized for private research only" \
      --source-quality "Approved disc frame, SDR display-referred" \
      --extract-palette \
      --input-color-space "sRGB" \
      --display-transform "SDR display-referred sRGB"

Then add --include-private-images when generating a local-only board.

## Visual QC

After storyboard, test frame, generated shot, or grade:

1. Compare intended and observed first frame.
2. Compare intended and observed attention path.
3. Check relation, geography, material cause, and exit pressure.
4. View muted.
5. View in grayscale when color may be hiding weak hierarchy.
6. Remove atmosphere, score, and camera movement one at a time.
7. Check whether the character action still owns the image.
8. Check continuity across the previous and next shot.
9. Confirm the displayed color pipeline before judging numeric color.
10. Record the failure as a project decision, not a new universal rule.

## Project Writeback Loop

Use two ledgers:

### Project ledger

Write observed outcomes immediately:

- shot and asset versions;
- retrieved record IDs;
- intended operation;
- test frame or candidate;
- observed success or failure;
- selected repair;
- downstream continuity impact.

### Global database

Promote a new rule only after:

- a source and rights audit;
- collaboration attribution;
- a complete problem-to-mechanism chain;
- an unfamiliar-project cold transfer;
- an anti-imitation audit;
- an ablation;
- one stated limitation;
- validator success.

One attractive frame is not evidence of a general capability.

## Evolution Loop

For each expansion sprint:

1. Choose a coverage gap by problem, department, geography, era, production
   scale, and format, not by fame.
2. Prefer primary creator interviews, official production records, craft
   publications, and technical standards.
3. Analyze sequence context, not isolated screenshots.
4. Add the collaboration and source record.
5. Create or revise the smallest decision atom.
6. Run validation and database build.
7. Run one unfamiliar query and one ablation.
8. Compare a mechanism-assisted design against a frozen baseline.
9. Record failure and uncertainty.
10. Promote from indexed to studied or deep-validated only when the stated
    evidence threshold is met.

Coverage targets are not capability claims. Report exact counts and validation
status.

## Output Contract

For a visual-direction request, return only what the user needs, but internally
preserve:

    Original visual hypothesis:
    Problem signature:
    Retrieved record IDs:
    Selected mechanisms:
    Rejected surfaces:
    Visual constitution:
    Sequence or shot application:
    Color and rights provenance:
    Acceptance tests:
    Observed result:
    Open uncertainty:

If the user asks for references, include direct source links and explain the
mechanism. If the user asks only for a final shot design or prompt, use the
retrieval silently and return the final artifact without research theater.
