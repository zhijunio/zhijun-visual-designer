#!/usr/bin/env python3
"""Remove display-gallery sections from runtime style rules."""

from __future__ import annotations

import argparse
from pathlib import Path


GALLERY_MARKERS = ("\n## 风格示例", "\n风格示例：")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    styles_dir = args.root.resolve() / "skills" / "zhijun-visuals" / "references" / "styles"
    changed = 0
    for path in sorted(styles_dir.glob("*.md")):
        if path.name == "index.md":
            continue
        text = path.read_text(encoding="utf-8")
        cut_at = [text.find(marker) for marker in GALLERY_MARKERS if text.find(marker) >= 0]
        if not cut_at:
            continue
        updated = text[: min(cut_at)].rstrip() + "\n"
        path.write_text(updated, encoding="utf-8")
        changed += 1
    print(f"removed display-gallery sections from {changed} runtime style files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
