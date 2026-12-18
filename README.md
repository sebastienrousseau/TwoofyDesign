# TwoofyDesign

Canonical design system, UX/UI assets, and multi-platform App Store / OS icon generator for **Twoofy** (`twoofy.com` / `twoofy.app`).

## Target Platforms Covered

- **iOS & iPadOS**: `Platforms/Apple/iOS/AppIcon.appiconset` (20pt–1024pt)
- **macOS**: `Platforms/Apple/macOS/AppIcon.appiconset` (16px–512px@2x)
- **tvOS**: `Platforms/Apple/tvOS/` (`icon-1280x768.png`, `icon-400x240.png`)
- **Android & Android TV**: `Platforms/Android/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/` + `tv_banner.png` (`320×180`)
- **Linux (Debian / CachyOS / Arch / Fedora / Red Hat)**: `Platforms/Linux/hicolor/{16..512}x{16..512}/apps/twoofy.png`
- **Web / PWA**: `Platforms/Web/` (`favicon-16x16.png`, `favicon-32x32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`)

## Regenerate All Icons

```sh
python3 Scripts/generate-icons.py
```

Versioned `v*` tags automatically publish `twoofy-design-<tag>.tar.gz` and `checksums.sha256` on GitHub Releases so `TwoofyApp` and downstream tools can always fetch the latest design release.
