#!/bin/sh
# Lanza el experimento 6 en cuatro familias. Cada corrida usa menos de 0.3 GB.
# La variable COLA puede traer el prefijo de la cola de la Mac.
# Uso: ./correr_colinas.sh arranques pasos semilla maxrecta
cd "$(dirname "$0")"
for f in sts cat sub azar; do
  $COLA python3 exp_colinas.py $f ${1:-40} ${2:-150} ${3:-1} ${4:-3} > registros/colinas_${f}_${4:-3}_${3:-1}.log &
done
wait
