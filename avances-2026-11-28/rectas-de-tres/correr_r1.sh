#!/bin/sh
# Lanza el experimento 1 en cuatro familias. Cada corrida usa menos de 0.3 GB.
# La variable COLA puede traer el prefijo de la cola de la Mac.
# Uso: ./correr_r1.sh pruebas semilla
cd "$(dirname "$0")"
for f in cat sts sub azar; do
  $COLA python3 exp_r1.py $f ${1:-3000} ${2:-1} 3 400000 > registros/r1_${f}_3_${2:-1}.log &
done
wait
