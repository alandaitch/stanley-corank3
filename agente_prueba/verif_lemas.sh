#!/bin/sh
cd "$(dirname "$0")"
python3 corolarios.py
python3 adversario.py 1 300000
python3 teoremaA.py familias 5000
python3 teoremaA.py adm 8 19
