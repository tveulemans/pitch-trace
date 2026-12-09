#!/usr/bin/env bash
# Copies the web app into www/, the folder Capacitor packages. The website itself is served from the repository root.
set -euo pipefail
rm -rf www
mkdir -p www
cp index.html app.js exercises.js library.js midi.js pitch.js scoreimport.js scoring.js sync.js styles.css manifest.webmanifest sw.js www/
cp -r icons kit www/
echo "www/ ready: $(find www -type f | wc -l) files"
