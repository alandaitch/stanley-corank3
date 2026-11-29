#!/bin/sh
# Primera tanda: ocho ascensos de colinas hasta la hora FIN (UTC), cada uno por la cola.
COLA="python3 $HOME/skills-compartidos/compartido/cola.py --gb 0.5"
cd "$(dirname "$0")"
for t in "c10k3 1 L 2" "c10k4 2 L 2" "e11k3 3 L 2" "e11k4 4 L 2" "planos 5 L 2" "escalas 6 L 2" "familias 7 L 2" "c10k3 8 L 1"; do
  set -- $t
  $COLA --nombre adv_$1_$2 -- python3 adv.py $1 $2 ${FIN:-04:50} $3 $4 > registros/salida_$1_$2.txt 2>&1 &
done
wait
