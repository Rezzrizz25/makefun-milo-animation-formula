#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt. Stdlib only, no network,
deterministic output.
"""

import os

FORMULA = (
    "MILO FORMULA: Milo the Orange Cat and the Rain Lantern\n"
    "\n"
    "TEMPLATE: [CHAR]+[action]+[VISUAL], seed 4217, 24fps, 1920x1080.\n"
    "\n"
    "CHAR LOCK (verbatim every scene): 'Milo, orange tabby, round face, "
    "big amber eyes, pink nose, white chest, short tail, crooked tip, "
    "head:body 1:1.2, 3D Pixar fur.'\n"
    "\n"
    "VISUAL LOCK: teal-blue rainy night, amber lantern key light, 35mm, "
    "push-in.\n"
    "\n"
    "SOUND LOCK: rain -18dB; lantern hum 220Hz -24dB; piano 72BPM "
    "A-minor, same motif; no narration, mews only.\n"
    "\n"
    "WORKFLOW: 1) Sheet front/side/back, Midjourney v6, seed 4217. "
    "2) Each scene 5s, same seed + sheet as ref. 3) Topaz upscale, "
    "denoise 0.3. 4) DaVinci: teal-orange LUT, rain overlay, mix per "
    "Sound Lock. 5) First/last frame vs sheet; reject drift >5%.\n"
    "\n"
    "SCENES: 1 Rainy street: Milo under awning, wide shot, wet cobbles "
    "mirror glow. 2 The lantern: close-up, amber light in Milo's eyes. "
    "3 Carrying it home: tracking, rain softens, hum rises. 4 The glow: "
    "Milo asleep beside lantern, warm light fills room, rain fades to "
    "whisper."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
