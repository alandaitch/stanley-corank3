#!/bin/sh
cd "$(dirname "$0")"
python3 rev_w_run.py 10 b 300 4 llenar
python3 rev_w_run.py 10 b 300 5 azar
python3 rev_w_run.py 9 a 300 6 llenar
python3 rev_w_run.py 10 a 300 7 azar
python3 rev_x.py 9 400 2 llenar 0
python3 rev_x.py 10 400 3 azar 0
