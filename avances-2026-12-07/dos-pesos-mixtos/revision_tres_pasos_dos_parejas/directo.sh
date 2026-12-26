#!/bin/sh
# Uso: sh directo.sh cmin cmax partes dir_temporal
#   Comprobación directa del Teorema T, sin la reducción del §3.
#   Recorre TODOS los casos con a lo sumo dos parejas en W_{c-1} y en W_c, con c de cmin a cmax.
#   Reparte los casos en «partes» tuberías. Cada tubería son dos procesos:
#   ./cadenas busca la cadena desde U_0 y la revisa; verificar.py la revisa otra vez.
#   Con partes = 2 son 4 procesos.
#   Al final juntar_partes.py compara cuentas y sumas con la enumeración propia de verificar.py.
#   dir_temporal recibe el binario y los registros parciales. No hace falta conservarlo.
# Ejemplo: sh directo.sh 3 13 2 "$TMPDIR/revision"
set -e
CMIN=$1; CMAX=$2; PARTES=$3; TMP=$4
AQUI=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$TMP"
TMP=$(cd "$TMP" && pwd)
c++ -O2 -std=c++17 -o "$TMP/cadenas" "$AQUI/cadenas.cpp"
cd "$AQUI"
i=0
while [ $i -lt $PARTES ]; do
  ( "$TMP/cadenas" 0 2 0 2 $CMIN $CMAX todos u0 cadenas todo $i $PARTES \
      | python3 -B verificar.py 0 2 0 2 $CMIN $CMAX todos todo rapido parcial > "$TMP/directo_parte_$i.txt" 2>&1 ) &
  i=$((i+1))
done
wait
python3 -B verificar.py 0 2 0 2 $CMIN $CMAX todos todo rapido esperado < /dev/null > "$TMP/directo_esperado.txt"
python3 -B juntar_partes.py "$TMP/directo_esperado.txt" "$TMP"/directo_parte_*.txt
