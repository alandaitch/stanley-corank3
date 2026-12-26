#!/bin/bash
# Fase 2b (árboles de cortes) para N puntos, por partes, con la cola de la Mac.
# Uso: correr_fase2b.sh dir_trabajo N partes
# Entrada: dir_trabajo/fN/sin_todos.txt (órdenes sin tipo en todo el cono, salida de cubrir_pg).
W="$1"; N="$2"; P="$3"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
for ((p = 0; p < P; p++)); do
  python3 "$COLA" --prioridad --gb 1 --nombre f2b_${N}_$p -- ./arbol_pg $N f$N/arbol_$p.jsonl f$N/sin_todos.txt $p $P > f$N/arbol_$p.log 2>&1 &
done
wait
tail -q -n 1 f$N/arbol_*.log > f$N/fase2b.out
echo "fase 2b terminada N=$N"
