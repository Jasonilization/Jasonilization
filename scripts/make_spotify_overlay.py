#!/usr/bin/env python3
"""Composite the Bocchi gif onto the Spotify recently-played card.

GitHub strips CSS from READMEs, so a live transparent overlay of two separate
images is impossible — instead we bake Bocchi onto a snapshot of the card.
The scheduled workflow re-fetches the card and re-runs this so the card data
stays reasonably fresh.

Usage:
  python3 make_spotify_overlay.py --card card.png --bocchi bocchi.gif --out out.gif
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter

# Render/composite at 2x, then downscale for crisp output.
# Card PNGs fed in should be 2x the intended display width (e.g. 1440 -> 720).
FINAL_WIDTH = 760
SCALE = 2

# Bocchi placement on the final-width card.
BOCCHI_HEIGHT_FRAC = 0.5    # of card height
MARGIN_RIGHT = 0            # flush into the bottom-right corner
MARGIN_BOTTOM = 0
SHADOW_OFFSET = 6           # px downward on the final card
SHADOW_BLUR = 5             # px radius on the final card
SHADOW_ALPHA = 60           # 0-255
FEATHER_ERODE = 1           # px shrunk before the fade, at final scale
FEATHER_BLUR = 2.5          # px edge fade, at final scale


def build(card_path: Path, bocchi_path: Path, out_path: Path) -> None:
    card = Image.open(card_path).convert("RGBA")
    W, H = card.size  # e.g. 1240x656 for a 620x328 card at 2x

    bocchi = Image.open(bocchi_path)
    n_frames = getattr(bocchi, "n_frames", 1)

    # Materialize every frame up front — lazily seeking while compositing
    # trips over PIL's GIF frame state and can silently yield one frame.
    frames, durations = [], []
    for i in range(n_frames):
        bocchi.seek(i)
        frames.append(bocchi.convert("RGBA"))
        durations.append(bocchi.info.get("duration", 90))
    if len({f.tobytes() for f in frames}) != n_frames:
        print(" warning: source gif has repeated frames", file=sys.stderr)

    target_h = round((H / SCALE) * BOCCHI_HEIGHT_FRAC) * SCALE
    ratio = target_h / frames[0].height
    target_w = round(frames[0].width * ratio)
    x = W - target_w - MARGIN_RIGHT * SCALE
    y = H - target_h - MARGIN_BOTTOM * SCALE
    card_mask = card.getchannel("A")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for i, frame in enumerate(frames):
            frame = frame.resize((target_w, target_h), Image.LANCZOS)

            # Feather the silhouette: shrink slightly, blur the alpha, and
            # keep the softer of the two so edges fade into the card.
            alpha = frame.getchannel("A")
            feather = alpha.filter(ImageFilter.MinFilter(FEATHER_ERODE * 2 * SCALE + 1))
            feather = feather.filter(ImageFilter.GaussianBlur(FEATHER_BLUR * SCALE))
            feather = ImageChops.darker(alpha, feather)
            frame.putalpha(feather)

            base = card.copy()

            # Soft drop shadow so the sticker reads against the card.
            shadow = Image.new("RGBA", frame.size, (0, 0, 0, 0))
            solid = Image.new("RGBA", frame.size, (0, 0, 0, SHADOW_ALPHA))
            shadow.paste(solid, mask=feather)
            shadow = shadow.filter(ImageFilter.GaussianBlur(SHADOW_BLUR * SCALE))
            base.alpha_composite(shadow, (x, y + SHADOW_OFFSET * SCALE))
            base.alpha_composite(frame, (x, y))

            # Flush placement overflows the rounded corner — clip to the card.
            base.putalpha(ImageChops.darker(base.getchannel("A"), card_mask))

            final = base.resize((W // SCALE, H // SCALE), Image.LANCZOS)
            final.save(tmp / f"frame_{i:03d}.png")

        # Build the palette from the first frame, then apply it to the
        # sequence. reserve_transparent keeps the rounded corners clear.
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error",
             "-i", str(tmp / "frame_000.png"),
             "-vf", "palettegen=reserve_transparent=1",
             str(tmp / "palette.png")],
            check=True,
        )
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error",
             "-framerate", "100/9", "-i", str(tmp / "frame_%03d.png"),
             "-i", str(tmp / "palette.png"),
             "-lavfi", "paletteuse=alpha_threshold=128:dither=bayer:bayer_scale=4",
             "-loop", "0",
             str(out_path)],
            check=True,
        )

    size_kb = out_path.stat().st_size // 1024
    # Sanity check: reopen and confirm the animation actually moves.
    # (Avoid getbbox() on RGBA diffs — Pillow 11 makes it alpha-only.)
    out = Image.open(out_path)
    prev = None
    changed = 0
    for i in range(out.n_frames):
        out.seek(i)
        cur = out.convert("RGB")
        if prev is not None:
            if any(hi > 0 for _, hi in ImageChops.difference(prev, cur).getextrema()):
                changed += 1
        prev = cur
    print(f" wrote {out_path} ({out.n_frames} frames, {changed} animated steps, {size_kb} KB)")
    if changed == 0:
        print(" ERROR: output gif is frozen!", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--card", required=True, help="rendered card PNG (any scale, ideally 2x width)")
    ap.add_argument("--bocchi", required=True, help="overlay gif with alpha")
    ap.add_argument("--out", required=True, help="output gif path")
    args = ap.parse_args()
    build(Path(args.card), Path(args.bocchi), Path(args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
