#!/usr/bin/env python3
"""Downscale oversized screenshots so the doc archive stays a sane size.

Only still images (png/jpg/jpeg) wider than MAX_W are resized; animated GIFs
are left untouched because the animation is the content.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = os.path.join(ROOT, "images")
MAX_W = 1800

changed = 0
saved = 0
for dp, _, fns in os.walk(IMAGES):
    for fn in fns:
        if not fn.lower().endswith((".png", ".jpg", ".jpeg")):
            continue
        p = os.path.join(dp, fn)
        before = os.path.getsize(p)
        try:
            out = subprocess.run(
                ["sips", "-g", "pixelWidth", p],
                capture_output=True, text=True, timeout=60,
            ).stdout
            w = None
            for line in out.splitlines():
                if "pixelWidth:" in line:
                    w = int(line.split(":")[1].strip())
        except Exception as exc:  # noqa: BLE001
            print("skip %s: %r" % (p, exc))
            continue
        if not w or w <= MAX_W:
            continue
        try:
            subprocess.run(["sips", "-Z", str(MAX_W), p], capture_output=True,
                           timeout=300, check=True)
            after = os.path.getsize(p)
            changed += 1
            saved += before - after
            print("%6.1fMB -> %6.1fMB  %s" % (before / 1e6, after / 1e6, fn))
        except Exception as exc:  # noqa: BLE001
            print("FAIL %s: %r" % (p, exc))

print("\nresized %d files, saved %.1f MB" % (changed, saved / 1e6))
