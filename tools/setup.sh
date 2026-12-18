#!/usr/bin/env bash
# Builds everything in tools/ that is not in git: the Python environments and the model files.
# For the maintainer only; agents use tools/ read-only.
#
#   tools/setup.sh
#
# Installs pinned versions from the *.lock.txt files when they exist, then refreshes the locks.
# To add a package for everyone, add it to requirements.txt, delete requirements.lock.txt and rerun.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$here"
python="${PYTHON:-python3.11}"
export HF_HOME="$here/.cache/huggingface" XDG_CACHE_HOME="$here/.cache" HF_HUB_OFFLINE=0

build() {  # build VENV REQUIREMENTS LOCK
    [ -x "$1/bin/python" ] || "$python" -m venv "$1"
    "$1/bin/pip" install --quiet --no-cache-dir --upgrade pip
    if [ -f "$3" ]; then src="$3"; else src="$2"; fi
    "$1/bin/pip" install --no-cache-dir -r "$src"
    "$1/bin/pip" freeze > "$3"
}
build .venv requirements.txt requirements.lock.txt
build .venv-vllm requirements-vllm.txt requirements-vllm.lock.txt

# Model weights: the Surya OCR model for vLLM, then marker's own models and font, which
# marker downloads on its first conversion (here of a one-page PDF).
.venv/bin/python -c "from huggingface_hub import snapshot_download; snapshot_download('datalab-to/surya-ocr-2.5')"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
.venv/bin/python -c "
import pymupdf, sys
doc = pymupdf.open(); page = doc.new_page()
page.insert_text((72, 72), 'Theorem 1. For all n, 1 + 2 + ... + n = n(n+1)/2.')
doc.save(sys.argv[1])" "$tmp/probe.pdf"
.venv/bin/python pdf2md.py --mode fast "$tmp/probe.pdf" -o "$tmp"
echo "setup.sh: done"
