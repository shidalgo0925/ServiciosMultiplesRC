#!/usr/bin/env bash
# Vista previa local — Servicios Múltiples RC
cd "$(dirname "$0")"
PORT="${PORT:-8790}"
echo "Servidor en http://127.0.0.1:${PORT}"
python3 -m http.server "$PORT" --bind 127.0.0.1
