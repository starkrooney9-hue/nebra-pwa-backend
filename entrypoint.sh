#!/bin/sh
set -e
PORT_VAL="${PORT:-8000}"
case "$PORT_VAL" in
  ''|*[!0-9]*) PORT_VAL=8000 ;;
esac
exec uvicorn app.main:app --host 0.0.0.0 --port "$PORT_VAL"
