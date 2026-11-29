#!/bin/sh
# Lote de pruebas de orden prescrito con el buscador en C++. Escribe en registros/.
cd "$(dirname "$0")"
python3 exp19.py cat 11 6 4 400 > registros/lote_cat_6_4.txt 2>&1
python3 exp19.py cat 12 7 4 400 > registros/lote_cat_7_4.txt 2>&1
python3 exp19.py cat 13 8 3 300 > registros/lote_cat_8_3.txt 2>&1
python3 exp19.py cat 14 9 3 200 > registros/lote_cat_9_3.txt 2>&1
python3 exp19.py cat 15 10 2 200 > registros/lote_cat_10_2.txt 2>&1
python3 exp19.py pg3 16 4 20 > registros/lote_pg3_4.txt 2>&1
python3 exp19.py pg4 17 6 > registros/lote_pg4.txt 2>&1
