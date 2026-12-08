"""Scene-Locked: The Milo Animation Formula.

Writes the animation formula for "Milo the Orange Cat and the Rain
Lantern" to /output/entry.txt. Deterministic, stdlib only: the text is
a fixed constant, so every run produces byte-identical output.
"""

import os

ENTRY = """MILO FORMULA — Scene-Locked
LOCK (paste verbatim every scene): Milo, orange tabby, head:body 1:1.4, amber eyes, white chest patch, striped tail tip; round paper lantern, amber glow #FFB347, right paw. Pixar-style 3D, teal-blue rainy night, 35mm f/2.8.
TEMPLATE: [LOCK]+Scene:<action>+Camera:<shot>+Light:<source>+Sound:<audio>+Motion:<move>.
WORKFLOW: 1) Char sheet: 3 angles+turntable, seed 42. 2) Keyframes, same LOCK, CFG 7, 30 steps. 3) Img2video 24fps, 5s/scene, motion 5/10. 4) Upscale 1080p, denoise 0.3. 5) Grade: teal shadows, amber highlights, LUT RainGlow. 6) Sound: rain -18dB, lantern hum 220Hz -24dB, piano C-major — same stems. 7) Reject frames where eye colour/tail tip drifts; regenerate.
SCENES: S1 rainy street, Milo under awning, wide, rain streaks. S2 lantern found, close-up, glow on whiskers. S3 Milo lifts lantern, low angle, puddle reflections. S4 lantern lights path home, tracking, rain softens, hum swells.
TOOLS: Midjourney v7, Runway Gen-4, Topaz, DaVinci Resolve."""


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
