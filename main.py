#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula — a prompt template, a locked design/sound bible, a
concrete workflow with tool chain and settings, and the scene-by-scene
application to Milo the Orange Cat and the Rain Lantern — to
/output/entry.txt (the gate requires 1-1000 UTF-8 characters).
"""

import os

ENTRY = """MILO'S RAIN LANTERN - 30-SCENE LOCKED FORMULA
LOCK (paste verbatim atop every scene prompt): Milo, orange tabby, amber eyes, cream belly, blue scarf, 2:3 head:body, cel-shaded 3D, warm rim light. Rain: soft drizzle, puddle reflections. Lantern: paper lantern, amber glow #FFB347, hum 60 Hz.
TEMPLATE: [LOCK] Scene N: <beat> [CAMERA] [SOUND].
STORY: 1-5 rainy street, Milo finds lantern; 6-12 lantern lights alleys, Milo meets friends; 13-20 storm, lantern dims, Milo shelters it; 21-26 lantern relights, town glows; 27-30 dawn, lantern rises, Milo waves.
SOUND: rain loop -18 dB, lantern hum -24 dB, piano motif C major, Milo meows only.
WORKFLOW: 1) 30 stills, Midjourney --ar 16:9 --style raw seed 42; 2) animate Runway Gen-4, 24 fps, motion 5, camera locked; 3) upscale Topaz 4K; 4) grade DaVinci, teal-amber LUT, grain 8%; 5) mix -14 LUFS.
CAMERA: eye-level, slow push-in, 35mm, no shake.
CHECK: same seed, lock line and LUT every scene; reject any frame where scarf, glow or proportions drift."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
