#!/usr/bin/env python3
"""Build, query, and locally extend the cinematic aesthetic decision database."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any, Iterable

from validate_aesthetic_db import DATA, load_and_validate


DEFAULT_DB = DATA / "cinematic-aesthetics.sqlite3"
DEFAULT_PRIVATE_REGISTRY = (
    Path.cwd() / ".cinematic-aesthetics" / "private-frames.local.json"
)
TAG_WEIGHTS = {
    "problem_tags": 8.0,
    "stage_tags": 6.0,
    "format_tags": 5.0,
    "emotion_tags": 6.0,
    "visual_tags": 4.0,
}
QUERY_ALIASES = {
    "追逐": ("chase", "urgency", "movement", "eye-trace", "geography"),
    "奔跑": ("chase", "movement", "urgency", "body"),
    "压迫": ("oppression", "pressure", "dread", "institution"),
    "恐惧": ("fear", "dread", "threat"),
    "亲密": ("intimacy", "proximity", "tenderness", "face"),
    "孤独": ("loneliness", "isolation", "negative-space"),
    "宏大": ("monumental-scale", "scale-contrast", "architecture", "awe"),
    "巨物": ("monumental-scale", "scale-contrast", "awe"),
    "失控": ("character-control", "breakdown", "failure", "anxiety"),
    "控制": ("character-control", "precision", "control"),
    "记忆": ("memory", "subjectivity", "emotional-distance"),
    "闪回": ("memory", "subjectivity", "edit"),
    "黑白": ("black-and-white", "grayscale", "tonal-separation"),
    "阶级": ("class", "spatial-system", "daylight-access", "architecture"),
    "社会": ("class", "institution", "world-building"),
    "夜戏": ("night-exterior", "source-lighting", "practicals"),
    "夜景": ("night-exterior", "source-lighting", "practicals"),
    "灯光": ("lighting", "source-lighting", "light"),
    "色彩": ("color", "look-development", "palette"),
    "调色": ("color", "look-development", "color-management"),
    "构图": ("composition", "attention-control", "relations"),
    "视线": ("eye-trace", "gaze", "attention-control"),
    "转场": ("cut-continuity", "edit", "exit-pressure"),
    "科幻": ("science-fiction", "world-building", "vfx"),
    "虚拟": ("virtual-character", "vfx", "interactive-light"),
    "全息": ("virtual-character", "hologram", "interactive-light"),
    "灾难": ("disaster", "environmental-change", "world-state"),
    "即兴": ("improvisation", "location-constraint", "performance"),
    "广告": ("commercial", "product", "brand"),
    "短片": ("short", "compression", "clarity"),
    "情绪": ("emotion", "audience-effect", "performance"),
    "世界观": ("world-building", "production-design", "environment"),
}
STOPWORDS = {
    "a",
    "an",
    "and",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "in",
    "into",
    "is",
    "it",
    "must",
    "need",
    "of",
    "on",
    "one",
    "or",
    "the",
    "to",
    "two",
    "when",
    "where",
    "whose",
    "with",
}


class AestheticDatabaseError(RuntimeError):
    pass


def load_validated() -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    sources, records, report = load_and_validate()
    if not report["ok"]:
        raise AestheticDatabaseError(
            "Aesthetic database validation failed:\n"
            + "\n".join(f"- {error}" for error in report["errors"])
        )
    return sources, records


def iter_strings(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for child in value.values():
            yield from iter_strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from iter_strings(child)


def canonical_text(record: dict[str, Any]) -> str:
    return " ".join(iter_strings(record)).lower()


def tokenize(text: str) -> set[str]:
    lowered = text.lower()
    tokens = {
        token
        for token in re.findall(r"[a-z0-9][a-z0-9_-]*", lowered)
        if token not in STOPWORDS and len(token) > 1
    }
    for phrase, aliases in QUERY_ALIASES.items():
        if phrase in text:
            tokens.update(aliases)
    return tokens


def _tag_matches(token: str, tag: str) -> bool:
    normalized_tag = tag.lower()
    return (
        token == normalized_tag
        or (len(token) >= 4 and token in normalized_tag)
        or (
            len(token) >= 4
            and len(normalized_tag) >= 4
            and normalized_tag in token
        )
    )


def score_record(
    record: dict[str, Any],
    query_text: str,
    query_tokens: set[str],
    field_tokens: dict[str, set[str]],
) -> tuple[float, list[str]]:
    score = 0.0
    reasons: list[str] = []

    for field, weight in TAG_WEIGHTS.items():
        tags = [str(tag).lower() for tag in record.get(field, [])]
        matched = sorted(
            {
                token
                for token in query_tokens | field_tokens.get(field, set())
                if any(_tag_matches(token, tag) for tag in tags)
            }
        )
        if matched:
            field_score = weight * len(matched)
            score += field_score
            reasons.append(f"{field}: {', '.join(matched)}")

    searchable = canonical_text(record)
    text_hits = sorted(token for token in query_tokens if token in searchable)
    if text_hits:
        score += min(len(text_hits), 8) * 1.25
        reasons.append(f"mechanism text: {', '.join(text_hits[:8])}")

    if query_text and query_text.lower() in searchable:
        score += 2.0
    if record.get("provenance", {}).get("confidence") == "high":
        score += 0.5
    return score, reasons


def rank_records(
    records: list[dict[str, Any]],
    *,
    brief: str,
    stage: str = "",
    format_name: str = "",
    emotion: str = "",
    creator: str = "",
    limit: int = 5,
    allow_same_work: bool = False,
) -> list[dict[str, Any]]:
    combined = " ".join(filter(None, (brief, stage, format_name, emotion)))
    query_tokens = tokenize(combined)
    field_tokens = {
        "problem_tags": tokenize(brief),
        "stage_tags": tokenize(stage),
        "format_tags": tokenize(format_name),
        "emotion_tags": tokenize(emotion),
        "visual_tags": tokenize(brief),
    }
    creator_lower = creator.strip().lower()
    scored: list[tuple[float, str, dict[str, Any], list[str]]] = []

    for record in records:
        creator_names = " ".join(
            str(row.get("name", "")) for row in record.get("creators", [])
        ).lower()
        if creator_lower and creator_lower not in creator_names:
            continue
        score, reasons = score_record(record, combined, query_tokens, field_tokens)
        if creator_lower:
            score += 12.0
            reasons.insert(0, f"creator: {creator}")
        scored.append((score, str(record["record_id"]), record, reasons))

    scored.sort(key=lambda row: (-row[0], row[1]))
    selected: list[dict[str, Any]] = []
    used_works: set[str] = set()
    for score, _, record, reasons in scored:
        work_title = str(record["work"]["title"])
        if not allow_same_work and work_title in used_works:
            continue
        selected.append({"score": round(score, 2), "reasons": reasons, "record": record})
        used_works.add(work_title)
        if len(selected) >= limit:
            break
    return selected


def build_sqlite(
    db_path: Path,
    sources: dict[str, dict[str, Any]],
    records: list[dict[str, Any]],
) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()
    connection = sqlite3.connect(db_path)
    try:
        connection.executescript(
            """
            PRAGMA foreign_keys = ON;
            CREATE TABLE metadata (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            CREATE TABLE sources (
                source_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                publisher TEXT NOT NULL,
                url TEXT NOT NULL,
                tier TEXT NOT NULL,
                payload_json TEXT NOT NULL
            );
            CREATE TABLE decisions (
                record_id TEXT PRIMARY KEY,
                work_title TEXT NOT NULL,
                work_year INTEGER NOT NULL,
                work_format TEXT NOT NULL,
                validation_status TEXT NOT NULL,
                confidence TEXT NOT NULL,
                search_text TEXT NOT NULL,
                payload_json TEXT NOT NULL
            );
            CREATE TABLE decision_sources (
                record_id TEXT NOT NULL REFERENCES decisions(record_id),
                source_id TEXT NOT NULL REFERENCES sources(source_id),
                PRIMARY KEY (record_id, source_id)
            );
            CREATE TABLE creators (
                record_id TEXT NOT NULL REFERENCES decisions(record_id),
                role TEXT NOT NULL,
                name TEXT NOT NULL,
                PRIMARY KEY (record_id, role, name)
            );
            CREATE TABLE tags (
                record_id TEXT NOT NULL REFERENCES decisions(record_id),
                tag_group TEXT NOT NULL,
                tag TEXT NOT NULL,
                PRIMARY KEY (record_id, tag_group, tag)
            );
            CREATE TABLE frame_evidence (
                record_id TEXT NOT NULL REFERENCES decisions(record_id),
                source_id TEXT NOT NULL REFERENCES sources(source_id),
                locator TEXT NOT NULL,
                image_policy TEXT NOT NULL,
                image_path TEXT,
                source_quality TEXT NOT NULL
            );
            CREATE INDEX idx_decisions_work ON decisions(work_title);
            CREATE INDEX idx_creators_name ON creators(name);
            CREATE INDEX idx_tags_tag ON tags(tag);
            """
        )
        connection.executemany(
            "INSERT INTO metadata(key, value) VALUES (?, ?)",
            (
                ("schema_version", "0.1.0"),
                ("built_from", "decision-atoms.json"),
                ("generated_at", "2026-07-15"),
            ),
        )
        for source in sources.values():
            connection.execute(
                """
                INSERT INTO sources(source_id, title, publisher, url, tier, payload_json)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    source["source_id"],
                    source["title"],
                    source["publisher"],
                    source["url"],
                    source["tier"],
                    json.dumps(source, ensure_ascii=False, sort_keys=True),
                ),
            )
        for record in records:
            work = record["work"]
            provenance = record["provenance"]
            connection.execute(
                """
                INSERT INTO decisions(
                    record_id, work_title, work_year, work_format,
                    validation_status, confidence, search_text, payload_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record["record_id"],
                    work["title"],
                    work["year"],
                    work["format"],
                    provenance["validation_status"],
                    provenance["confidence"],
                    canonical_text(record),
                    json.dumps(record, ensure_ascii=False, sort_keys=True),
                ),
            )
            connection.executemany(
                "INSERT INTO decision_sources(record_id, source_id) VALUES (?, ?)",
                ((record["record_id"], source_id) for source_id in record["source_ids"]),
            )
            connection.executemany(
                "INSERT INTO creators(record_id, role, name) VALUES (?, ?, ?)",
                (
                    (record["record_id"], creator["role"], creator["name"])
                    for creator in record["creators"]
                ),
            )
            tag_rows = []
            for tag_group in TAG_WEIGHTS:
                tag_rows.extend(
                    (record["record_id"], tag_group, tag)
                    for tag in record.get(tag_group, [])
                )
            connection.executemany(
                "INSERT INTO tags(record_id, tag_group, tag) VALUES (?, ?, ?)",
                tag_rows,
            )
            connection.executemany(
                """
                INSERT INTO frame_evidence(
                    record_id, source_id, locator, image_policy, image_path, source_quality
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    (
                        record["record_id"],
                        frame["source_id"],
                        frame["locator"],
                        frame["image_policy"],
                        frame["image_path"],
                        frame["source_quality"],
                    )
                    for frame in record["frame_evidence"]
                ),
            )
        connection.commit()
    finally:
        connection.close()


