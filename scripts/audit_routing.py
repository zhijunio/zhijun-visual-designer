#!/usr/bin/env python3
"""Report route candidates that share the same coarse routing signature."""

from __future__ import annotations

import argparse
import csv
import sys
from itertools import combinations
from pathlib import Path


ROUTE_KEYS = ("family", "density", "text_capacity", "rendering")


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def overlaps(first: dict[str, str], second: dict[str, str]) -> bool:
    if any(first[key] != second[key] for key in ROUTE_KEYS):
        return False
    return bool(set(first["intent"].split(",")) & set(second["intent"].split(",")))


def find_collisions(routes: list[dict[str, str]]) -> list[tuple[dict[str, str], dict[str, str]]]:
    return [pair for pair in combinations(routes, 2) if overlaps(*pair)]


def selection_case_pairs(cases: list[dict[str, str]]) -> set[frozenset[str]]:
    return {
        frozenset((row["style_id"], avoided.strip()))
        for row in cases
        for avoided in row["avoid_styles"].split(",")
        if avoided.strip()
    }


def uncovered_collisions(
    routes: list[dict[str, str]], cases: list[dict[str, str]]
) -> list[tuple[dict[str, str], dict[str, str]]]:
    covered_pairs = selection_case_pairs(cases)
    return [
        pair for pair in find_collisions(routes)
        if frozenset((pair[0]["id"], pair[1]["id"])) not in covered_pairs
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--strict", action="store_true", help="fail when a collision has no selection case")
    args = parser.parse_args()

    styles_dir = args.root.resolve() / "skills" / "zhijun-visuals" / "references" / "styles"
    routes = read_tsv(styles_dir / "routing.tsv")
    cases = read_tsv(styles_dir / "selection-cases.tsv")
    collisions = find_collisions(routes)
    uncovered = uncovered_collisions(routes, cases)
    covered = [pair for pair in collisions if pair not in uncovered]

    print(f"route collisions: {len(collisions)}")
    print(f"covered by selection cases: {len(covered)}")
    print(f"uncovered: {len(uncovered)}")
    for first, second in uncovered:
        shared_intents = sorted(set(first["intent"].split(",")) & set(second["intent"].split(",")))
        print(
            f"- {first['id']} <-> {second['id']} "
            f"(family={first['family']}, intent={','.join(shared_intents)}, "
            f"density={first['density']}, text={first['text_capacity']}, rendering={first['rendering']})"
        )

    if args.strict and uncovered:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
