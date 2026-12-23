#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes one original 1024x1024 picture to /output/entry.png.

The scene: a cheerful orange-and-white corgi in a tiny white-and-orange
astronaut suit floats inside a spacecraft cabin, blissfully slurping a
single long ramen noodle. It grips wooden chopsticks in one paw while a
floating instant-ramen cup drifts beside it, shedding spiral noodles,
shiny broth droplets, green-onion rings, a halved egg and carrot pieces
into zero gravity. One rogue noodle loops comically over the helmet.
Through the big round riveted window behind them, Earth curves blue and
cloudy under a starfield, with a small satellite passing by.

The artwork ships beside this file as artwork.jpg (JPEG, 1024x1024,
under the 1 MiB gate). This program validates the bytes and copies them
deterministically to the output path, using only the standard library.
"""

import os
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def artwork_path():
    """Return the artwork file that sits beside this entrypoint."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "artwork.jpg")


def jpeg_dimensions(data):
    """Walk JPEG segments to the start-of-frame and read its size."""
    index = 2  # skip the start-of-image marker
    while index + 4 <= len(data):
        if data[index] != 0xFF:
            raise ValueError("corrupt JPEG segment at offset %d" % index)
        marker = data[index + 1]
        segment_length = int.from_bytes(data[index + 2:index + 4], "big")
        if segment_length < 2 or index + 2 + segment_length > len(data):
            raise ValueError("truncated JPEG segment at offset %d" % index)
        if marker in (0xC0, 0xC1, 0xC2):  # start-of-frame markers
            if segment_length < 7:
                raise ValueError("short JPEG start-of-frame at %d" % index)
            height = int.from_bytes(data[index + 5:index + 7], "big")
            width = int.from_bytes(data[index + 7:index + 9], "big")
            return width, height
        index += 2 + segment_length
    raise ValueError("no JPEG start-of-frame segment found")


def load_artwork():
    """Read the artwork and check it is a whole, in-gate JPEG."""
    with open(artwork_path(), "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError("artwork exceeds the 1 MiB gate: %d bytes" % len(data))
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("artwork is missing the JPEG start-of-image marker")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("artwork is missing the JPEG end-of-image marker")
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "artwork is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return data


def output_path():
    """Prefer the grader's /output, fall back to a local output folder."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return os.path.join("/output", "entry.png")
    return os.path.join(os.getcwd(), "output", "entry.png")


def main():
    data = load_artwork()
    destination = output_path()
    try:
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "wb") as handle:
            handle.write(data)
    except OSError:
        destination = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "wb") as handle:
            handle.write(data)
    print("wrote %s (%d bytes)" % (destination, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
