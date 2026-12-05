#!/bin/zsh
# Corre cubre_pg.py en restricciones de PG(2,q). Uso: ./corre_pg.sh q "M1 M2 ..." NT
export PYTHONPATH="../punto-arriba:../../avances-2026-11-29/algoritmo-t"
q=$1; NT=$3
for M in ${=2}; do
  python3 cubre_pg.py $q $M $NT $((1000 * q + M)) 110
done
