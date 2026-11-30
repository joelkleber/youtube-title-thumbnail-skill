#!/usr/bin/env bash
# Optional per-skill hook run by the release workflow from this folder.
# $1 is the directory where extra release downloads should be written.
set -euo pipefail
python3 scripts/build_reference_library.py --output "$1/youtube-reference-library.html" --no-legacy
