#!/bin/bash
# Fase 1 completa: 160 partes en 8 carriles. Cada carril espera turno en la cola de la Mac.
# Uso: correr_fase1.sh dir_trabajo
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
for L in 0 1 2 3 4 5 6 7; do
  python3 ~/skills-compartidos/compartido/cola.py --gb 2 --nombre stanley-diez -- bash "$D/correr_carril.sh" "$W" $L 8 160 &
done
wait
echo "fase 1 terminada"
