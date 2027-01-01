#!/bin/sh
# correr_base.sh
# Revisión de TRES_PASOS_UNA_PAREJA.md. Guion del revisor.
# Repite la base del Teorema T'' con c de 4 a 14.
# base.cpp busca y revisa cada cadena. verificar.py la revisa otra vez.
# Usa dos procesos a la vez: el buscador y el verificador.
#
# Uso: sh correr_base.sh dir_temporal
# Escribe base.log y verificar.log en la carpeta del guion.
# Tarda unos 8 minutos.

set -e
AQUI=$(cd "$(dirname "$0")" && pwd)
TMP=${1:?falta el directorio temporal}
mkdir -p "$TMP"
c++ -O2 -std=c++17 -o "$TMP/base" "$AQUI/base.cpp"
: > "$AQUI/base.log"
: > "$AQUI/verificar.log"
(cd "$AQUI" && python3 -B verificar.py 0) >> "$AQUI/verificar.log"
for c in 4 5 6 7 8 9 10 11 12 13 14; do
  "$TMP/base" $c volcar=1 2>> "$AQUI/base.log" |
    (cd "$AQUI" && python3 -B verificar.py $c) >> "$AQUI/verificar.log"
done
echo "fin" >> "$AQUI/base.log"
