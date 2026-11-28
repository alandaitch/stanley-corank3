#!/bin/sh
# Experimento 5b: orden global decreciente (Conjetura P2), real contra virtual.
cd "$(dirname "$0")"
python3 exp_ordenes.py exhaustivo 7 3 desc > registros/ordenes_desc_7_3.json 2>&1 &
python3 exp_ordenes.py exhaustivo 8 2 desc > registros/ordenes_desc_8_2.json 2>&1 &
python3 exp_ordenes.py azar cat9 400 61 desc > registros/ordenes_desc_cat9.json 2>&1 &
wait
echo FIN > registros/desc_fin.txt
