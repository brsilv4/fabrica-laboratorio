#!/usr/bin/env bash
# Comando único de verificação: o mesmo aqui, no CI e nos portões da fábrica.
set -euo pipefail
cd "$(dirname "$0")"
ruff check .
ruff format --check .
python3 -m unittest discover -s testes -t .
