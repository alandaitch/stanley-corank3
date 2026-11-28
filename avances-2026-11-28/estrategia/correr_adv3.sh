#!/bin/sh
# Experimento 11c: ascenso de colinas contra la pila real con orden global decreciente; prueba P2 en cada falla.
cd "$(dirname "$0")"
python3 exp_adv_reglas.py cat7 300 150 71 desc 8 > registros/adv_desc_cat7.json 2>&1 &
python3 exp_adv_reglas.py cat8 200 150 72 desc 6 > registros/adv_desc_cat8.json 2>&1 &
python3 exp_adv_reglas.py cat6 400 150 73 desc 10 > registros/adv_desc_cat6.json 2>&1 &
wait
echo FIN > registros/adv3_fin.txt
