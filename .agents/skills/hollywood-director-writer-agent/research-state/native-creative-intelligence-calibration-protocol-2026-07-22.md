# Native Creative Intelligence Calibration Protocol — 2026-07-22

## Objective

Improve the agent's effective native aesthetic, copy, and screenplay ability
without confusing raw base-model output with intelligence and without using a
generic scaffold as the creative author.

The mechanism is an inference-time creative prior plus preference learning. It
cannot modify hosted-model weights. True base-model parity with a stronger model
would require model-training access or routing the task to that model.

## Evidence Boundary

Use anonymized, consented comparisons only. Keep drafts, scores and notes outside the repository.

## Conditions

- `B0 raw`: current model with brief, canon, and hard constraints only.
- `P1 prior`: current model with `native-creative-intelligence-prior.md`, one
  domain adapter, and no generic creative scaffold.
- `S1 scaffold`: current model with the old generic framework-first condition.
- `T1 teacher`: a user-selected comparison model under the same
  visible task conditions.

The teacher is comparison evidence, not an output source to imitate.

## Calibration Set

Minimum useful seed set:

- 12 paired tasks: four visual/design, four copy/concept, four screenplay or
  dialogue;
- exact user prompt and attachments;
- complete outputs from this agent and the teacher;
- blind user winner, margin, and reason.

Serious capability evaluation:

- 18 calibration tasks: six per domain;
- nine untouched held-out tasks: three per domain;
- at least three generations per condition for a broad capability claim;
- identical context, assets, output format, token or runtime budget, and tool
  access inside each task;
- randomized anonymous labels and retained failures.

Do not train and evaluate on paraphrases of the same project premise.

## Pair Record

For each comparison, retain:

```text
pair_id:
domain: visual | copy | screenplay
brief_hash:
condition_a:
condition_b:
candidate_hashes:
user_choice: A | B | tie | neither
margin: large | clear | small | tie
first_reason:
stronger_decision:
weaker_decision:
shared_strengths:
confounds:
candidate_mechanism:
opposite_valid_mechanism:
held_out_status: calibration | held-out
```

Record the user's own reason before supplying an analysis so the explanation
does not prime the judgment.

## Evaluation Axes

Shared:

- first-impact and desire to continue;
- originality without gimmick;
- concrete human or material specificity;
- surprise plus retrospective inevitability;
- selective hierarchy and confidence of omission;
- emotional truth and residue;
- medium fit and usability;
- visible construction, cliché, and imitation risk.

Visual/design:

- low-frequency form;
- negative-space pressure;
- attention hierarchy;
- title/type/image unity;
- material causality;
- finish serving rather than disguising the proposition.

Copy/concept:

- exact tension and promise;
- voice ownership;
- syntax, rhythm, and mouth-feel;
- compression without generic uplift;
- action or belief change;
- detachability and slogan risk.

Screenplay/dialogue:

- scene transaction;
- relationship change;
- listening and character exclusivity;
- causal pressure and competent action;
- filmability and performance room;
- post-reveal consequence and afterimage.

## Distillation Rule

Find the earliest decision at which the winner and loser diverge. Classify it
as perception, premise, relation, hierarchy, language, rhythm, omission,
material behavior, consequence, or finish.

- A repeated shared-domain decision becomes a candidate shared prior.
- A repeated one-domain decision becomes a domain adapter candidate.
- A surface phrase, image, layout, or iconic structure never becomes a prior.
- A one-off result remains a pair record.
- A candidate prior must include a valid opposite, boundary, and failure mode.
- Require repetition on three unrelated calibration tasks plus one held-out win
  before provisional writeback. Use the full benchmark-suite thresholds before
  any broad superiority claim.
