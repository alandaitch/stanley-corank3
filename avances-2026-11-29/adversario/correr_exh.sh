#!/bin/sh
# Exhaustivo de pesos sobre las geometrías de 10 puntos con más rectas de 4 puntos.
COLA="python3 $HOME/skills-compartidos/compartido/cola.py --gb 0.4"
cd "$(dirname "$0")"
$COLA --nombre adv_exh3 -- python3 exh.py 3 0 60 ${FIN:-07:20} > registros/salida_exh3.txt 2>&1 &
$COLA --nombre adv_exh4 -- python3 exh.py 4 0 12 ${FIN:-07:20} > registros/salida_exh4.txt 2>&1 &
wait
