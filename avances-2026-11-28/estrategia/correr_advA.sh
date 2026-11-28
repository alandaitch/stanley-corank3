#!/bin/sh
# Experimento 2b: ascenso de colinas contra la Conjetura A con pesos grandes.
cd "$(dirname "$0")"
python3 exp_adversario.py cat9 200 200 111 > registros/advA_cat9.json 2>&1 &
python3 exp_adversario.py pg3 60 200 112 > registros/advA_pg3.json 2>&1 &
python3 exp_adversario.py cat10 100 150 113 > registros/advA_cat10.json 2>&1 &
wait
echo FIN > registros/advA_fin.txt
