#!/bin/sh
# Corridas largas del experimento 5 (se lanzan a traves de la cola de la Mac).
cd "$(dirname "$0")"
python3 exp_ordenes.py exhaustivo 7 3 l0desc > registros/ordenes_7_3.json 2>&1
python3 exp_ordenes.py exhaustivo 8 2 l0desc > registros/ordenes_8_2.json 2>&1
python3 exp_ordenes.py azar cat9 400 11 l0desc > registros/ordenes_cat9.json 2>&1
python3 exp_ordenes.py azar cat10 300 12 l0desc > registros/ordenes_cat10.json 2>&1
python3 exp_ordenes.py azar pg3 150 13 l0desc > registros/ordenes_pg3.json 2>&1
python3 exp_ordenes.py azar pg5 150 14 l0desc > registros/ordenes_pg5.json 2>&1
echo FIN > registros/ordenes_fin.txt
