#!/bin/bash
# Regla 1 contra regla 2 en las 97 órbitas de la clase 0 10 11 (clase97.txt): 4 procesos por regla.
# Uso: clase.sh dir_trabajo (con arbol_ec y clase97.txt).
cd "$1" || exit 1
COLA="$HOME/skills-compartidos/compartido/cola.py"
for p in 0 1 2 3; do
  for C in 1 2; do
    CORTE=$C python3 "$COLA" --gb 1 --nombre cl_${C}_$p -- ./arbol_ec 12 cl_${C}_$p.jsonl clase97.txt $p 4 > cl_${C}_$p.log 2>&1 &
  done
done
wait
echo listo > cl_listo.txt
