#!/bin/bash
# Filas largas de la tabla del §5. Lanzar con nohup.
# Uso: BIN=<carpeta de ejecutables, fuera del repositorio> nohup bash correr_largo.sh &
cd "$(dirname "$0")"
: "${BIN:?definir BIN}"
mkdir -p reg
# k = 5, régimen, hasta tres parejas, todo reparto de pesos, Corolario 3 y lista de mínimas.
{ /usr/bin/time -p "$BIN/tabla" 5 3 1 0 1 12; } > reg/tabla_k5.log 2>&1 &
# k = 5, régimen, sin tope de parejas, un reparto por palabra.
{ /usr/bin/time -p "$BIN/tabla" 5 9 1 0 0 8; } > reg/tabla_k5_sin_tope.log 2>&1 &
# k = 6, régimen, hasta tres parejas, un reparto por palabra (usa el Corolario 1).
{ /usr/bin/time -p "$BIN/tabla" 6 3 1 0 0 8; } > reg/tabla_k6.log 2>&1 &
# k = 7: solo cuenta las palabras. Decide una de cada mil millones.
{ /usr/bin/time -p "$BIN/tabla" 7 3 1 0 0 0 1000000000 1; } > reg/tabla_k7_cuenta.log 2>&1 &
wait
echo fin > reg/largo.fin
