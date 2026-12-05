#!/bin/bash
# Caza de contraejemplos en pesos concretos: k vectores por orden sin certificado de la fase 2a.
# Uso: correr_caza.sh dir_trabajo N k partes [modo]
W="$1"; N="$2"; K="$3"; P="$4"; M="${5:-0}"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
for ((p = 0; p < P; p++)); do
  python3 "$COLA" --gb 1 --nombre caza${M}_${N}_$p -- ./cazar_pg $N $K $((1000 * N + 100 * M + p)) f$N/sin_todos.txt $p $P $M > f$N/caza${M}_$p.log 2>&1 &
done
wait
grep -h "^N \|CONTRA\|CORTADA" f$N/caza${M}_*.log > f$N/caza$M.out
echo "caza terminada N=$N"
