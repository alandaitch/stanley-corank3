#!/bin/bash
# Diez puntos con recta mayor de tamaño entre $1 y $2. Ocho partes.
for p in 0 1 2 3 4 5 6 7; do
  ./buscar 10 8 $p cert/m10_r$1_p$p $1 $2 > cert/m10_r$1_p$p.log 2> cert/m10_r$1_p$p.err &
done
wait
cat cert/m10_r$1_p*.log > buscar_m10_r$1.log
for p in 0 1 2 3 4 5 6 7; do
  ./verificar 10 cert/m10_r$1 8 8 $p 4 muestras_m10_r$1_p$p.txt $1 $2 > verificar_m10_r$1_p$p.log &
done
wait
cat verificar_m10_r$1_p*.log > verificar_m10_r$1.log
