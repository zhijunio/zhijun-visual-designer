#!/usr/bin/env python3
"""Remove a uniform chroma-key background and write a transparent PNG.

Requires Pillow. The source image is never modified.

Usage:
    python3 cutout.py source.png transparent.png --key '#00ff00'
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


def parse_color(value: str) -> tuple[int, int, int]:
    value = value.strip().removeprefix("#")
    if len(value) != 6:
        raise argparse.ArgumentTypeError("key color must be a six-digit hex value")
    try:
        return tuple(int(value[index:index + 2], 16) for index in (0, 2, 4))  # type: ignore[return-value]
    except ValueError as error:
        raise argparse.ArgumentTypeError("key color must be a six-digit hex value") from error


def smoothstep(value: float) -> float:
    value = max(0.0, min(1.0, value))
    return value * value * (3.0 - 2.0 * value)


def remove_key(
    source: Path,
    destination: Path,
    key: tuple[int, int, int],
    transparent_threshold: int,
    opaque_threshold: int,
) -> tuple[int, int]:
    image = Image.open(source).convert("RGBA")
    pixels = image.load()
    transparent = partial = 0
    key_channels = [index for index, channel in enumerate(key) if channel >= 128]
    other_channels = [index for index in range(3) if index not in key_channels]

    for y in range(image.height):
        for x in range(image.width):
            red, green, blue, source_alpha = pixels[x, y]
            color = (red, green, blue)
            distance = max(abs(color[i] - key[i]) for i in range(3))
            if distance <= transparent_threshold:
                alpha = 0
            elif distance >= opaque_threshold:
                alpha = 255
            else:
                ratio = (distance - transparent_threshold) / (
                    opaque_threshold - transparent_threshold
                )
                alpha = round(255 * smoothstep(ratio))
            alpha = round(alpha * source_alpha / 255)

            if alpha <= 8:
                pixels[x, y] = (0, 0, 0, 0)
                transparent += 1
                continue

            # Neutralize key-color spill in antialiased edge pixels.
            if alpha < 252 and key_channels and other_channels:
                channels = [red, green, blue]
                neutral_edge = max(channels[i] for i in other_channels)
                for index in key_channels:
                    channels[index] = min(channels[index], neutral_edge)
                red, green, blue = channels
            pixels[x, y] = (red, green, blue, alpha)
            if alpha < 255:
                partial += 1

    destination.parent.mkdir(parents=True, exist_ok=True)
    image.save(destination, format="PNG")
    return transparent, partial


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="uniform chroma-key source image")
    parser.add_argument("destination", type=Path, help="transparent PNG output")
    parser.add_argument("--key", required=True, type=parse_color, help="background key, e.g. '#00ff00'")
    parser.add_argument("--transparent-threshold", type=int, default=12)
    parser.add_argument("--opaque-threshold", type=int, default=220)
    args = parser.parse_args()

    if not args.source.is_file():
        parser.error(f"source image not found: {args.source}")
    if args.source.resolve() == args.destination.resolve():
        parser.error("source and destination paths must differ")
    if args.destination.suffix.lower() != ".png":
        parser.error("destination must use the .png extension")
    if not 0 <= args.transparent_threshold < args.opaque_threshold <= 255:
        parser.error("thresholds must satisfy 0 <= transparent < opaque <= 255")

    transparent, partial = remove_key(
        args.source,
        args.destination,
        args.key,
        args.transparent_threshold,
        args.opaque_threshold,
    )
    key_hex = "#" + "".join(f"{channel:02x}" for channel in args.key)
    print(f"cutout: {args.source} -> {args.destination}")
    print(f"key: {key_hex}; transparent pixels: {transparent}; partial-alpha pixels: {partial}")


if __name__ == "__main__":
    main()
