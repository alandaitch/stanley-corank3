#!/bin/bash
# Comparación arbol_pg contra arbol_ec en las mismas órbitas (2 partes por programa y espacio, 8 procesos).
cd "$1" || exit 1
COLA="$HOME/skills-compartidos/compartido/cola.py"
inicio=$(date +%s)
for p in 0 1; do
  python3 "$COLA" --gb 1 --nombre cmp_pg13_$p -- ./arbol_pg 13 cmp_pg13_$p.jsonl m13_10.txt $p 2 > cmp_pg13_$p.log 2>&1 &
  python3 "$COLA" --gb 1 --nombre cmp_ec13_$p -- ./arbol_ec 13 cmp_ec13_$p.jsonl m13_10.txt $p 2 > cmp_ec13_$p.log 2>&1 &
  python3 "$COLA" --gb 1 --nombre cmp_pg12_$p -- ./arbol_pg 12 cmp_pg12_$p.jsonl m12_200.txt $p 2 > cmp_pg12_$p.log 2>&1 &
  python3 "$COLA" --gb 1 --nombre cmp_ec12_$p -- ./arbol_ec 12 cmp_ec12_$p.jsonl m12_200.txt $p 2 > cmp_ec12_$p.log 2>&1 &
done
wait
echo "reloj $(( $(date +%s) - inicio )) s" > cmp_reloj.txt
