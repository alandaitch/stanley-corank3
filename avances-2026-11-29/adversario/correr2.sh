#!/bin/sh
# Segunda tanda: objetivo lexicográfico (rectas, prefijos de 1, prefijos de 2), hasta la hora FIN (UTC).
COLA="python3 $HOME/skills-compartidos/compartido/cola.py --gb 0.5"
cd "$(dirname "$0")"
for t in "c10k3 21 L 2" "c10k4 22 L 2" "e11k3 23 L 2" "e11k4 24 L 2" "planos 25 L 2" "escalas 26 L 2" "familias 27 L 2"; do
  set -- $t
  $COLA --nombre adv_$1_$2 -- python3 adv.py $1 $2 ${FIN:-07:30} $3 $4 > registros/salida_$1_$2.txt 2>&1 &
done
wait