def load_private_registry(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"schema_version": "0.1.0", "updated_at": None, "frames": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("frames"), list):
        raise AestheticDatabaseError(f"Invalid private frame registry: {path}")
    return data


def hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_image(path: Path, extract_palette: bool, palette_size: int) -> dict[str, Any]:
    try:
        from PIL import Image
    except ImportError as exc:
        if extract_palette:
            raise AestheticDatabaseError(
                "Palette extraction requires Pillow. Use the bundled workspace Python runtime."
            ) from exc
        return {"width": None, "height": None, "palette_hex": []}

    with Image.open(path) as image:
        width, height = image.size
        if not extract_palette:
            return {"width": width, "height": height, "palette_hex": []}
        sample = image.convert("RGB")
        sample.thumbnail((512, 512))
        quantized = sample.quantize(colors=palette_size, method=0)
        palette = quantized.getpalette() or []
        counts = sorted(quantized.getcolors() or [], reverse=True)
        colors: list[str] = []
        for _, palette_index in counts:
            offset = palette_index * 3
            if offset + 2 >= len(palette):
                continue
            red, green, blue = palette[offset : offset + 3]
            color = f"#{red:02x}{green:02x}{blue:02x}"
            if color not in colors:
                colors.append(color)
            if len(colors) >= palette_size:
                break
        return {"width": width, "height": height, "palette_hex": colors}


