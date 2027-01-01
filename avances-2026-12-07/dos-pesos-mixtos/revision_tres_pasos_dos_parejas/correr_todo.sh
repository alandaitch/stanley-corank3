#!/bin/sh
# Uso: sh correr_todo.sh dir_temporal
#   Compila cadenas.cpp en dir_temporal y repite las corridas cortas de la revisión.
#   Escribe los registros *.log en esta carpeta. Tarda unos 18 minutos; usa a lo sumo dos procesos a la vez.
#   No incluye tres corridas largas, que tienen su propio comando:
#     sh directo.sh 3 13 2 dir_temporal        (registro directo.log; unos 13 minutos, 4 procesos)
#     python3 -B borrado.py 5 7                (registro borrado.log; unos 7 minutos)
#     python3 -B siete_puntos.py 8             (registro siete_puntos.log; algo más de un minuto)
# Solo usa python3 (biblioteca estándar) y un compilador de C++17.
set -e
TMP=$1
AQUI=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$TMP"
TMP=$(cd "$TMP" && pwd)
c++ -O2 -std=c++17 -o "$TMP/cadenas" "$AQUI/cadenas.cpp"
cd "$AQUI"
C="$TMP/cadenas"

{
  echo "== python3 -B definiciones.py =="
  python3 -B definiciones.py
} > definiciones.log 2>&1

{
  echo "== Base del Teorema T: casos irreducibles, t<=2, k<=2, c de 3 a 12, cadena desde U_0 =="
  echo "== ./cadenas 0 2 0 2 3 12 irr u0 cadenas | python3 -B verificar.py 0 2 0 2 3 12 irr todo conjuntos =="
  "$C" 0 2 0 2 3 12 irr u0 cadenas | python3 -B verificar.py 0 2 0 2 3 12 irr todo conjuntos
  echo "== cuentas del programa en C++: ./cadenas 0 2 0 2 3 12 irr u0 resumen =="
  "$C" 0 2 0 2 3 12 irr u0 resumen | grep -v '^#   '
} > base_T.log 2>&1

{
  echo "== Base del Teorema T′: casos irreducibles, t<=1, k=3, c de 6 a 12, todas las listas U_j =="
  echo "== ./cadenas 0 1 3 3 6 12 irr todas cadenas | python3 -B verificar.py 0 1 3 3 6 12 irr todo conjuntos =="
  "$C" 0 1 3 3 6 12 irr todas cadenas | python3 -B verificar.py 0 1 3 3 6 12 irr todo conjuntos
  echo "== los casos irreducibles sin cadena desde U_0 (c;W_{c-1};W_c;compatible;listas con cadena;listas con B;j;B;E) =="
  "$C" 0 1 3 3 6 12 irr todas cadenas | grep -v '^#' | awk -F';' '$5 ~ /^0/'
  echo "== patrones de listas con cadena, por c (c, patrón, casos) =="
  "$C" 0 1 3 3 6 12 irr todas tabla | grep -v '^#' | awk -F';' '{n[$1" "$5]++} END{for(k in n) print k, n[k]}' | sort -k1,1n -k3,3nr
  echo "== W_{c-1} sin parejas, todos los casos con c de 6 a 11: listas con cadena =="
  echo "== ./cadenas 0 0 3 3 6 11 todos todas tabla =="
  "$C" 0 0 3 3 6 11 todos todas tabla | grep -v '^#' | awk -F';' '{n[$1]++; if (substr($5,length($5),1)=="1") u[$1]++; if ($5 !~ /0/) t[$1]++} END{for (c=6;c<=11;c++) print "c=" c ": casos " n[c] "; con cadena desde la lista creciente " u[c] "; con cadena desde toda lista " t[c]}'
  echo "== toda la familia, no solo los irreducibles: casos sin cadena desde U_0 =="
  echo "== ./cadenas 0 1 3 3 6 11 todos u0 resumen =="
  "$C" 0 1 3 3 6 11 todos u0 resumen | grep -v '^#   '
  echo "== comprobación directa, sin reducción: todos los casos con c de 6 a 11, cadena desde alguna lista =="
  echo "== ./cadenas 0 1 3 3 6 11 todos alguna cadenas | python3 -B verificar.py 0 1 3 3 6 11 todos todo rapido =="
  "$C" 0 1 3 3 6 11 todos alguna cadenas | python3 -B verificar.py 0 1 3 3 6 11 todos todo rapido
} > base_Tprima.log 2>&1

{
  echo "== Cruce del buscador con la fuerza bruta literal =="
  echo "== familia de T, c de 3 a 7: ./cadenas 0 2 0 2 3 7 todos todas tabla | python3 -B cruce.py =="
  "$C" 0 2 0 2 3 7 todos todas tabla | python3 -B cruce.py
  echo
  echo "== familia de T′, c = 6 y 7: ./cadenas 0 1 3 3 6 7 todos todas tabla | python3 -B cruce.py =="
  "$C" 0 1 3 3 6 7 todos todas tabla | python3 -B cruce.py
  echo
  echo "== Límite (a): tres parejas en W_{c-1} y dos en W_c, c = 7 y 8 =="
  echo "== ./cadenas 3 3 2 2 7 8 todos todas tabla | python3 -B cruce.py =="
  "$C" 3 3 2 2 7 8 todos todas tabla | python3 -B cruce.py
  echo
  echo "== Límite (b): dos parejas en W_{c-1} y tres en W_c, c = 6 y 7 =="
  echo "== ./cadenas 2 2 3 3 6 7 todos todas tabla | python3 -B cruce.py ejemplos =="
  "$C" 2 2 3 3 6 7 todos todas tabla | python3 -B cruce.py ejemplos
  echo
  echo "== Tres parejas en W_{c-1} y a lo sumo dos en W_c, c de 7 a 10 (solo el programa en C++) =="
  echo "== ./cadenas 3 3 0 2 7 10 todos todas resumen =="
  "$C" 3 3 0 2 7 10 todos todas resumen | grep -v '^#   '
} > limites.log 2>&1

