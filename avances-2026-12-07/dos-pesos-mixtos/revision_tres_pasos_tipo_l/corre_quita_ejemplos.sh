#!/bin/sh
# Ejemplos concretos de disposiciones que quedan atrapadas al quitar una salida.
# Uso: sh corre_quita_ejemplos.sh DIR_BINARIOS
# Quita de la lista las cuatro instancias que ya tienen atrapadas con las cinco salidas.
BIN=${1:-.}
cuatro='phrs=0123 Q1={0,4} Q2={1,5}\|phrs=0123 Q1={1,4} Q2={0,5}'
{
echo "== parte 1 sin (S1): instancias sin atrapadas con las cinco salidas"
"$BIN/marcas" 1 m 30 | grep 'ej atrapada' | grep -v "$cuatro" | head -2
echo "== parte 1 sin (S2)"
"$BIN/marcas" 1 m 29 | grep 'ej atrapada' | grep -v "$cuatro" | head -2
echo "== parte 2 sin (S4)"
"$BIN/marcas" 2 m 23 | grep 'ej atrapada' | head -2
echo "== parte 2 sin (S5)"
"$BIN/marcas" 2 m 15 | grep 'ej atrapada' | head -2
echo "== parte 3 sin (S1)"
"$BIN/marcas" 3 m 30 | grep 'ej atrapada' | head -1
echo "== parte 3 sin (S2)"
"$BIN/marcas" 3 m 29 | grep 'ej atrapada' | head -1
} > reg/marcas_quita_salidas_ejemplos.log 2>&1
