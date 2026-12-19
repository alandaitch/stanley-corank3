#!/bin/sh
# Evidencia con 14 puntos, por la cola. Registro: evidencia_k14.log.
cd "$(dirname "$0")"
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre homog14a -- caffeinate -i python3 buscar_sigma.py azar 14 40 0.97 7 5 1500000 > k14_a.tmp 2>&1 &
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre homog14f -- caffeinate -i python3 buscar_sigma.py fact 14 20 3 1500000 > k14_f.tmp 2>&1 &
wait
grep -v "^Cola de la Mac" k14_a.tmp k14_f.tmp | sed 's/^k14_[af].tmp://' > evidencia_k14.log; rm -f k14_a.tmp k14_f.tmp
echo "FIN k14" >> evidencia_k14.log