{
  echo "== python3 -B sin_continuacion.py 10 3 =="
  python3 -B sin_continuacion.py 10 3
} > sin_continuacion.log 2>&1

{
  python3 -B lemas.py hh 4
  echo
  python3 -B lemas.py azar 400 20261221
  echo
  python3 -B lemas.py r 7
  echo
  echo "== ./cadenas 0 2 0 2 3 12 irr u0 cadenas | python3 -B lemas.py reduccion 0 2 0 2 8 1500 20261221 =="
  "$C" 0 2 0 2 3 12 irr u0 cadenas | python3 -B lemas.py reduccion 0 2 0 2 8 1500 20261221
  echo
  echo "== ./cadenas 0 1 3 3 6 12 irr alguna cadenas | python3 -B lemas.py reduccion 0 1 3 3 9 1500 20261221 =="
  "$C" 0 1 3 3 6 12 irr alguna cadenas | python3 -B lemas.py reduccion 0 1 3 3 9 1500 20261221
} > lemas.log 2>&1

{
  echo "== python3 -B consecuencias.py =="
  python3 -B consecuencias.py
} > consecuencias.log 2>&1

{
  echo "== python3 -B nucleos.py 9 =="
  python3 -B nucleos.py 9
} > nucleos.log 2>&1

{
  echo "== Dato del revisor: dos parejas en W_{c-1} y tres en W_c =="
  echo "== (1) todos los casos con c=6 y c=7: ./cadenas 2 2 3 3 6 7 todos alguna cadenas | python3 -B verificar.py 2 2 3 3 6 7 todos todo conjuntos =="
  "$C" 2 2 3 3 6 7 todos alguna cadenas | python3 -B verificar.py 2 2 3 3 6 7 todos todo conjuntos
  echo
  echo "== (2) casos irreducibles con c de 8 a 14: ./cadenas 2 2 3 3 8 14 irr alguna cadenas | python3 -B verificar.py 2 2 3 3 8 14 irr todo rapido =="
  "$C" 2 2 3 3 8 14 irr alguna cadenas | python3 -B verificar.py 2 2 3 3 8 14 irr todo rapido
  echo
  echo "== (3) comprobación directa, sin reducción: todos los casos con c de 8 a 10 =="
  echo "== ./cadenas 2 2 3 3 8 10 todos alguna cadenas | python3 -B verificar.py 2 2 3 3 8 10 todos todo rapido =="
  "$C" 2 2 3 3 8 10 todos alguna cadenas | python3 -B verificar.py 2 2 3 3 8 10 todos todo rapido
} > extra_dos_tres.log 2>&1

{
  echo "== Cuatro parejas arriba: W_{c-1} con a lo sumo una pareja, W_c con exactamente cuatro =="
  echo "== casos irreducibles con c de 8 a 14: ./cadenas 0 1 4 4 8 14 irr alguna cadenas | python3 -B verificar.py 0 1 4 4 8 14 irr todo rapido =="
  "$C" 0 1 4 4 8 14 irr alguna cadenas | python3 -B verificar.py 0 1 4 4 8 14 irr todo rapido
  echo
  echo "== cruce con la fuerza bruta, c = 8: ./cadenas 0 1 4 4 8 8 todos todas tabla | python3 -B cruce.py =="
  "$C" 0 1 4 4 8 8 todos todas tabla | python3 -B cruce.py
  echo
  echo "== comprobación directa, sin reducción: todos los casos con c de 8 a 11 =="
  echo "== ./cadenas 0 1 4 4 8 11 todos alguna cadenas | python3 -B verificar.py 0 1 4 4 8 11 todos todo rapido =="
  "$C" 0 1 4 4 8 11 todos alguna cadenas | python3 -B verificar.py 0 1 4 4 8 11 todos todo rapido
} > extra_cuatro.log 2>&1

{
  echo "== Dos pasos desde TODAS las disposiciones C de W_{c-2} (sin parejas). Solo el programa en C++. =="
  echo "== Cada cadena hallada pasa la definición literal dentro del programa. =="
  echo "== (1) dos parejas y dos parejas, compatibles, c = 7 y 8: ./cadenas 2 2 2 2 7 8 todos perms resumen compat =="
  echo "==     la nota anterior da 16 y 144 fallas de dos pasos, en 2 y 6 pares de palabras =="
  "$C" 2 2 2 2 7 8 todos perms resumen compat | grep '^#P'
  echo "== (2) a lo sumo una pareja en W_{c-1} y dos en W_c, todos los pares de palabras, c de 4 a 8 =="
  echo "==     ./cadenas 0 1 2 2 4 8 todos perms resumen =="
  "$C" 0 1 2 2 4 8 todos perms resumen | grep '^#P'
  echo "== (3) tres parejas en W_{c-1} y dos en W_c, c = 7 y 8: ./cadenas 3 3 2 2 7 8 todos perms resumen =="
  "$C" 3 3 2 2 7 8 todos perms resumen | grep '^#P'
} > dos_pasos.log 2>&1

echo "listo"
