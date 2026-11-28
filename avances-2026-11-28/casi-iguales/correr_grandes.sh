#!/bin/sh
# Segunda tanda: S(2,4,25) y PG(2,4) con reinicios primero. COLA puede llevar el prefijo de la cola.
cd "$(dirname "$0")"
for b in "s2425 40" "pg24 60"; do
  set -- $b
  $COLA python3 exp_casi.py $1 $2 1 > registros/casi_$1_1.log 2>&1
done
