#!/bin/sh
# Experimento 16: Conjetura A_L (resto final = recta completa) en instancias duras y por ascenso de colinas.
cd "$(dirname "$0")"
python3 exp_p4_real.py > registros/p4_real.json 2>&1 &
python3 exp_adv_reglas.py cat7 300 200 121 linea > registros/adv_AL_cat7.json 2>&1 &
python3 exp_adv_reglas.py cat8 200 200 122 linea > registros/adv_AL_cat8.json 2>&1 &
python3 exp_adv_reglas.py pg3 60 200 123 linea > registros/adv_AL_pg3.json 2>&1 &
wait
echo FIN > registros/al_fin.txt
