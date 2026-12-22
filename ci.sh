#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/check_public_boundary.py
cd runtime
export PYTHONDONTWRITEBYTECODE=1
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
python3 -m unittest discover -s tests -v
python3 -m aent.runner run --out "$scratch/pilot" --seed 20261222
python3 -m aent.runner verify --out "$scratch/pilot"
python3 -m aent.assessment init --scope MFG-Q2-PILOT --out "$scratch/assessment.json"
python3 -m aent.assessment validate --file "$scratch/assessment.json"
python3 -m aent.runner verify --out ../results/reference-20261222
python3 -m pilot.live plan --arm baseline --arm candidate --out "$scratch/live-plan.json"
python3 -m pilot.diagnosis init --scope MFG-Q2-PILOT --out "$scratch/private-register.json"
python3 -m pilot.diagnosis report --register "$scratch/private-register.json" --out "$scratch/diagnosis"
test -s "$scratch/diagnosis/diagnosis.html"
