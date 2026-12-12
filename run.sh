#!/bin/sh
# Start pixel2svg on http://127.0.0.1:8000 (set PORT to use another port).
set -e
cd "$(dirname "$0")"

# The first run creates a local environment. Needs uv, or Python 3.12 or newer.
if [ ! -x .venv/bin/uvicorn ]; then
  if command -v uv >/dev/null; then
    uv venv --allow-existing --python 3.12 .venv
    uv pip install --python .venv/bin/python -r requirements.txt
  else
    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
  fi
fi

exec .venv/bin/uvicorn app:app --host 127.0.0.1 --port "${PORT:-8000}"
