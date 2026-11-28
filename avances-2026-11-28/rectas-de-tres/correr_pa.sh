#!/bin/sh
# Lanza el experimento 9 en cuatro familias. Cada corrida usa menos de 0.3 GB.
# La variable COLA puede traer el prefijo de la cola de la Mac.
# Uso: ./correr_pa.sh pruebas semilla
cd "$(dirname "$0")"
for f in cat sts sub azar; do
  $COLA python3 exp_pa.py $f ${1:-3000} ${2:-1} > registros/pa_${f}_${2:-1}.log &
done
wait
