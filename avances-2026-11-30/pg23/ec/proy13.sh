#!/bin/bash
cd "$1" || exit 1
COLA="$HOME/skills-compartidos/compartido/cola.py"
for p in 0 1 2 3; do
  python3 "$COLA" --gb 1 --nombre p13_$p -- ./arbol_ec 13 p13_$p.jsonl proy13.txt $p 4 > p13_$p.log 2>&1 &
done
wait
echo listo > p13_listo.txt
