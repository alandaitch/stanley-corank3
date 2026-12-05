#!/bin/zsh
# Corre cubre_pg.py solo con D (sin busqueda exacta). Uso: ./corre_pg_soloD.sh q "M1 M2 ..." NT
export PYTHONPATH="../punto-arriba:../../avances-2026-11-29/algoritmo-t"
q=$1; NT=$3
for M in ${=2}; do
  python3 cubre_pg.py $q $M $NT $((1000 * q + M)) 110 sinple
done
