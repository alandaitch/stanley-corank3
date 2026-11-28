#!/bin/bash
# Verifica los certificados de 9 puntos en 8 partes.
for p in 0 1 2 3 4 5 6 7; do
  ./verificar 9 cert/m9 8 8 $p 30 muestras_m9_p$p.txt > verificar_m9_p$p.log &
done
wait
cat verificar_m9_p*.log > verificar_m9.log
