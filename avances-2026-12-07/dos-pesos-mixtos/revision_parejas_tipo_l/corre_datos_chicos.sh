#!/bin/sh
# Datos del §5 con una pareja y letras genéricas, y otras corridas chicas.
cd "$(dirname "$0")"
./tipo_l 10 1 1 1 N 2 > reg/gen_1par_c10_g1_N.log 2>&1
./tipo_l 11 1 1 1 N 2 > reg/gen_1par_c11_g1_N.log 2>&1
./tipo_l 11 1 1 2 N 2 > reg/gen_1par_c11_g2_N.log 2>&1
./tipo_l 12 2 2 1 N 2 > reg/gen_2par_c12_g1_N.log 2>&1
./tipo_l 13 3 3 0 F 2 > reg/final_3par_c13_F.log 2>&1
