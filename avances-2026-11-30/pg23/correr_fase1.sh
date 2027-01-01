#!/bin/bash
# Fase 1 (dominancia) y fase 2a (un tipo en todo el cono) para N puntos, por partes, con la cola de la Mac.
# Uso: correr_fase1.sh dir_trabajo N partes kp
# dir_trabajo contiene buscar_pg y cubrir_pg compilados. Los certificados quedan en dir_trabajo/fN.
W="$1"; N="$2"; P="$3"; KP="$4"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
mkdir -p f$N
for ((p = 0; p < P; p++)); do
  python3 "$COLA" --gb 1 --nombre f1_${N}_$p -- ./buscar_pg $N $P $p f$N/p$p 200000000 $KP > f$N/buscar_$p.out 2> f$N/buscar_$p.err &
done
wait
for ((p = 0; p < P; p++)); do
  python3 "$COLA" --gb 1 --nombre f2a_${N}_$p -- ./cubrir_pg $N f$N/c$p.txt 20000000 f$N/p$p.fallas > f$N/cubrir_$p.out 2>&1 &
done
wait
cat f$N/buscar_*.out > f$N/fase1.out
cat f$N/cubrir_*.out > f$N/fase2a.out
echo "fase 1 y 2a terminadas N=$N"
