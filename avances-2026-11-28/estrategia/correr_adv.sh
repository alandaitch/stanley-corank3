#!/bin/sh
# Experimento 11: ascenso de colinas contra reglas reales; con l0desc prueba P en cada falla.
cd "$(dirname "$0")"
python3 exp_adv_reglas.py cat7 300 150 41 desc1 > registros/adv_desc1_cat7.json 2>&1 &
python3 exp_adv_reglas.py cat8 300 150 42 desc1 > registros/adv_desc1_cat8.json 2>&1 &
python3 exp_adv_reglas.py cat8 300 150 43 gdesc > registros/adv_gdesc_cat8.json 2>&1 &
python3 exp_adv_reglas.py cat8 300 150 44 gasc > registros/adv_gasc_cat8.json 2>&1 &
python3 exp_adv_reglas.py cat7 150 120 45 l0desc 7 > registros/adv_l0desc_cat7.json 2>&1 &
python3 exp_adv_reglas.py cat8 120 120 46 l0desc 5 > registros/adv_l0desc_cat8.json 2>&1 &
wait
echo FIN > registros/adv_fin.txt
