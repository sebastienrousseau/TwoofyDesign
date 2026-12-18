#!/usr/bin/env python3
"""Generate all OS & App Store icon matrices for Twoofy from Master/twoofy-icon-1024.png."""

import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER = ROOT / "Master" / "twoofy-icon-1024.png"

def save_resized(out: Path, width: int, height: int) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    if width == height:
        cmd = ["magick", str(MASTER), "-resize", f"{width}x{height}!", str(out)]
    else:
        cmd = [
            "magick", str(MASTER),
            "-resize", f"{width}x{height}^",
            "-gravity", "center",
            "-extent", f"{width}x{height}",
            str(out),
        ]
    subprocess.run(cmd, check=True)

def main() -> None:
    if not MASTER.exists():
        raise SystemExit(f"Missing master icon at {MASTER}")

    # 1. iOS / iPadOS AppIcon.appiconset
    ios_dir = ROOT / "Platforms/Apple/iOS/AppIcon.appiconset"
    ios_specs = [
        ("iphone", "20x20", 2, 40), ("iphone", "20x20", 3, 60),
        ("iphone", "29x29", 2, 58), ("iphone", "29x29", 3, 87),
        ("iphone", "40x40", 2, 80), ("iphone", "40x40", 3, 120),
        ("iphone", "60x60", 2, 120), ("iphone", "60x60", 3, 180),
        ("ipad", "20x20", 1, 20), ("ipad", "20x20", 2, 40),
        ("ipad", "29x29", 1, 29), ("ipad", "29x29", 2, 58),
        ("ipad", "40x40", 1, 40), ("ipad", "40x40", 2, 80),
        ("ipad", "76x76", 1, 76), ("ipad", "76x76", 2, 152),
        ("ipad", "83.5x83.5", 2, 167),
        ("ios-marketing", "1024x1024", 1, 1024),
    ]
    ios_images = []
    for idiom, size_pt, scale, px in ios_specs:
        fname = f"icon-{idiom}-{size_pt}@{scale}x.png"
        save_resized(ios_dir / fname, px, px)
        ios_images.append({"idiom": idiom, "size": size_pt, "scale": f"{scale}x", "filename": fname})
    (ios_dir / "Contents.json").write_text(json.dumps({"images": ios_images, "info": {"version": 1, "author": "xcode"}}, indent=2) + "\n")

    # 2. macOS AppIcon.appiconset
    mac_dir = ROOT / "Platforms/Apple/macOS/AppIcon.appiconset"
    mac_images = []
    for pt in [16, 32, 128, 256, 512]:
        for scale in [1, 2]:
            px = pt * scale
            fname = f"icon_{pt}x{pt}{'@2x' if scale == 2 else ''}.png"
            save_resized(mac_dir / fname, px, px)
            mac_images.append({"idiom": "mac", "size": f"{pt}x{pt}", "scale": f"{scale}x", "filename": fname})
    (mac_dir / "Contents.json").write_text(json.dumps({"images": mac_images, "info": {"version": 1, "author": "xcode"}}, indent=2) + "\n")

    # 3. tvOS App Store & Home Screen Icons
    save_resized(ROOT / "Platforms/Apple/tvOS/AppIcon-1280x768.png", 1280, 768)
    save_resized(ROOT / "Platforms/Apple/tvOS/AppIcon-400x240.png", 400, 240)
    save_resized(ROOT / "Platforms/Apple/tvOS/TopShelf-1920x720.png", 1920, 720)

    # 4. Android & Android TV
    android_densities = [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]
    for density, px in android_densities:
        save_resized(ROOT / f"Platforms/Android/mipmap-{density}/ic_launcher.png", px, px)
        save_resized(ROOT / f"Platforms/Android/mipmap-{density}/ic_launcher_round.png", px, px)
    save_resized(ROOT / "Platforms/Android/playstore-icon-512.png", 512, 512)
    save_resized(ROOT / "Platforms/Android/mipmap-xhdpi/tv_banner.png", 320, 180)

    # 5. Linux hicolor (Debian / CachyOS / Arch / Fedora / Red Hat)
    for px in [16, 24, 32, 48, 64, 128, 256, 512]:
        save_resized(ROOT / f"Platforms/Linux/hicolor/{px}x{px}/apps/twoofy.png", px, px)

    # 6. Web / PWA / Favicons
    for fname, px in [("favicon-16x16.png", 16), ("favicon-32x32.png", 32), ("apple-touch-icon.png", 180), ("icon-192.png", 192), ("icon-512.png", 512)]:
        save_resized(ROOT / "Platforms/Web" / fname, px, px)

    # 7. Write SHA-256 manifest
    manifest = []
    for folder in ["Platforms", "Sprites"]:
        folder_path = ROOT / folder
        if not folder_path.exists():
            continue
        for p in sorted(folder_path.rglob("*")):
            if p.is_file():
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
                manifest.append(f"{digest}  {p.relative_to(ROOT).as_posix()}")
    (ROOT / "checksums.sha256").write_text("\n".join(manifest) + "\n")
    print(f"Generated {len(manifest)} design files and checksums.sha256")

if __name__ == "__main__":
    main()
