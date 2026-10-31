#!/bin/zsh
set -e
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
python3 app/run.py --page-size 4096 --frames 4 8 16 32 64
printf '\nFinished. Results are in the results folder.\n'
