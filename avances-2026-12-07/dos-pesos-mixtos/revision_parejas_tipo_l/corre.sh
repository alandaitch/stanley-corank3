#!/bin/sh
# Corre un programa y guarda su salida en un registro.
# Uso: sh corre.sh registro programa argumentos...
cd "$(dirname "$0")"
reg="$1"
shift
"$@" > "$reg" 2>&1
