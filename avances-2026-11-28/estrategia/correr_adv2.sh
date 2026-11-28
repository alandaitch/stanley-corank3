#!/bin/sh
# Experimento 11b: ascenso de colinas mas largo contra el orden de grupos fijo (Conjetura S ponderada).
cd "$(dirname "$0")"
python3 exp_adv_reglas.py cat9 400 300 51 gdesc > registros/adv_gdesc_cat9.json 2>&1 &
python3 exp_adv_reglas.py cat9 400 300 52 gasc > registros/adv_gasc_cat9.json 2>&1 &
python3 exp_adv_reglas.py cat10 200 200 53 gdesc > registros/adv_gdesc_cat10.json 2>&1 &
python3 exp_adv_reglas.py pg3 100 200 54 gdesc > registros/adv_gdesc_pg3.json 2>&1 &
python3 exp_adv_reglas.py cat7 600 300 55 gdesc > registros/adv_gdesc_cat7.json 2>&1 &
wait
echo FIN > registros/adv2_fin.txt
