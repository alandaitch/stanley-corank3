#!/bin/sh
# Lanzador de los experimentos D1 y D2. COLA puede traer el prefijo de la cola.
cd "$(dirname "$0")"
for p in 0 1 2 3; do
  $COLA python3 exh_dom.py ag23 $p 4 > registros/exh_ag23_$p.log 2>&1 &
done
for g in sts13 sub13 sub15 azar; do
  $COLA python3 exp_dom.py $g 300 1 > registros/dom_$g.log 2>&1 &
done
wait
