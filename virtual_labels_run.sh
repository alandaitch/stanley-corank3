#!/bin/sh
cd "$(dirname "$0")"
python3 virtual_labels.py planos 64
python3 virtual_labels.py disenos 1000
