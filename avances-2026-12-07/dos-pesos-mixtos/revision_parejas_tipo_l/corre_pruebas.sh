#!/bin/sh
# Controles del núcleo, ejemplos del §6 y cruces de inserta con tipo_l.
cd "$(dirname "$0")"
./prueba_nucleo a > reg/prueba_nucleo_a.log 2>&1
./prueba_nucleo l9 > reg/prueba_nucleo_l9.log 2>&1
./prueba_nucleo l10 777 > reg/prueba_nucleo_l10.log 2>&1
./prueba_nucleo g 2024 > reg/prueba_nucleo_g.log 2>&1
./ejemplos > reg/ejemplos.log 2>&1
./obstruccion_literal > reg/obstruccion_literal.log 2>&1
./tipo_l 11 2 2 0 F 2 d | grep "^CERRADA" > reg/cerradas_c11.txt
./tipo_l 12 2 2 0 F 2 d | grep "^CERRADA" > reg/cerradas_c12.txt
./inserta reg/cerradas_c11.txt 1 > reg/inserta_c11_g1.log 2>&1
./inserta reg/cerradas_c11.txt 2 > reg/inserta_c11_g2.log 2>&1
./inserta reg/cerradas_c12.txt 1 > reg/inserta_c12_g1.log 2>&1
