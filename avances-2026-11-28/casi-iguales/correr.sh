#!/bin/sh
# Lanza las corridas del experimento. COLA puede llevar el prefijo de la cola de la Mac.
cd "$(dirname "$0")"
for b in "cat7 40" "cat8 10" "cat9 2" "cat10 1" "ag23 200" "pg23 200" "ag24 100" "s2425 40" "pg24 60"; do
  set -- $b
  $COLA python3 exp_casi.py $1 $2 1 > registros/casi_$1_1.log 2>&1
done
