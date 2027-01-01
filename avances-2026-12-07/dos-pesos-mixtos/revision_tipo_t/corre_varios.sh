#!/bin/sh
# corre_varios.sh -- tipo F con c = 10, rasgos debilitados con c = 10, tipo L con c = 11. Cinco procesos.
c++ -O2 -std=c++17 -o tipo_t tipo_t.cpp || exit 1
c++ -O2 -std=c++17 -o otros otros.cpp || exit 1
( ./otros fp_nofinal 10 1 2 > tipo_f_10.log 2>&1 ) &
( ./tipo_t debil 10 1 2 > debil_10.log 2>&1 ) &
( ./otros l_final 11 1 2 0 > tipo_l_11_1_a.log 2>&1 ) &
( ./otros l_final 11 1 2 1 > tipo_l_11_1_b.log 2>&1 ) &
( ./otros l_final 11 2 1 0 > tipo_l_11_2.log 2>&1 ) &
wait
echo listo
