#!/usr/bin/env python3
"""Validate the cinematic aesthetic decision database without third-party packages."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cinematic-aesthetics"
SCHEMA_FILE = DATA / "schema.json"
SOURCE_FILE = DATA / "sources.json"
DECISION_FILE = DATA / "decision-atoms.json"

RECORD_FIELDS = (
    "record_id",
    "work",
    "creators",
    "source_ids",
    "problem_tags",
    "stage_tags",
    "format_tags",
    "emotion_tags",
    "visual_tags",
    "conditions",
    "decision",
    "image_logic",
    "craft",
    "audience_effect",
    "transfer",
    "frame_evidence",
    "provenance",
)
CONDITION_FIELDS = ("entry_state", "story_job", "audience_knowledge", "constraints")
DECISION_FIELDS = ("chosen", "rejected_alternative", "why")
IMAGE_LOGIC_FIELDS = (
    "function",
    "relations",
    "attention",
    "material_argument",
    "exit_pressure",
)
CRAFT_FIELDS = (
    "composition",
    "camera",
    "lens_distance",
    "lighting",
    "color",
    "production_design",
    "performance",
    "edit_sound",
)
AUDIENCE_FIELDS = ("immediate", "inference", "aftereffect")
TRANSFER_FIELDS = (
    "rule",
    "best_used_when",
    "failure_boundary",
    "anti_imitation",
    "ablation_test",
)
PROVENANCE_FIELDS = (
    "analyzed_at",
    "analyst",
    "validation_status",
    "confidence",
    "source_note",
)
COLOR_METADATA_FIELDS = (
    "input_color_space",
    "display_transform",
    "source_quality",
    "extraction_method",
    "sample_basis",
)
RIGHTS_POLICIES = {
    "link-only",
    "private-local",
    "owned",
    "licensed",
    "public-domain",
}
VALIDATION_STATUSES = {"indexed", "studied", "deep-validated"}
CONFIDENCE_LEVELS = {"medium", "high"}


def _load_json(path: Path, errors: list[str]) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"missing file: {path.relative_to(ROOT)}")
        return {}
    except json.JSONDecodeError as exc:
        errors.append(
            f"invalid JSON in {path.relative_to(ROOT)}: line {exc.lineno}, {exc.msg}"
        )
        return {}
    if not isinstance(data, dict):
        errors.append(f"{path.relative_to(ROOT)} must contain a JSON object")
        return {}
    return data


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _require_text_fields(
    container: Any, fields: tuple[str, ...], label: str, errors: list[str]
) -> None:
    if not isinstance(container, dict):
        errors.append(f"{label} must be an object")
        return
    for field in fields:
        if not _nonempty(container.get(field)):
            errors.append(f"{label}.{field} must be a non-empty string")


def _require_tags(record: dict[str, Any], record_id: str, errors: list[str]) -> None:
    for field in (
        "source_ids",
        "problem_tags",
        "stage_tags",
        "format_tags",
        "emotion_tags",
        "visual_tags",
    ):
        value = record.get(field)
        if (
            not isinstance(value, list)
            or not value
            or any(not _nonempty(item) for item in value)
        ):
            errors.append(f"{record_id}.{field} must be a non-empty string array")
        elif len(value) != len(set(value)):
            errors.append(f"{record_id}.{field} contains duplicates")


def load_and_validate() -> tuple[
    dict[str, Any], list[dict[str, Any]], dict[str, Any]
]:
    errors: list[str] = []
    schema = _load_json(SCHEMA_FILE, errors)
    source_data = _load_json(SOURCE_FILE, errors)
    decision_data = _load_json(DECISION_FILE, errors)

    if schema and schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        errors.append("schema.json must declare JSON Schema draft 2020-12")
    if source_data and source_data.get("schema_version") != "0.1.0":
        errors.append("sources.json schema_version must be 0.1.0")
    if decision_data and decision_data.get("schema_version") != "0.1.0":
        errors.append("decision-atoms.json schema_version must be 0.1.0")

    raw_sources = source_data.get("sources", [])
    if not isinstance(raw_sources, list):
        errors.append("sources.json.sources must be an array")
        raw_sources = []

    source_map: dict[str, dict[str, Any]] = {}
    for index, source in enumerate(raw_sources):
        label = f"source[{index}]"
        if not isinstance(source, dict):
            errors.append(f"{label} must be an object")
            continue
        _require_text_fields(
            source,
            (
                "source_id",
                "title",
                "publisher",
                "url",
                "source_type",
                "tier",
                "accessed_at",
                "rights_note",
            ),
            label,
            errors,
        )
        source_id = source.get("source_id")
        if not _nonempty(source_id):
            continue
        if source_id in source_map:
            errors.append(f"duplicate source_id: {source_id}")
        source_map[source_id] = source
        if not re.fullmatch(r"src_[a-z0-9_]+", source_id):
            errors.append(f"invalid source_id: {source_id}")
        if not str(source.get("url", "")).startswith(("https://", "http://")):
            errors.append(f"{source_id}.url must be HTTP(S)")
        supports = source.get("supports")
        if (
            not isinstance(supports, list)
            or not supports
            or any(not _nonempty(item) for item in supports)
        ):
            errors.append(f"{source_id}.supports must be a non-empty string array")

    raw_records = decision_data.get("records", [])
    if not isinstance(raw_records, list):
        errors.append("decision-atoms.json.records must be an array")
        raw_records = []
    if len(raw_records) < 15:
        errors.append(f"aesthetic decision count is {len(raw_records)}; expected at least 15")

    record_ids: set[str] = set()
    works: set[str] = set()
    creators: set[str] = set()
    source_use: Counter[str] = Counter()
    status_counts: Counter[str] = Counter()
    rights_counts: Counter[str] = Counter()
    link_only_with_pixels = 0
    color_samples = 0

    for index, record in enumerate(raw_records):
        label = f"record[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{label} must be an object")
            continue
        for field in RECORD_FIELDS:
            if field not in record:
                errors.append(f"{label} missing field: {field}")

        record_id = record.get("record_id")
        if not _nonempty(record_id):
            errors.append(f"{label}.record_id must be non-empty")
            record_id = label
        elif not re.fullmatch(r"cad_[a-z0-9_]+", record_id):
            errors.append(f"invalid record_id: {record_id}")
        elif record_id in record_ids:
            errors.append(f"duplicate record_id: {record_id}")
        record_ids.add(str(record_id))

        work = record.get("work")
        if not isinstance(work, dict):
            errors.append(f"{record_id}.work must be an object")
        else:
            if not _nonempty(work.get("title")):
                errors.append(f"{record_id}.work.title must be non-empty")
            else:
                works.add(str(work["title"]))
            year = work.get("year")
            if not isinstance(year, int) or not 1888 <= year <= 2100:
                errors.append(f"{record_id}.work.year is invalid")
            if not _nonempty(work.get("format")):
                errors.append(f"{record_id}.work.format must be non-empty")

        creator_rows = record.get("creators")
        roles: list[str] = []
        if not isinstance(creator_rows, list) or len(creator_rows) < 2:
            errors.append(f"{record_id}.creators must contain at least two credited roles")
        else:
            for creator_index, creator in enumerate(creator_rows):
                creator_label = f"{record_id}.creators[{creator_index}]"
                _require_text_fields(creator, ("role", "name"), creator_label, errors)
                if isinstance(creator, dict):
                    roles.append(str(creator.get("role", "")))
                    if _nonempty(creator.get("name")):
                        creators.add(str(creator["name"]))
            if not any("Director" in role for role in roles):
                errors.append(f"{record_id} does not credit a director")
            if not any("Cinematographer" in role for role in roles):
                errors.append(f"{record_id} does not credit a cinematographer")

        _require_tags(record, str(record_id), errors)
        for source_id in record.get("source_ids", []):
            source_use[str(source_id)] += 1
            if source_id not in source_map:
                errors.append(f"{record_id} references unknown source_id: {source_id}")

        _require_text_fields(
            record.get("conditions"), CONDITION_FIELDS, f"{record_id}.conditions", errors
        )
        _require_text_fields(
            record.get("decision"), DECISION_FIELDS, f"{record_id}.decision", errors
        )
        _require_text_fields(
            record.get("image_logic"),
            IMAGE_LOGIC_FIELDS,
            f"{record_id}.image_logic",
            errors,
        )
        _require_text_fields(
            record.get("craft"), CRAFT_FIELDS, f"{record_id}.craft", errors
        )
        _require_text_fields(
            record.get("audience_effect"),
            AUDIENCE_FIELDS,
            f"{record_id}.audience_effect",
            errors,
        )
        _require_text_fields(
            record.get("transfer"), TRANSFER_FIELDS, f"{record_id}.transfer", errors
        )
        _require_text_fields(
            record.get("provenance"),
            PROVENANCE_FIELDS,
            f"{record_id}.provenance",
            errors,
        )

        provenance = record.get("provenance", {})
        if isinstance(provenance, dict):
            status = provenance.get("validation_status")
            confidence = provenance.get("confidence")
            if status not in VALIDATION_STATUSES:
                errors.append(f"{record_id}.provenance.validation_status is invalid")
            else:
                status_counts[str(status)] += 1
            if confidence not in CONFIDENCE_LEVELS:
                errors.append(f"{record_id}.provenance.confidence is invalid")

        evidence = record.get("frame_evidence")
        if not isinstance(evidence, list) or not evidence:
            errors.append(f"{record_id}.frame_evidence must contain at least one item")
        else:
            for evidence_index, frame in enumerate(evidence):
                frame_label = f"{record_id}.frame_evidence[{evidence_index}]"
                if not isinstance(frame, dict):
                    errors.append(f"{frame_label} must be an object")
                    continue
                _require_text_fields(
                    frame, ("source_id", "locator", "source_quality"), frame_label, errors
                )
                if frame.get("source_id") not in source_map:
                    errors.append(
                        f"{frame_label} references unknown source_id: {frame.get('source_id')}"
                    )
                if frame.get("source_id") not in record.get("source_ids", []):
                    errors.append(
                        f"{frame_label}.source_id must also appear in record.source_ids"
                    )
                policy = frame.get("image_policy")
                if policy not in RIGHTS_POLICIES:
                    errors.append(f"{frame_label}.image_policy is invalid")
                else:
                    rights_counts[str(policy)] += 1
                image_path = frame.get("image_path")
                if policy == "link-only" and image_path is not None:
                    link_only_with_pixels += 1
                    errors.append(f"{frame_label} is link-only but contains image_path")
                if isinstance(image_path, str) and image_path.startswith(("http://", "https://")):
                    errors.append(
                        f"{frame_label}.image_path cannot be a remote URL; keep it link-only"
                    )
                metadata = frame.get("color_metadata")
                if metadata is not None:
                    color_samples += 1
                    _require_text_fields(
                        metadata,
                        COLOR_METADATA_FIELDS,
                        f"{frame_label}.color_metadata",
                        errors,
                    )
                    if image_path is None:
                        errors.append(
                            f"{frame_label} has color metadata without an authorized local image"
                        )

        serialized = json.dumps(record, ensure_ascii=False)
        if re.search(r"\b\d{1,3}\s*%\s*(?:\+|/|and)\s*", serialized, re.I):
            errors.append(f"{record_id} contains percentage-based creator style blending")
        if str(record.get("decision", {}).get("chosen", "")).lower().startswith(
            "make it like"
        ):
            errors.append(f"{record_id} stores a title imitation instead of a decision")

    unreferenced_craft_sources = [
        source_id
        for source_id, source in source_map.items()
        if source.get("tier") == "primary-craft" and source_use[source_id] == 0
    ]

    report: dict[str, Any] = {
        "ok": not errors,
        "schema_version": decision_data.get("schema_version"),
        "source_count": len(source_map),
        "decision_count": len(raw_records),
        "work_count": len(works),
        "creator_count": len(creators),
        "validation_statuses": dict(sorted(status_counts.items())),
        "frame_rights_policies": dict(sorted(rights_counts.items())),
        "color_samples_with_provenance": color_samples,
        "link_only_frames_with_pixel_paths": link_only_with_pixels,
        "unreferenced_primary_craft_sources": sorted(unreferenced_craft_sources),
        "errors": errors,
    }
    return source_map, raw_records, report


def main() -> int:
    _, _, report = load_and_validate()
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
