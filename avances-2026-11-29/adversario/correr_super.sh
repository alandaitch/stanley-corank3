#!/bin/sh
# Zona de pesos superconvexos: dos ascensos, prefijos de largo 1, plazo 0,5 s por prefijo.
COLA="python3 $HOME/skills-compartidos/compartido/cola.py --gb 0.4"
cd "$(dirname "$0")"
for s in 11 12; do
  SEG=0.5 $COLA --nombre adv_super_$s -- python3 adv.py super $s ${FIN:-07:20} L 1 > registros/salida_super_$s.txt 2>&1 &
done
wait
