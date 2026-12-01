#!/bin/bash
# Control numérico de la fase 1 con NC/numerico.py (ideales explícitos, h por definición).
# Usa las muestras que exportó el verificador: una por geometría, con el tipo trasladado por un automorfismo.
# Reparte las muestras en dos mitades y corre cada mitad por la cola de la Mac.
# Uso: control_numerico_fase1.sh dir_trabajo raiz_del_repositorio salida_log
W="$1"; R="$2"; OUT="$3"
cd "$W" || exit 1
cat logs/muestras_*.txt > muestras_todas.txt
n=$(wc -l < muestras_todas.txt)
h=$(( (n + 1) / 2 ))
head -n $h muestras_todas.txt > muestras_a.txt
tail -n +$((h + 1)) muestras_todas.txt > muestras_b.txt
for x in a b; do
  python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-diez -- \
    python3 -I "$R/revision/continuacion/nueve-completo/numerico.py" muestras_$x.txt > numerico_$x.log 2>&1 &
done
wait
{ echo "muestras $n"; grep -h -v "Cola de la Mac" numerico_a.log numerico_b.log; } > "$OUT"
