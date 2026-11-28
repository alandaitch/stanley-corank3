#!/bin/sh
# Ascenso de colinas en los modos L y A. COLA puede llevar el prefijo de la cola de la Mac.
cd "$(dirname "$0")"
for modo in L A; do
  for b in "cat7 9 300" "cat8 36 200" "cat9 60 150" "cat10 100 100" "ag23 10 200" "pg23 10 200" "ag24 6 100" "s2425 3 40" "pg24 3 40"; do
    set -- $b
    $COLA python3 colinas.py $1 $2 $3 1 $modo > registros/colinas_$1_${modo}_1.log 2>&1
  done
done
