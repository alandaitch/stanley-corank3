#!/bin/bash
# Reconstruye el ideal de cada tipo de 9 puntos, en 8 partes.
for p in 0 1 2 3 4 5 6 7; do ./gamma 9 cert/m9 8 8 $p > gamma_m9_p$p.log & done
wait
cat gamma_m9_p*.log > gamma_m9.log
