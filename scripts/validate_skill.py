#!/usr/bin/env python3
"""Validate the repository-owned Agent Skill structure without third-party packages."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

from audit_routing import read_tsv, uncovered_collisions


REQUIRED_STYLE_SECTIONS = (
    "适用范围",
    "配色与文字",
    "核心视觉规则",
    "可调整范围",
    "边界与避免",
    "生图提示词骨架",
)
ROUTING_COLUMNS = ("id", "family", "intent", "density", "text_capacity", "rendering")
ROUTING_VALUES = {
    "family": {"handdrawn", "infographic", "narrative", "concept-tech", "flat", "poster", "photography", "print", "text-led", "portrait"},
    "intent": {"metaphor", "concept", "relationship", "text", "scene", "product", "portrait"},
    "density": {"low", "medium", "high"},
    "text_capacity": {"none", "short", "medium", "long"},
    "rendering": {"visual", "mixed", "structured"},
}
SELECTION_CASE_COLUMNS = ("case_id", "style_id", "example_request", "signals", "avoid_styles", "reason")
SELECTION_CASE_MINIMUMS = {
    "dark-neon-tech": 2,
    "engineering-blueprint-infographic": 2,
    "tech-vector": 2,
    "editorial-handdrawn": 2,
    "retro-handdrawn-wash": 2,
    "editorial-infographic": 2,
}


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError("missing YAML frontmatter")
    result: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip()
    return result


def local_targets(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    targets = re.findall(r"\]\(([^)]+)\)|href=[\"']([^\"']+)[\"']", text)
    return [a or b for a, b in targets]


def check_local_links(path: Path, errors: list[str]) -> None:
    for raw in local_targets(path):
        target = raw.split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        candidate = (path.parent / target).resolve()
        if not candidate.exists():
            errors.append(f"{path}: missing local link {raw}")


def check_routing(path: Path, style_ids: set[str], errors: list[str]) -> None:
    try:
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line and not line.startswith("#")]
    except OSError as exc:
        errors.append(f"{path}: {exc}")
        return
    if not lines:
        errors.append(f"{path}: empty routing table")
        return
    header = tuple(lines[0].split("\t"))
    if header != ROUTING_COLUMNS:
        errors.append(f"{path}: expected columns {' '.join(ROUTING_COLUMNS)}")
        return
    rows: dict[str, dict[str, str]] = {}
    for line_number, line in enumerate(lines[1:], 2):
        values = line.split("\t")
        if len(values) != len(ROUTING_COLUMNS):
            errors.append(f"{path}:{line_number}: wrong column count")
            continue
        row = dict(zip(ROUTING_COLUMNS, values))
        style_id = row["id"]
        if style_id in rows:
            errors.append(f"{path}:{line_number}: duplicate style id {style_id}")
        rows[style_id] = row
        for column, allowed in ROUTING_VALUES.items():
            values_to_check = row[column].split(",") if column == "intent" else [row[column]]
            invalid = sorted(set(values_to_check) - allowed)
            if invalid:
                errors.append(f"{path}:{line_number}: invalid {column} value(s): {', '.join(invalid)}")
    route_ids = set(rows)
    for missing in sorted(style_ids - route_ids):
        errors.append(f"{path}: missing route for {missing}")
    for stale in sorted(route_ids - style_ids):
        errors.append(f"{path}: stale route for {stale}")


def check_selection_cases(path: Path, style_ids: set[str], errors: list[str]) -> None:
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle, delimiter="\t")
            if tuple(reader.fieldnames or ()) != SELECTION_CASE_COLUMNS:
                errors.append(f"{path}: expected columns {' '.join(SELECTION_CASE_COLUMNS)}")
                return
            rows = list(reader)
    except OSError as exc:
        errors.append(f"{path}: {exc}")
        return

    seen: set[str] = set()
    coverage: dict[str, int] = {}
    for line_number, row in enumerate(rows, 2):
        case_id = (row.get("case_id") or "").strip()
        style_id = (row.get("style_id") or "").strip()
        example_request = (row.get("example_request") or "").strip()
        signals = (row.get("signals") or "").strip()
        reason = (row.get("reason") or "").strip()
        avoid_styles = [item.strip() for item in (row.get("avoid_styles") or "").split(",") if item.strip()]
        if not case_id:
            errors.append(f"{path}:{line_number}: empty case_id")
        elif case_id in seen:
            errors.append(f"{path}:{line_number}: duplicate case_id {case_id}")
        seen.add(case_id)
        if style_id not in style_ids:
            errors.append(f"{path}:{line_number}: unknown style_id {style_id}")
        else:
            coverage[style_id] = coverage.get(style_id, 0) + 1
        unknown = sorted(set(avoid_styles) - style_ids)
        if unknown:
            errors.append(f"{path}:{line_number}: unknown avoid_styles: {', '.join(unknown)}")
        if style_id and style_id in avoid_styles:
            errors.append(f"{path}:{line_number}: primary style also listed in avoid_styles")
        if not signals:
            errors.append(f"{path}:{line_number}: empty signals")
        if not example_request:
            errors.append(f"{path}:{line_number}: empty example_request")
        if not reason:
            errors.append(f"{path}:{line_number}: empty reason")

    for style_id, minimum in sorted(SELECTION_CASE_MINIMUMS.items()):
        if style_id not in style_ids:
            errors.append(f"{path}: required selection style is missing from the style library: {style_id}")
        elif coverage.get(style_id, 0) < minimum:
            errors.append(f"{path}: expected at least {minimum} cases for {style_id}")


def check_collision_coverage(route_path: Path, cases_path: Path, errors: list[str]) -> None:
    try:
        routes = read_tsv(route_path)
        cases = read_tsv(cases_path)
    except OSError as exc:
        errors.append(f"route collision audit: {exc}")
        return
    for first, second in uncovered_collisions(routes, cases):
        errors.append(f"{route_path}: uncovered route collision {first['id']} <-> {second['id']}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    skill = root / "skills" / "zhijun-visuals"
    styles_dir = skill / "references" / "styles"
    errors: list[str] = []

    try:
        skill_meta = frontmatter(skill / "SKILL.md")
        if set(skill_meta) != {"name", "description"}:
            errors.append("SKILL.md: frontmatter must contain only name and description")
    except (OSError, ValueError) as exc:
        errors.append(f"SKILL.md: {exc}")

    styles = sorted(p for p in styles_dir.glob("*.md") if p.name != "index.md")
    metadata: list[tuple[Path, dict[str, str]]] = []
    for path in styles:
        try:
            meta = frontmatter(path)
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: {exc}")
            continue
        metadata.append((path, meta))
        if set(meta) != {"id", "name", "description"}:
            errors.append(f"{path}: frontmatter must contain id, name, description")
        if meta.get("id") != path.stem:
            errors.append(f"{path}: id does not match filename")
        text = path.read_text(encoding="utf-8")
        headings = set(re.findall(r"^## (.+)$", text, re.MULTILINE))
        for section in REQUIRED_STYLE_SECTIONS:
            if section not in headings:
                errors.append(f"{path}: missing section {section}")
        if "assets/examples/" in text:
            errors.append(f"{path}: runtime style must not depend on the display gallery")

    ids = [meta.get("id") for _, meta in metadata]
    for duplicate in sorted({item for item in ids if item and ids.count(item) > 1}):
        errors.append(f"duplicate style id: {duplicate}")

    check_routing(styles_dir / "routing.tsv", {item for item in ids if item}, errors)
    selection_cases = styles_dir / "selection-cases.tsv"
    check_selection_cases(selection_cases, {item for item in ids if item}, errors)
    check_collision_coverage(styles_dir / "routing.tsv", selection_cases, errors)

    index = styles_dir / "index.md"
    indexed_files = {
        Path(target).name
        for target in local_targets(index)
        if target.endswith(".md") and Path(target).parent == Path(".")
    }
    actual_files = {path.name for path in styles}
    for missing in sorted(actual_files - indexed_files):
        errors.append(f"styles/index.md: missing style {missing}")
    for stale in sorted(indexed_files - actual_files):
        errors.append(f"styles/index.md: stale style link {stale}")

    for path in root.rglob("*.md"):
        check_local_links(path, errors)

    readme = root / "README.md"
    gallery_refs = [target for target in local_targets(readme) if target.startswith("assets/examples/")]
    if not gallery_refs:
        errors.append("README.md: display gallery has no example references")

    if errors:
        print("skill validation failed")
        print("\n".join(f"- {error}" for error in errors))
        return 1

    case_count = sum(1 for line in selection_cases.read_text(encoding="utf-8").splitlines()[1:] if line.strip())
    print(f"skill validation passed: {len(styles)} styles, {case_count} selection cases checked, route collisions covered, local links checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
