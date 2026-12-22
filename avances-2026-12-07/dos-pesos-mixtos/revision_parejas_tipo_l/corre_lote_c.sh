#!/bin/sh
# Parte 1 otra vez, con la cuenta de la letra especial de afuera. Cuatro parejas con c=11.
cd "$(dirname "$0")"
for c in 9 10 11 12; do ./tipo_l $c 1 1 0 R 2 > reg/final_1par_c${c}_R.log 2>&1; done
./tipo_l 11 4 4 -1 R 2 > reg/nofinal_c11_4par_R.log 2>&1
