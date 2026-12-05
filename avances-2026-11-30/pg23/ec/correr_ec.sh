#!/bin/bash
# Árboles del Lema EC por partes, con la cola de la Mac. Cada parte se verifica al terminar.
# Uso: correr_ec.sh dir_trabajo N entrada prefijo partes
#   dir_trabajo: contiene arbol_ec compilado.
#   entrada: líneas "SIN orden ..." (por ejemplo fN/sin_todos.txt).
#   prefijo: nombre de las salidas, relativo a dir_trabajo (por ejemplo f12/ec).
# Salidas por parte p: prefijo_p.jsonl, prefijo_p.log (constructor), prefijo_p.ver (verificador).
W="$1"; N="$2"; E="$3"; P="$4"; K="$5"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
for ((p = 0; p < K; p++)); do
  (
    python3 "$COLA" --gb 1 --nombre ec_${N}_$p -- ./arbol_ec $N ${P}_$p.jsonl "$E" $p $K > ${P}_$p.log 2>&1
    python3 "$COLA" --gb 1 --nombre ver_${N}_$p -- python3 "$D/verificar_ec.py" $N --arboles ${P}_$p.jsonl > ${P}_$p.ver 2>&1
  ) &
done
wait
tail -q -n 1 ${P}_*.log > ${P}_constructor.txt
cat ${P}_*.ver > ${P}_verificador.txt
echo "terminado N=$N partes=$K"
