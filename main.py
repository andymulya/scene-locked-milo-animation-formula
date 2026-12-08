"""Write the formula for make.fun's Milo Animation Formula bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The 998-character formula packs the four things the brief asks for into
one text: a verbatim character/style LOCK pasted into every shot (same
cat, same stripes, scarf, palette), a prompt template, a concrete
workflow with settings (character sheet, storyboard keyframes at denoise
0.35, 4s image-to-video at motion 3/10 with first+last-frame control,
24fps, 1080p upscale, drift rejection), a sound lock (rain bed, piano
motif, lantern hum, one reused meow), and a five-scene application from
the rainy street to the lantern's glow, ending on scene 1's framing.
"""

import os
from pathlib import Path

TEXT = """LOCK (verbatim every shot): Milo, round orange tabby, cream muzzle/belly, 3 forehead stripes, teal scarf, amber eyes; painterly 2D, ink outlines, teal rain vs warm amber, 16:9. NEG: extra limbs, marking drift, text, photoreal.
PROMPT: [LOCK]+[action]+[camera: slow dolly/pan, eye-level]+[light: wet reflections, lantern-glow key]+[char ref + seed].
WORKFLOW: 1) Approve character sheet (front/side/expressions) + lantern prop sheet. 2) Storyboard 5 keyframes, img2img denoise 0.35, one seed family. 3) Animate 4s each, image-to-video, motion 3/10, first+last-frame control, 24fps, upscale 1080p. 4) Reject stripe/scarf/palette drift; reroll seed+1 only.
SOUND LOCK: same rain bed -18dB, 3-note piano motif per scene, lantern hum swelling on glow, no dialogue, one reused chirp-meow.
SCENES: 1 rainy street, Milo finds unlit lantern; 2 carries it past puddles; 3 awning shelter, shakes off rain; 4 lantern flickers, hum rises; 5 glow blooms, rain turns gold, Milo curls beside it, framing = scene 1."""


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"text is {len(TEXT)} characters, must be 1-1000")
    if not any(not c.isspace() for c in TEXT):
        raise ValueError("text must contain a non-whitespace character")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(TEXT, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != TEXT:
        raise ValueError("entry.txt on disk does not match the text")


if __name__ == "__main__":
    main()
