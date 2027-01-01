#!/bin/sh
# Recorrido completo. Una parte por proceso. Uso: todo.sh parte
for m in m11 m12 m13 m14; do for g in 1 2 3; do ./candidatos $m palabras_minimas.txt $g d 4 $1; done; done > rec_$1.txt
