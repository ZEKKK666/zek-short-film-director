#!/usr/bin/env python3
"""Validate qualified case/creator coverage and routing for this skill."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from validate_aesthetic_db import load_and_validate as validate_aesthetic_database


ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"

CASE_FILE = REFERENCES / "canon-60-mechanism-atlas.md"
CREATOR_FILE = REFERENCES / "creator-method-atlas.md"
FRAME_FILE = REFERENCES / "frame-aesthetics-atlas.md"
AESTHETIC_ENGINE_FILE = REFERENCES / "cinematic-aesthetics-decision-engine.md"
REVEAL_FILE = REFERENCES / "reveal-foreshadow-dialogue-engine.md"
LONG_FORM_REVEAL_FILE = REFERENCES / "long-form-causal-reversal-engine.md"
WHOLE_WORK_ECHO_FILE = REFERENCES / "whole-work-echo-afterimage-engine.md"
SIX_CANON_SYNTHESIS_FILE = REFERENCES / "six-canon-story-cinema-synthesis-engine.md"
STORY_LITERARY_FILE = REFERENCES / "literary-story-expansion-engine.md"
DIALOGUE_RESIDUE_FILE = REFERENCES / "dialogue-residue-engine.md"
LITERARY_EVOLUTION_FILE = REFERENCES / "literary-dialogue-evolution-loop.md"
AUDIENCE_EMOTION_FILE = REFERENCES / "audience-emotion-orchestration-engine.md"
VISUAL_DIRECTION_FILE = REFERENCES / "production-design-cinematography-engine.md"
SKILL_FILE = ROOT / "SKILL.md"
KERNEL_FILE = REFERENCES / "integrated-creative-kernel.md"
EVOLUTION_FILE = REFERENCES / "evolution-loop.md"
SITUATIONAL_MECHANISM_FILE = REFERENCES / "situational-directing-mechanism-engine.md"
NATIVE_CREATIVE_PRIOR_FILE = REFERENCES / "native-creative-intelligence-prior.md"
EVOLUTION_LEDGER_FILE = ROOT / "research-state" / "evolution-ledger.md"

CASE_FIELDS = (
    "Source confidence",
    "Hook / contract",
    "Engine / arc",
    "Setup / debt",
    "Turn / payoff",
    "Dialogue",
    "Frame / sound",
    "Transfer",
    "Failure",
)

CREATOR_FIELDS = (
    "Best for",
    "Governing question",
    "Story architecture",
    "Character arc",
    "Dialogue",
    "Shot / frame",
    "Hook / turn",
    "Failure mode",
    "Transfer drill",
    "Source anchors",
)

ROUTED_FILES = (
    "canon-60-mechanism-atlas.md",
    "creator-method-atlas.md",
    "frame-aesthetics-atlas.md",
    "cinematic-aesthetics-decision-engine.md",
    "reveal-foreshadow-dialogue-engine.md",
    "long-form-causal-reversal-engine.md",
    "whole-work-echo-afterimage-engine.md",
    "six-canon-story-cinema-synthesis-engine.md",
    "literary-story-expansion-engine.md",
    "dialogue-residue-engine.md",
    "audience-emotion-orchestration-engine.md",
    "production-design-cinematography-engine.md",
)

STORY_LITERARY_MARKERS = (
    "## Vertical Expansion",
    "## Literary Sensibility",
    "## Relationship Depth",
    "## Autonomous Design Loop",
)

DIALOGUE_RESIDUE_MARKERS = (
    "## Listener-State Loop",
    "## The Chew Test",
    "## Scene Workflow",
)

LITERARY_EVOLUTION_MARKERS = (
    "## Four-Form Study Set",
    "## Cold Transfer",
    "## Blind Comparison",
    "## Writeback Threshold",
)

AUDIENCE_EMOTION_MARKERS = (
    "## The Five Emotion Layers",
    "## Audience State Vector",
    "## Reality Before Resonance",
    "### Decision Ownership",
    "### Decision And Receipt Coupling",
    "## Social Exposure And Non-Cringe Design",
    "## Audience Simulation Loop",
)

VISUAL_DIRECTION_MARKERS = (
    "## Visual Mission Statement",
    "## Story Invariant And Addition Gate",
    "## Story World As A Physical System",
    "### Geography And Reveal Contract",
    "## Cinematography Point-Of-View Contract",
    "## Art / DP / Costume / VFX Handshake",
    "## Testing Protocol",
)

AESTHETIC_ENGINE_MARKERS = (
    "## Creative Authority Boundary",
    "## Problem Signature",
    "## Evidence And Rights Contract",
    "## Color Provenance Contract",
    "## Retrieval Protocol",
    "## Anti-Imitation Gate",
    "## Project Writeback Loop",
    "### Step 0: Original Hypothesis",
)

CREATIVE_AUTHORSHIP_MARKERS = (
    "## Creative Authorship Order",
    "prior-conditioned native authorship pass",
    "framework-contamination check",
)

CREATIVE_KERNEL_MARKERS = (
    "## Native Authorship Protocol",
    "Framework-First Convergence",
    "Consensus Blend",
)

NATIVE_CREATIVE_PRIOR_MARKERS = (
    "## Inference-Time Adapter Boundary",
    "## Shared Creative Prior",
    "## Domain Adapters",
    "## Preference Learning",
    "## External-Teacher Distillation",
    "## Validation Contract",
)

LONG_FORM_REVEAL_MARKERS = (
    "## Core Principle: Causal Phase Change",
    "## Audience Model Ledger",
    "## Temporal-Causal Ledger",
    "## The Disclosure Ladder",
    "## Case Study: Mushoku Tensei Turning Point 4 Across The Whole Novel",
    "## Case Study: Attack On Titan Across The Full Work",
    "## Long-Form Build Protocol",
    "## Quality Gates",
)

WHOLE_WORK_ECHO_MARKERS = (
    "## Core Principle: The Ending Rewrites Audience Memory",
    "## The Four-Stage Meaning Vector",
    "## The Echo Vector Ledger",
    "## Cross-Case Synthesis",
    "## End-To-Beginning Design Protocol",
    "## Quality Gates",
    "## Failure Modes",
)

SIX_CANON_SYNTHESIS_MARKERS = (
    "## Source And Qualification Boundary",
    "## Core Principle: Surprise Must Become Consequence",
    "## Case 1: `Steins;Gate` - Rules Learned As Play Become Grief Machinery",
    "## Case 2: `Mushoku Tensei` - A Whole Life Measured By Repeated Conduct",
    "## Case 3: `Attack on Titan` - The Victim Frame Expands Until It Includes The Victim's Violence",
    "## Case 4: `The Lord of the Rings` - Epic Scale Is Paid By Intimate Ethical Debt",
    "## Case 5: `Dark` - A Perfect Causal Map Still Needs An Imperfect Human Need",
    "## Case 6: `The Matrix` - Philosophy Becomes Cinema When It Changes Physical Action",
    "## Cross-Case Mechanisms",
    "## Reversal-Rhythm Engine",
    "## Automatic Design Loop",
    "## Mechanism Restraint And Anti-Bespoke Gate",
    "### Operational Throughput And Safety Test",
    "### Authority And Simplest-Solution Test",
    "### Problem-Lever Alignment Test",
    "### Authorization-Pressure Test",
    "### Diegetic Clock Test",
    "### No Opt-In Punishment Device",
    "## Foreshadow And Reversal Quality Gate",
    "## Failure Modes",
    "## Cold-Transfer Protocol",
)

SIX_CANON_ATLAS_TITLES = (
    "Dark",
    "Steins;Gate",
    "Attack on Titan",
    "Mushoku Tensei",
    "The Lord Of The Rings Film Trilogy",
    "The Matrix",
)

SITUATIONAL_MECHANISM_MARKERS = (
    "## Automatic Retrieval Loop",
    "## Mechanism Card Contract",
    "### SDM-01 - Flashback Or Memory Re-entry",
    "### SDM-02 - Subjective-Time Speed Ramp",
    "### SDM-03 - Motivated Whip Pan",
    "### SDM-04 - Embodied Handheld",
    "### SDM-05 - Spatial Asset 3/4 Routing Boundary",
    "## Stage Ownership",
    "## Unfamiliar-Premise Transfer Tests",
)


def parse_blocks(text: str, heading_pattern: str) -> list[tuple[str, str]]:
    matches = list(re.finditer(heading_pattern, text, flags=re.MULTILINE))
    blocks: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks.append((match.group(1).strip(), text[match.end() : end]))
    return blocks


def missing_fields(block: str, fields: tuple[str, ...]) -> list[str]:
    return [field for field in fields if f"- {field}:" not in block]


def main() -> int:
    errors: list[str] = []
    required_files = (
        CASE_FILE,
        CREATOR_FILE,
        FRAME_FILE,
        AESTHETIC_ENGINE_FILE,
        REVEAL_FILE,
        LONG_FORM_REVEAL_FILE,
        WHOLE_WORK_ECHO_FILE,
        SIX_CANON_SYNTHESIS_FILE,
        STORY_LITERARY_FILE,
        DIALOGUE_RESIDUE_FILE,
        LITERARY_EVOLUTION_FILE,
        AUDIENCE_EMOTION_FILE,
        VISUAL_DIRECTION_FILE,
        SKILL_FILE,
        KERNEL_FILE,
        EVOLUTION_FILE,
        SITUATIONAL_MECHANISM_FILE,
        EVOLUTION_LEDGER_FILE,
    )
    for path in required_files:
        if not path.is_file():
            errors.append(f"missing file: {path.relative_to(ROOT)}")

    if errors:
        print(json.dumps({"ok": False, "errors": errors}, indent=2))
        return 1

    case_text = CASE_FILE.read_text(encoding="utf-8")
    creator_text = CREATOR_FILE.read_text(encoding="utf-8")
    skill_text = SKILL_FILE.read_text(encoding="utf-8")
    kernel_text = KERNEL_FILE.read_text(encoding="utf-8")
    evolution_text = EVOLUTION_FILE.read_text(encoding="utf-8")
    story_literary_text = STORY_LITERARY_FILE.read_text(encoding="utf-8")
    dialogue_residue_text = DIALOGUE_RESIDUE_FILE.read_text(encoding="utf-8")
    literary_evolution_text = LITERARY_EVOLUTION_FILE.read_text(encoding="utf-8")
    audience_emotion_text = AUDIENCE_EMOTION_FILE.read_text(encoding="utf-8")
    visual_direction_text = VISUAL_DIRECTION_FILE.read_text(encoding="utf-8")
    aesthetic_engine_text = AESTHETIC_ENGINE_FILE.read_text(encoding="utf-8")
    long_form_reveal_text = LONG_FORM_REVEAL_FILE.read_text(encoding="utf-8")
    whole_work_echo_text = WHOLE_WORK_ECHO_FILE.read_text(encoding="utf-8")
    six_canon_synthesis_text = SIX_CANON_SYNTHESIS_FILE.read_text(encoding="utf-8")
    situational_mechanism_text = SITUATIONAL_MECHANISM_FILE.read_text(encoding="utf-8")
    native_creative_prior_text = NATIVE_CREATIVE_PRIOR_FILE.read_text(encoding="utf-8")
    evolution_ledger_text = EVOLUTION_LEDGER_FILE.read_text(encoding="utf-8")

    cases = parse_blocks(case_text, r"^## (\d{2}\. .+)$")
    creators = parse_blocks(creator_text, r"^## (C\d{2}\. .+)$")

    if len(cases) < 60:
        errors.append(f"qualified case count is {len(cases)}; expected at least 60")
    if len(creators) < 10:
        errors.append(
            f"qualified creator count is {len(creators)}; expected at least 10"
        )

    for heading, block in cases:
        missing = missing_fields(block, CASE_FIELDS)
        if missing:
            errors.append(f"case {heading} missing fields: {', '.join(missing)}")

    case_titles = {heading.split(". ", 1)[1] for heading, _ in cases}
    for title in SIX_CANON_ATLAS_TITLES:
        if title not in case_titles:
            errors.append(f"six-canon atlas case missing: {title}")

    for heading, block in creators:
        missing = missing_fields(block, CREATOR_FIELDS)
        if missing:
            errors.append(f"creator {heading} missing fields: {', '.join(missing)}")

    for filename in ROUTED_FILES:
        if filename not in skill_text:
            errors.append(f"SKILL.md does not route {filename}")
        if filename not in kernel_text:
            errors.append(f"integrated kernel does not route {filename}")

    for marker in CREATIVE_AUTHORSHIP_MARKERS:
        if marker not in skill_text:
            errors.append(f"SKILL.md missing creative-authorship marker: {marker}")
    for marker in CREATIVE_KERNEL_MARKERS:
        if marker not in kernel_text:
            errors.append(f"integrated kernel missing native-authorship marker: {marker}")
    if "native-creative-intelligence-prior.md" not in skill_text:
        errors.append("SKILL.md does not route native-creative-intelligence-prior.md")
    for marker in NATIVE_CREATIVE_PRIOR_MARKERS:
        if marker not in native_creative_prior_text:
            errors.append(f"native creative prior missing marker: {marker}")

    if "literary-dialogue-evolution-loop.md" not in skill_text:
        errors.append("SKILL.md does not route literary-dialogue-evolution-loop.md")
    if "literary-dialogue-evolution-loop.md" not in evolution_text:
        errors.append("evolution loop does not route literary-dialogue-evolution-loop.md")

    for marker in STORY_LITERARY_MARKERS:
        if marker not in story_literary_text:
            errors.append(f"story literary engine missing marker: {marker}")
    for marker in DIALOGUE_RESIDUE_MARKERS:
        if marker not in dialogue_residue_text:
            errors.append(f"dialogue residue engine missing marker: {marker}")
    for marker in LITERARY_EVOLUTION_MARKERS:
        if marker not in literary_evolution_text:
            errors.append(f"literary evolution loop missing marker: {marker}")
    for marker in AUDIENCE_EMOTION_MARKERS:
        if marker not in audience_emotion_text:
            errors.append(f"audience emotion engine missing marker: {marker}")
    for marker in VISUAL_DIRECTION_MARKERS:
        if marker not in visual_direction_text:
            errors.append(f"visual direction engine missing marker: {marker}")
    for marker in AESTHETIC_ENGINE_MARKERS:
        if marker not in aesthetic_engine_text:
            errors.append(f"aesthetic decision engine missing marker: {marker}")
    for marker in LONG_FORM_REVEAL_MARKERS:
        if marker not in long_form_reveal_text:
            errors.append(f"long-form reveal engine missing marker: {marker}")
    for marker in WHOLE_WORK_ECHO_MARKERS:
        if marker not in whole_work_echo_text:
            errors.append(f"whole-work echo engine missing marker: {marker}")
    for marker in SIX_CANON_SYNTHESIS_MARKERS:
        if marker not in six_canon_synthesis_text:
            errors.append(f"six-canon synthesis engine missing marker: {marker}")
    for marker in SITUATIONAL_MECHANISM_MARKERS:
        if marker not in situational_mechanism_text:
            errors.append(f"situational mechanism engine missing marker: {marker}")
    if "situational-directing-mechanism-engine.md" not in skill_text:
        errors.append("SKILL.md does not route situational-directing-mechanism-engine.md")
    if "Situational Mechanism Retrieval" not in skill_text:
        errors.append("SKILL.md lacks Situational Mechanism Retrieval")
    if "https://www.youtube.com/watch?v=0HIRIT7px9Y" not in situational_mechanism_text:
        errors.append("situational mechanism engine lacks the source video")
    if "2026-07-21 - Situational Directing Mechanism Retrieval" not in evolution_ledger_text:
        errors.append("evolution ledger lacks situational mechanism sprint")
    if "2026-07-22 - Native-First Creative And Aesthetic Authorship" not in evolution_ledger_text:
        errors.append("evolution ledger lacks native-first authorship sprint")
    if "2026-07-22 - Prior-Conditioned Native Creative Intelligence" not in evolution_ledger_text:
        errors.append("evolution ledger lacks prior-conditioned intelligence sprint")

    _, _, aesthetic_report = validate_aesthetic_database()
    errors.extend(
        f"aesthetic database: {error}" for error in aesthetic_report["errors"]
    )

    report = {
        "ok": not errors,
        "qualified_cases": len(cases),
        "qualified_creators": len(creators),
        "six_canon_atlas_cases": sum(
            title in case_titles for title in SIX_CANON_ATLAS_TITLES
        ),
        "frame_case_count": len(
            re.findall(r"^## \d{2}\. ", FRAME_FILE.read_text(encoding="utf-8"), re.M)
        ),
        "reveal_engine_sections": len(
            re.findall(r"^## ", REVEAL_FILE.read_text(encoding="utf-8"), re.M)
        ),
        "long_form_reveal_sections": len(
            re.findall(r"^## ", long_form_reveal_text, re.M)
        ),
        "whole_work_echo_sections": len(
            re.findall(r"^## ", whole_work_echo_text, re.M)
        ),
        "six_canon_synthesis_sections": len(
            re.findall(r"^## ", six_canon_synthesis_text, re.M)
        ),
        "story_literary_sections": len(
            re.findall(r"^## ", story_literary_text, re.M)
        ),
        "dialogue_residue_sections": len(
            re.findall(r"^## ", dialogue_residue_text, re.M)
        ),
        "literary_evolution_sections": len(
            re.findall(r"^## ", literary_evolution_text, re.M)
        ),
        "audience_emotion_sections": len(
            re.findall(r"^## ", audience_emotion_text, re.M)
        ),
        "visual_direction_sections": len(
            re.findall(r"^## ", visual_direction_text, re.M)
        ),
        "aesthetic_engine_sections": len(
            re.findall(r"^## ", aesthetic_engine_text, re.M)
        ),
        "aesthetic_sources": aesthetic_report["source_count"],
        "aesthetic_decisions": aesthetic_report["decision_count"],
        "aesthetic_works": aesthetic_report["work_count"],
        "aesthetic_creators": aesthetic_report["creator_count"],
        "aesthetic_validation_statuses": aesthetic_report["validation_statuses"],
        "aesthetic_frame_rights_policies": aesthetic_report[
            "frame_rights_policies"
        ],
        "literary_required_markers": (
            len(STORY_LITERARY_MARKERS)
            + len(DIALOGUE_RESIDUE_MARKERS)
            + len(LITERARY_EVOLUTION_MARKERS)
        ),
        "total_director_required_markers": (
            len(AUDIENCE_EMOTION_MARKERS)
            + len(VISUAL_DIRECTION_MARKERS)
            + len(AESTHETIC_ENGINE_MARKERS)
            + len(LONG_FORM_REVEAL_MARKERS)
            + len(WHOLE_WORK_ECHO_MARKERS)
            + len(SIX_CANON_SYNTHESIS_MARKERS)
        ),
        "situational_mechanism_markers": len(SITUATIONAL_MECHANISM_MARKERS),
        "creative_authorship_markers": (
            len(CREATIVE_AUTHORSHIP_MARKERS)
            + len(CREATIVE_KERNEL_MARKERS)
            + len(NATIVE_CREATIVE_PRIOR_MARKERS)
        ),
        "native_creative_prior_markers": len(NATIVE_CREATIVE_PRIOR_MARKERS),
        "routing_targets": list(ROUTED_FILES),
        "errors": errors,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
