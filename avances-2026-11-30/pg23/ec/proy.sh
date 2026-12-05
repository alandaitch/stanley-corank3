#!/bin/bash
# Proyección: arbol_ec en 8 procesos sobre proy12.txt.
cd "$1" || exit 1
COLA="$HOME/skills-compartidos/compartido/cola.py"
inicio=$(date +%s)
for p in 0 1 2 3 4 5 6 7; do
  python3 "$COLA" --gb 1 --nombre proy_$p -- ./arbol_ec 12 proy_$p.jsonl proy12.txt $p 8 > proy_$p.log 2>&1 &
done
wait
fin=$(date +%s)
echo "reloj $((fin - inicio)) s" > proy_reloj.txt
