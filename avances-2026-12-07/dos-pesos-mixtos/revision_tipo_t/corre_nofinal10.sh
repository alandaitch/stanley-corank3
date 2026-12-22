#!/bin/sh
# corre_nofinal10.sh -- tipo T, ventanas no finales con c = 10: toda W_8 con 0 a 3 parejas y r suelta.
# Cinco procesos. Recorre toda continuacion: rigidez, Lema de los rasgos, datos del Lema de cuentas.
c++ -O2 -std=c++17 -o tipo_t tipo_t.cpp || exit 1
for r in 0 1 2 3 4; do ( ./tipo_t nofinal 10 0 3 cont 5 $r > nofinal_10_$r.log 2>&1 ) & done
wait
echo listo
