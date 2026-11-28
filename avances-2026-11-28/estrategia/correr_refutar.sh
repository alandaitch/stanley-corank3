#!/bin/sh
# Experimento 9 en paralelo liviano: intentos de refutar la Conjetura P.
cd "$(dirname "$0")"
python3 exp_refutar_p.py cat6 3000 21 28 > registros/refutar_cat6.json 2>&1 &
python3 exp_refutar_p.py cat7 3000 22 28 > registros/refutar_cat7.json 2>&1 &
python3 exp_refutar_p.py cat8 2000 23 26 > registros/refutar_cat8.json 2>&1 &
python3 exp_refutar_p.py fano 400 24 30 > registros/refutar_fano.json 2>&1 &
python3 exp_refutar_p.py palomar 300 25 28 > registros/refutar_palomar.json 2>&1 &
wait
echo FIN > registros/refutar_fin.txt