def ingest_private_frame(args: argparse.Namespace) -> dict[str, Any]:
    sources, records = load_validated()
    record_map = {record["record_id"]: record for record in records}
    if args.record_id not in record_map:
        raise AestheticDatabaseError(f"Unknown record_id: {args.record_id}")
    if args.source_id not in sources:
        raise AestheticDatabaseError(f"Unknown source_id: {args.source_id}")
    if args.source_id not in record_map[args.record_id]["source_ids"]:
        raise AestheticDatabaseError(
            "The frame source must already be anchored to the selected decision record."
        )
    image_path = Path(args.image).expanduser().resolve()
    if not image_path.is_file():
        raise AestheticDatabaseError(f"Image does not exist: {image_path}")
    if args.extract_palette and (
        not args.input_color_space or not args.display_transform
    ):
        raise AestheticDatabaseError(
            "Palette extraction requires --input-color-space and --display-transform."
        )

    digest = hash_file(image_path)
    inspection = inspect_image(image_path, args.extract_palette, args.palette_size)
    frame_id = "pframe_" + hashlib.sha256(
        f"{args.record_id}:{digest}".encode("utf-8")
    ).hexdigest()[:12]
    color_metadata = None
    if args.extract_palette:
        color_metadata = {
            "input_color_space": args.input_color_space,
            "display_transform": args.display_transform,
            "source_quality": args.source_quality,
            "extraction_method": "Pillow median-cut on a max-512-pixel display-referred proxy",
            "sample_basis": "Whole frame; dominant area clusters; reference evidence only, never a grading target",
        }
    frame = {
        "frame_id": frame_id,
        "record_id": args.record_id,
        "source_id": args.source_id,
        "locator": args.locator,
        "image_policy": args.rights_status,
        "image_path": str(image_path),
        "sha256": digest,
        "width": inspection["width"],
        "height": inspection["height"],
        "rights_note": args.rights_note,
        "source_quality": args.source_quality,
        "color_metadata": color_metadata,
        "palette_hex": inspection["palette_hex"],
        "ingested_at": date.today().isoformat(),
    }
    registry_path = Path(args.registry).expanduser().resolve()
    registry = load_private_registry(registry_path)
    registry["schema_version"] = "0.1.0"
    registry["updated_at"] = date.today().isoformat()
    registry["frames"] = [
        existing
        for existing in registry["frames"]
        if existing.get("frame_id") != frame_id
    ]
    registry["frames"].append(frame)
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    registry_path.write_text(
        json.dumps(registry, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return frame


def _query_kwargs(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "brief": args.brief,
        "stage": args.stage,
        "format_name": args.format_name,
        "emotion": args.emotion,
        "creator": args.creator,
        "limit": args.limit,
        "allow_same_work": args.allow_same_work,
    }


def _public_result(item: dict[str, Any]) -> dict[str, Any]:
    record = item["record"]
    return {
        "score": item["score"],
        "match_reasons": item["reasons"],
        "record_id": record["record_id"],
        "work": record["work"],
        "creators": record["creators"],
        "problem_tags": record["problem_tags"],
        "decision": record["decision"],
        "image_logic": record["image_logic"],
        "craft": record["craft"],
        "audience_effect": record["audience_effect"],
        "transfer": record["transfer"],
        "source_ids": record["source_ids"],
        "frame_evidence": record["frame_evidence"],
    }


def print_retrieval(results: list[dict[str, Any]]) -> None:
    if not results:
        print("No matching decision mechanisms.")
        return
    for index, item in enumerate(results, start=1):
        record = item["record"]
        creators = ", ".join(
            f"{row['name']} ({row['role']})" for row in record["creators"]
        )
        print(f"{index}. {record['work']['title']} ({record['work']['year']})")
        print(f"   Record: {record['record_id']} | score {item['score']:.2f}")
        print(f"   Collaboration: {creators}")
        print(f"   Decision: {record['decision']['chosen']}")
        print(f"   Transfer: {record['transfer']['rule']}")
        print(f"   Anti-imitation: {record['transfer']['anti_imitation']}")
        print(f"   Ablation: {record['transfer']['ablation_test']}")
        if item["reasons"]:
            print(f"   Match: {'; '.join(item['reasons'])}")
        print()


def render_board(
    output: Path,
    brief: str,
    results: list[dict[str, Any]],
    sources: dict[str, dict[str, Any]],
    private_frames: list[dict[str, Any]],
    include_private_images: bool,
) -> None:
    frames_by_record: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for frame in private_frames:
        frames_by_record[str(frame.get("record_id", ""))].append(frame)

    cards: list[str] = []
    for item in results:
        record = item["record"]
        creators = " / ".join(
            f"{creator['name']} · {creator['role']}" for creator in record["creators"]
        )
        source_links = []
        for source_id in record["source_ids"]:
            source = sources[source_id]
            source_links.append(
                f'<a href="{html.escape(source["url"], quote=True)}">'
                f'{html.escape(source["publisher"])}: {html.escape(source["title"])}</a>'
            )

        image_block = '<div class="frame-empty">LINK-ONLY EVIDENCE<br>NO COPYRIGHTED FRAME PACKAGED</div>'
        local_frames = frames_by_record.get(record["record_id"], [])
        if include_private_images and local_frames:
            frame = local_frames[0]
            path = Path(str(frame["image_path"]))
            if path.is_file():
                image_block = (
                    f'<figure><img src="{html.escape(path.as_uri(), quote=True)}" '
                    f'alt="Authorized local reference frame">'
                    f'<figcaption>{html.escape(frame["image_policy"])} · '
                    f'{html.escape(frame["rights_note"])}</figcaption></figure>'
                )
                palette = frame.get("palette_hex") or []
                if palette:
                    swatches = "".join(
                        f'<span class="swatch" title="{html.escape(color)}" '
                        f'style="background:{html.escape(color)}"></span>'
                        for color in palette
                    )
                    image_block += f'<div class="swatches">{swatches}</div>'

        tags = " ".join(
            f'<span class="tag">{html.escape(tag)}</span>'
            for tag in record["problem_tags"][:5]
        )
        cards.append(
            f"""
            <article class="card">
              {image_block}
              <div class="card-body">
                <div class="eyebrow">#{html.escape(record["record_id"])}</div>
                <h2>{html.escape(record["work"]["title"])} <span>{record["work"]["year"]}</span></h2>
                <p class="crew">{html.escape(creators)}</p>
                <div class="tags">{tags}</div>
                <h3>Decision</h3>
                <p>{html.escape(record["decision"]["chosen"])}</p>
                <h3>Transfer rule</h3>
                <p>{html.escape(record["transfer"]["rule"])}</p>
                <h3>Audience effect</h3>
                <p>{html.escape(record["audience_effect"]["immediate"])} {html.escape(record["audience_effect"]["aftereffect"])}</p>
                <h3>Do not copy</h3>
                <p class="warning">{html.escape(record["transfer"]["anti_imitation"])}</p>
                <h3>Ablation</h3>
                <p>{html.escape(record["transfer"]["ablation_test"])}</p>
                <p class="sources">{'<br>'.join(source_links)}</p>
              </div>
            </article>
            """
        )

    document = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Cinematic Aesthetic Decision Board</title>
  <style>
    :root {{
      color-scheme: light;
      --ink: #171a1d;
      --muted: #61676d;
      --paper: #f2f4f4;
      --card: #ffffff;
      --line: #d8dcde;
      --accent: #b9342e;
      --teal: #176b64;
    }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; background: var(--paper); color: var(--ink); font: 15px/1.55 Inter, ui-sans-serif, system-ui, sans-serif; letter-spacing: 0; }}
    header {{ background: var(--ink); color: white; padding: 28px clamp(18px, 4vw, 56px); }}
    header h1 {{ margin: 0 0 8px; font-size: clamp(24px, 3vw, 42px); font-weight: 720; }}
    header p {{ max-width: 960px; margin: 0; color: #d9dede; }}
    .brief {{ border-left: 4px solid var(--accent); margin-top: 18px; padding-left: 14px; color: white; }}
    main {{ width: min(1500px, 100%); margin: 0 auto; padding: 24px clamp(14px, 3vw, 42px) 48px; }}
    .notice {{ margin: 0 0 20px; padding: 14px 16px; border: 1px solid var(--line); background: #fff; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 360px), 1fr)); gap: 16px; align-items: start; }}
    .card {{ overflow: hidden; background: var(--card); border: 1px solid var(--line); border-radius: 6px; }}
    .card-body {{ padding: 18px; }}
    figure {{ margin: 0; background: #0e1012; }}
    figure img {{ display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: contain; }}
    figcaption {{ padding: 8px 12px; color: #d6dada; font-size: 12px; }}
    .frame-empty {{ display: grid; place-items: center; min-height: 176px; padding: 20px; background: #202529; color: #9ca5aa; text-align: center; font: 12px/1.6 ui-monospace, monospace; }}
    .eyebrow {{ color: var(--accent); font: 11px/1.3 ui-monospace, monospace; overflow-wrap: anywhere; }}
    h2 {{ margin: 8px 0 4px; font-size: 21px; line-height: 1.2; }}
    h2 span {{ color: var(--muted); font-weight: 500; }}
    h3 {{ margin: 16px 0 4px; font-size: 12px; text-transform: uppercase; color: var(--teal); }}
    p {{ margin: 0; }}
    .crew {{ color: var(--muted); font-size: 13px; }}
    .tags {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 12px; }}
    .tag {{ border: 1px solid var(--line); padding: 2px 6px; font-size: 11px; }}
    .warning {{ border-left: 3px solid var(--accent); padding-left: 9px; }}
    .sources {{ margin-top: 18px; padding-top: 12px; border-top: 1px solid var(--line); font-size: 12px; }}
    a {{ color: #075e9e; }}
    .swatches {{ display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; height: 24px; }}
    .swatch {{ display: block; }}
  </style>
</head>
<body>
  <header>
    <h1>Cinematic Aesthetic Decision Board</h1>
    <p>Problem-to-mechanism references, not a director-style preset. Static frames are evidence; decisions, conditions, audience effects, and failure boundaries are the reusable knowledge.</p>
    <p class="brief">{html.escape(brief)}</p>
  </header>
  <main>
    <p class="notice">By default this board stores source links and analysis only. Authorized local frames appear only when explicitly included. Extracted colors are display-referred evidence, never a LUT or grading target.</p>
    <section class="grid">{''.join(cards)}</section>
  </main>
</body>
</html>
"""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(document, encoding="utf-8")


def add_query_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--brief", required=True, help="Creative problem, not a style label")
    parser.add_argument("--stage", default="", help="Pipeline stage")
    parser.add_argument("--format", dest="format_name", default="", help="Output format")
    parser.add_argument("--emotion", default="", help="Intended emotional state")
    parser.add_argument(
        "--creator",
        default="",
        help="Optional explicit creator filter; problem-first retrieval remains the default",
    )
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument(
        "--allow-same-work",
        action="store_true",
        help="Disable the default one-record-per-work diversity rule",
    )


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Rights-aware cinematic aesthetic decision database"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="Validate source and decision data")
    validate_parser.set_defaults(handler="validate")

    build_parser = subparsers.add_parser("build", help="Build the deterministic SQLite index")
    build_parser.add_argument("--db", default=str(DEFAULT_DB))
    build_parser.set_defaults(handler="build")

    stats_parser = subparsers.add_parser("stats", help="Report database coverage")
    stats_parser.set_defaults(handler="stats")

    retrieve_parser = subparsers.add_parser("retrieve", help="Retrieve transferable mechanisms")
    add_query_arguments(retrieve_parser)
    retrieve_parser.add_argument("--json", action="store_true", dest="as_json")
    retrieve_parser.set_defaults(handler="retrieve")

    board_parser = subparsers.add_parser("board", help="Export a local reference board")
    add_query_arguments(board_parser)
    board_parser.add_argument("--output", required=True)
    board_parser.add_argument(
        "--record-id",
        action="append",
        dest="record_ids",
        default=[],
        help="Curate an exact record into the board; repeat to preserve selection order",
    )
    board_parser.add_argument("--registry", default=str(DEFAULT_PRIVATE_REGISTRY))
    board_parser.add_argument(
        "--include-private-images",
        action="store_true",
        help="Reference authorized local files by file URI; never embeds or redistributes them",
    )
    board_parser.set_defaults(handler="board")

    ingest_parser = subparsers.add_parser(
        "ingest-frame", help="Register an authorized local frame in the private overlay"
    )
    ingest_parser.add_argument("--record-id", required=True)
    ingest_parser.add_argument("--source-id", required=True)
    ingest_parser.add_argument("--image", required=True)
    ingest_parser.add_argument("--locator", required=True)
    ingest_parser.add_argument(
        "--rights-status",
        required=True,
        choices=("private-local", "owned", "licensed", "public-domain"),
    )
    ingest_parser.add_argument("--rights-note", required=True)
    ingest_parser.add_argument("--source-quality", required=True)
    ingest_parser.add_argument("--registry", default=str(DEFAULT_PRIVATE_REGISTRY))
    ingest_parser.add_argument("--extract-palette", action="store_true")
    ingest_parser.add_argument("--palette-size", type=int, default=6)
    ingest_parser.add_argument("--input-color-space")
    ingest_parser.add_argument("--display-transform")
    ingest_parser.set_defaults(handler="ingest-frame")
    return parser


def main() -> int:
    args = make_parser().parse_args()
    try:
        if args.handler == "validate":
            _, _, report = load_and_validate()
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return 0 if report["ok"] else 1

        sources, records = load_validated()
        if args.handler == "build":
            db_path = Path(args.db).expanduser().resolve()
            build_sqlite(db_path, sources, records)
            print(
                json.dumps(
                    {
                        "ok": True,
                        "db": str(db_path),
                        "decisions": len(records),
                        "sources": len(sources),
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
            return 0
        if args.handler == "stats":
            statuses = defaultdict(int)
            policies = defaultdict(int)
            works = set()
            creators = set()
            for record in records:
                works.add(record["work"]["title"])
                statuses[record["provenance"]["validation_status"]] += 1
                creators.update(row["name"] for row in record["creators"])
                for frame in record["frame_evidence"]:
                    policies[frame["image_policy"]] += 1
            print(
                json.dumps(
                    {
                        "schema_version": "0.1.0",
                        "sources": len(sources),
                        "decisions": len(records),
                        "works": len(works),
                        "credited_collaborators": len(creators),
                        "validation_statuses": dict(sorted(statuses.items())),
                        "frame_rights_policies": dict(sorted(policies.items())),
                        "claim_boundary": "scalable seed database; not exhaustive global coverage",
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
            return 0
        if args.handler == "retrieve":
            results = rank_records(records, **_query_kwargs(args))
            if args.as_json:
                print(
                    json.dumps(
                        [_public_result(item) for item in results],
                        indent=2,
                        ensure_ascii=False,
                    )
                )
            else:
                print_retrieval(results)
            return 0
        if args.handler == "board":
            if args.record_ids:
                record_map = {record["record_id"]: record for record in records}
                unknown = [
                    record_id
                    for record_id in args.record_ids
                    if record_id not in record_map
                ]
                if unknown:
                    raise AestheticDatabaseError(
                        "Unknown curated record_id(s): " + ", ".join(unknown)
                    )
                results = [
                    {
                        "score": 0.0,
                        "reasons": ["curated after anti-imitation review"],
                        "record": record_map[record_id],
                    }
                    for record_id in args.record_ids
                ]
            else:
                results = rank_records(records, **_query_kwargs(args))
            registry = load_private_registry(Path(args.registry).expanduser().resolve())
            output = Path(args.output).expanduser().resolve()
            render_board(
                output,
                args.brief,
                results,
                sources,
                registry["frames"],
                args.include_private_images,
            )
            print(
                json.dumps(
                    {
                        "ok": True,
                        "output": str(output),
                        "records": len(results),
                        "private_images_included": bool(args.include_private_images),
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
            return 0
        if args.handler == "ingest-frame":
            frame = ingest_private_frame(args)
            print(json.dumps(frame, indent=2, ensure_ascii=False))
            return 0
    except (AestheticDatabaseError, OSError, sqlite3.Error, json.JSONDecodeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False))
        return 1
    return 1


if __name__ == "__main__":
    sys.exit(main())
