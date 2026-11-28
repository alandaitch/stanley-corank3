#!/bin/sh
# Experimento 13: regla real P4 (alguna recta final, borrado decreciente fuera de ella).
cd "$(dirname "$0")"
export SOLO_REAL=1
python3 exp_ordenes.py exhaustivo 7 3 lxdesc > registros/p4_exh_7_3.json 2>&1 &
python3 exp_ordenes.py exhaustivo 8 3 lxdesc > registros/p4_exh_8_3.json 2>&1 &
python3 exp_ordenes.py azar cat9 3000 91 lxdesc > registros/p4_cat9.json 2>&1 &
python3 exp_ordenes.py azar cat10 2000 92 lxdesc > registros/p4_cat10.json 2>&1 &
python3 exp_adv_reglas.py cat7 400 200 93 lxdesc > registros/adv_p4_cat7.json 2>&1 &
python3 exp_adv_reglas.py cat8 300 200 94 lxdesc > registros/adv_p4_cat8.json 2>&1 &
python3 exp_adv_reglas.py cat9 200 150 95 lxdesc > registros/adv_p4_cat9.json 2>&1 &
python3 exp_adv_reglas.py pg3 100 150 96 lxdesc > registros/adv_p4_pg3.json 2>&1 &
wait
echo FIN > registros/p4_fin.txt
