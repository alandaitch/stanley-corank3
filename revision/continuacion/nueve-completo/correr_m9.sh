#!/bin/bash
# Corre el buscador de 9 puntos en 8 partes.
for p in 0 1 2 3 4 5 6 7; do
  ./buscar 9 8 $p cert/m9_p$p > cert/m9_p$p.log 2> cert/m9_p$p.err &
done
wait
cat cert/m9_p*.log > buscar_m9.log
