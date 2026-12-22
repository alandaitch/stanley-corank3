#!/bin/sh
# Vuelca las cerradas finales de c=13. Después les inserta una letra genérica (ventanas de c=14).
cd "$(dirname "$0")"
./tipo_l 13 2 2 0 F 2 d | grep "^CERRADA" > reg/cerradas_c13.txt
./inserta reg/cerradas_c13.txt 1 > reg/inserta_c13_g1.log 2>&1
