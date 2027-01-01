#!/bin/sh
# corre_rec.sh -- la reciproca en los casos finales grandes: (k,c) = (1,11) y (2,11). Seis procesos.
c++ -O2 -std=c++17 -o tipo_t tipo_t.cpp || exit 1
( ./tipo_t rec 11 1 2 0 > rec_11_1_a.log 2>&1 ) &
( ./tipo_t rec 11 1 2 1 > rec_11_1_b.log 2>&1 ) &
for r in 0 1 2 3; do ( ./tipo_t rec 11 2 4 $r > rec_11_2_$r.log 2>&1 ) & done
wait
echo listo
