#!/bin/sh
# Lote de pruebas de pilas tipadas (modo 2), con reinicios.
cd "$(dirname "$0")"
python3 exp23.py cat 6 3 300 22 > registros/exp23_cat_6_3.txt 2>&1
python3 exp23.py cat 7 3 200 23 > registros/exp23_cat_7_3.txt 2>&1
python3 exp23.py cat 8 2 200 24 > registros/exp23_cat_8_2.txt 2>&1
python3 exp23.py cat 4 4 1000 25 > registros/exp23_cat_4_4.txt 2>&1
