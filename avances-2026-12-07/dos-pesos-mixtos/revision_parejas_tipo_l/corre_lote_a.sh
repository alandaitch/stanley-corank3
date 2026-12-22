#!/bin/sh
# Casos finales fuera del régimen y dato de la obstrucción local.
cd "$(dirname "$0")"
./tipo_l 10 1 1 0 T 2 > reg/final_1par_c10_T.log 2>&1
./tipo_l 11 1 1 0 T 2 > reg/final_1par_c11_T.log 2>&1
./tipo_l 10 2 2 0 T 2 > reg/final_2par_c10_T.log 2>&1
./tipo_l 11 2 2 0 T 2 > reg/final_2par_c11_T.log 2>&1
./tipo_l 11 2 2 0 F 2 o > reg/obstruccion_c11.log 2>&1
./tipo_l 12 2 2 0 F 2 o > reg/obstruccion_c12.log 2>&1
./tipo_l 13 2 2 0 F 2 o > reg/obstruccion_c13.log 2>&1
