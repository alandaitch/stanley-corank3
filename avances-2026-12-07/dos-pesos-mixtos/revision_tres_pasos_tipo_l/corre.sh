#!/bin/sh
# Corre un programa y guarda su registro con el tiempo de procesador.
# Uso: sh corre.sh DIR_BINARIOS nombre programa args...
BIN=$1; NOMBRE=$2; PROG=$3; shift 3
/usr/bin/time -p "$BIN/$PROG" "$@" > "reg/$NOMBRE.log" 2> "reg/$NOMBRE.tiempo"
cat "reg/$NOMBRE.tiempo" >> "reg/$NOMBRE.log"; rm -f "reg/$NOMBRE.tiempo"
