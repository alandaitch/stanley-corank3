#!/bin/sh
# Experimento 15: las siete rectas finales de la falla minima de R en Fano.
cd "$(dirname "$0")"
for i in 0 1 2 3 4 5 6; do python3 exp_v_fano.py $i 2400 > registros/v_fano_$i.json 2>&1 & done
wait
echo FIN > registros/v_fin.txt
