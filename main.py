#!/usr/bin/env python3
"""Write the short story to /output/entry.txt.

Deterministic: the same fixed text is written on every run.
"""

import os

STORY = """Mara collects goodbyes. At the dusk train station where her father works the ticket gate, she keeps a glass jar for every farewell she hears — a soldier's "wait for me", a grandmother's "be brave" — and at night the jars glow on her windowsill, each word a small warm light.

Her own jar stays empty. Her father never said goodbye. He left before the first train one morning, calling over his shoulder, "I'll be back for breakfast."

Years later the station closes. Mara, grown, packs the jars away — and drops his empty one. It shatters on the platform. And from the broken glass, his voice rises, clear as that morning: "I'll be back for breakfast. Keep the light on."

She understands at last. He never said goodbye at all. It was a promise, waiting all these years to be kept.

That night she sets every jar along the platform edge, and the whole town comes to watch them shine brighter than the station lamps."""

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
