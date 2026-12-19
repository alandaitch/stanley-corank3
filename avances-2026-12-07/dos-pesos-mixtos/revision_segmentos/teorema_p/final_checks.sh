#!/bin/zsh
# Controles de la revisión del Teorema P. Corre todo en serie.
# Cada programa tiene su propio tope de tiempo con signal.alarm.
cd "$(dirname "$0")"
set -e
python3 construccion.py > construccion.log 2>&1
python3 recorrido.py 3600 orden 2,4,6,8,10 1 16 1 recorrido_orden > recorrido_orden.log 2>&1
python3 recorrido.py 3600 azar 2,4,6,8,10 1 16 1 recorrido_azar > recorrido_azar.log 2>&1
python3 recorrido.py 3600 todas 2,4,6,8 1 16 1 recorrido_todas8 > recorrido_todas8.log 2>&1
python3 recorrido.py 3600 todas 10 1 14 1 recorrido_todas10 > recorrido_todas10.log 2>&1
python3 fijas_z3.py 1800 400 3 > fijas_z3.log 2>&1
python3 cruce_z3.py 3000 2:16,4:14,6:12,8:12,10:10 0 2 cruce_z3_p0.jsonl > cruce_z3_p0.log 2>&1
python3 cruce_z3.py 3000 2:16,4:14,6:12,8:12,10:10 1 2 cruce_z3_p1.jsonl > cruce_z3_p1.log 2>&1
python3 controles.py 2400 8 12 > controles.log 2>&1
python3 extras.py 2400 > extras.log 2>&1
python3 ideales_p.py 2400 52 11 > ideales_p.log 2>&1
grep -h "TOTAL\|RESUMEN\|FIN" *.log
