#!/bin/sh
cd "$(dirname "$0")"
python3 virtual_designs.py 200 > logs/virtual_designs_200.log 2>&1
python3 virtual_labels.py admisibles 24 29 > logs/virtual_labels_admisibles_24_29.log 2>&1
