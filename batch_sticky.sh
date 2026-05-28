#!/usr/bin/env bash
set -euo pipefail

# Batch-add a sticky note (burned in) to page 1 of every PDF in a directory.
# Requires: python3, PyMuPDF, and the add_sticky.py script (from earlier) in the same directory (or adjust path).
#
# Usage:
#   ./batch_sticky.sh /path/to/pdfs "_STICKY" "Your note text here" [drop_cm]
#
# Examples:
#   ./batch_sticky.sh . "_reviewed" "Reviewed by Alice" 3
#   ./batch_sticky.sh ./in "_note" "Submit by Friday" 1.5

if [[ $# -lt 3 || $# -gt 4 ]]; then
  echo "Usage: $0 PDF_DIR SUFFIX NOTE_TEXT [DROP_CM]" >&2
  exit 2
fi

PDF_DIR="$1"
SUFFIX="$2"
NOTE_TEXT="$3"
DROP_CM="${4:-3}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ADD_STICKY_PY="${SCRIPT_DIR}/add_sticky.py"

if [[ ! -f "$ADD_STICKY_PY" ]]; then
  echo "Error: add_sticky.py not found at: $ADD_STICKY_PY" >&2
  echo "Put add_sticky.py next to this script, or edit ADD_STICKY_PY to point to it." >&2
  exit 1
fi

shopt -s nullglob

pdfs=("$PDF_DIR"/*.pdf "$PDF_DIR"/*.PDF)
if (( ${#pdfs[@]} == 0 )); then
  echo "No PDF files found in: $PDF_DIR" >&2
  exit 0
fi

for in_pdf in "${pdfs[@]}"; do
  base="$(basename "$in_pdf")"
  name="${base%.*}"
  ext="${base##*.}"  # preserve original extension case
  out_pdf="${PDF_DIR}/${name}${SUFFIX}.${ext}"

  echo "Processing: $base -> $(basename "$out_pdf")"
  python3 "$ADD_STICKY_PY" "$in_pdf" "$out_pdf" "$NOTE_TEXT" --drop-cm "$DROP_CM"
done
