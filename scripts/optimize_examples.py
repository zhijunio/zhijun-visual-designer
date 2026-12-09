#!/usr/bin/env python3
"""Convert gallery PNGs to WebP and update repository-owned references."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--quality", type=int, default=90)
    parser.add_argument(
        "--remove-source",
        action="store_true",
        help="remove the original gallery PNGs after every reference uses WebP",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    gallery = root / "assets" / "examples"
    if not 0 <= args.quality <= 100:
        parser.error("--quality must be between 0 and 100")
    encoder = shutil.which("cwebp")
    if encoder is None:
        raise SystemExit("cwebp is required; install WebP tools before running this script")

    sources = sorted(gallery.glob("*/*.png"))
    if not sources:
        print("no gallery PNGs found; references may already use WebP")
        return 0

    for source in sources:
        target = source.with_suffix(".webp")
        subprocess.run(
            [encoder, "-quiet", "-q", str(args.quality), str(source), "-o", str(target)],
            check=True,
        )
        if not target.is_file() or target.stat().st_size == 0:
            raise SystemExit(f"encoder did not produce a valid file: {target}")

    markdown_files = sorted(root.rglob("*.md"))
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        updated = text
        for source in sources:
            relative = source.relative_to(root).as_posix()
            updated = updated.replace(relative, relative.removesuffix(".png") + ".webp")
        if updated != text:
            path.write_text(updated, encoding="utf-8")

    if args.remove_source:
        for source in sources:
            source.unlink()

    print(f"converted {len(sources)} gallery images to WebP at quality {args.quality}")
    if args.remove_source:
        print("removed original gallery PNGs after reference update")
    else:
        print("kept original gallery PNGs; rerun with --remove-source after review")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
