#!/bin/sh
# Corrida larga: cubrimiento con pilas de 1 eje de las tres camaras malas de gp5 4 (configuracion 175). Tope de 3 horas por camara.
cd "$(dirname "$0")"
for o in 40123 01243 01234; do python3 cubrir_1eje.py gp5 175 $o 10800; done
echo FIN 1 eje largo
