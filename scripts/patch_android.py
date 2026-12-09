"""Adds the microphone permission, the Pitch launcher icon, the dark splash and the signing setup to the generated Android project.

Run from the project root after `npx cap add android`.
"""
import os
import pathlib
import re

from PIL import Image

root = pathlib.Path(".")
main = root / "android" / "app" / "src" / "main"

# ---------- Manifest: the microphone ----------
manifest = main / "AndroidManifest.xml"
text = manifest.read_text()
permissions = """    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />
"""
assert "</manifest>" in text, "unexpected manifest layout"
text = text.replace("</manifest>", permissions + "</manifest>", 1)
manifest.write_text(text)

# ---------- Launcher icon: made from icons/icon-maskable-512.png ----------
src = Image.open(root / "icons" / "icon-maskable-512.png").convert("RGBA")
bg = src.getpixel((2, 2))
bg_hex = "#%02X%02X%02X" % bg[:3]
# size in pixels for each density: legacy icon (48 dp) and adaptive layer (108 dp)
densities = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
for name, scale in densities.items():
    d = main / "res" / ("mipmap-" + name)
    d.mkdir(parents=True, exist_ok=True)
    legacy = round(48 * scale)
    for f in ("ic_launcher.png", "ic_launcher_round.png"):
        src.resize((legacy, legacy), Image.LANCZOS).save(d / f)
    layer = round(108 * scale)
    inner = round(layer * 0.8)  # keeps the artwork inside the visible part of the adaptive icon
    canvas = Image.new("RGBA", (layer, layer), (0, 0, 0, 0))
    canvas.paste(src.resize((inner, inner), Image.LANCZOS), ((layer - inner) // 2, (layer - inner) // 2))
    canvas.save(d / "ic_launcher_foreground.png")

values = main / "res" / "values"
(values / "ic_launcher_background.xml").write_text(
    """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">%s</color>
</resources>
""" % bg_hex
)
(values / "pitch_colors.xml").write_text(
    """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="pitch_splash_bg">#0F1518</color>
</resources>
"""
)

# Android 12 and later show the system splash: dark background with the icon.
styles = values / "styles.xml"
css = styles.read_text()
needle = '<item name="android:background">@drawable/splash</item>'
assert css.count(needle) == 1, "unexpected styles.xml layout"
css = css.replace(
    needle,
    needle
    + '\n        <item name="windowSplashScreenBackground">@color/pitch_splash_bg</item>'
    + '\n        <item name="windowSplashScreenAnimatedIcon">@mipmap/ic_launcher_foreground</item>',
)
styles.write_text(css)

# ---------- Version: rises with every build so Android always sees a newer app ----------
gradle = root / "android" / "app" / "build.gradle"
g = gradle.read_text()
code = int(os.environ.get("GITHUB_RUN_NUMBER", "1"))
g, n = re.subn(r"versionCode \d+", "versionCode %d" % code, g, count=1)
assert n == 1, "versionCode line not found"
g, n = re.subn(r'versionName "[^"]*"', 'versionName "1.0.%d"' % code, g, count=1)
assert n == 1, "versionName line not found"

# ---------- Signing: the fixed key, read from the environment (the workflow sets it from GitHub secrets) ----------
old = "    buildTypes {\n        release {"
assert g.count(old) == 1, "buildTypes block not found"
g = g.replace(old, """    signingConfigs {
        pitch {
            storeFile file("../../signing/pitch.keystore")
            storeType "pkcs12"
            storePassword System.getenv("KEYSTORE_PASSWORD")
            keyAlias System.getenv("KEY_ALIAS")
            keyPassword System.getenv("KEY_PASSWORD")
        }
    }
    buildTypes {
        debug {
            signingConfig signingConfigs.pitch
        }
        release {""")
gradle.write_text(g)

print("Android project patched")
