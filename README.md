\# OSINT Persona Dataset



This repository contains OSINT-style JSON persona datasets and a Python validator script to ensure schema quality.



\## Contents



\- `\*.json` — raw persona JSON files

\- `\*\_fixed.json` — corrected JSON files

\- `validator.py` — validation + auto-fix script



\## How to validate a file



```bash

python validator.py filename.json --fix



