#!/bin/bash
# Ronda 4 de P13: órbitas SIN CERTIFICADO de ronda3, con HOJAS=300000.
# Espera el fin de los árboles de ronda3 ($W/w2/p13_g3_fin_r3.txt).
# No pisa ningún .jsonl previo: salta toda parte cuya salida ya existe.
# Después corre los controles globales sobre TODOS los certificados.
#
# Uso: bash correr_p13_r4.sh dir_trabajo [partes] [hojas]
set -u
W="$1"
K="${2:-4}"
HOJAS_R4="${3:-300000}"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
mkdir -p w2/ronda4
(caffeinate -i -w $$ &)

# 1. Esperar el fin de los árboles de ronda3.
while [ ! -f w2/p13_g3_fin_r3.txt ]; do sleep 60; done

# 2. Reunir las órbitas sin certificado de ronda3.
if [ ! -s w2/pendientes_r4.txt ]; then
  grep -h "SIN CERTIFICADO" w2/ronda3/r3_[0-7].log \
    | sed -E 's/^SIN CERTIFICADO (orden [0-9 ]+):.*/\1/' | sort -u > w2/pendientes_r4.txt
fi
n=$(grep -c "orden" w2/pendientes_r4.txt)
echo "ronda4 pendientes: $n (partes pedidas $K, hojas $HOJAS_R4)" > w2/p13_r4_master.log

# 3. Correr ronda4 en K partes por la cola.
if [ "$n" -gt 0 ]; then
  [ "$n" -lt "$K" ] && K="$n"
  pids=""
  for p in $(seq 0 $((K - 1))); do
    if [ -s "w2/ronda4/r4_$p.jsonl" ] || [ -s "w2/ronda4/r4_$p.log" ]; then
      echo "parte $p ya existe: no se pisa" >> w2/p13_r4_master.log
      continue
    fi
    (
      python3 "$COLA" --gb 2 --nombre p13_r4_$p -- bash -c "
        HOJAS=$HOJAS_R4 \"$W/arbol_w2xyz\" w2/ronda4/r4_$p.jsonl w2/pendientes_r4.txt $p $K > w2/ronda4/r4_$p.log 2>&1
        python3 \"$D/verificar_w2.py\" --arboles w2/ronda4/r4_$p.jsonl > w2/ronda4/r4_$p.ver 2>&1
        python3 -I \"$D/control_coordinador_w2.py\" w2/ronda4/r4_$p.jsonl > w2/ronda4/r4_$p.coord 2>&1
      " > "w2/ronda4/r4_${p}_cola.log" 2>&1
    ) &
    pids="$pids $!"
  done
  [ -n "$pids" ] && wait $pids
fi
date +%s > w2/p13_r4_fin_arboles.txt

# 4. Esperar el fin del script maestro de ronda3 (verificación de ronda1_vieja y controles globales viejos).
while [ ! -f w2/p13_g3_listo.txt ]; do sleep 60; done

# 5. Controles globales con ronda4 incluida.
ALL_JSONL="w2/ronda1_vieja/p13_[0-7].jsonl w2/test_010_g3.jsonl w2/ronda2/r2_[0-7].jsonl w2/ronda3/r3_[0-7].jsonl"
if ls w2/ronda4/r4_*.jsonl > /dev/null 2>&1; then ALL_JSONL="$ALL_JSONL w2/ronda4/r4_*.jsonl"; fi
python3 "$COLA" --gb 2 --nombre p13_r4_global -- bash -c "
  python3 \"$D/verificar_w2.py\" --arboles w2/test_010_g3.jsonl > w2/test_010_g3.ver 2>&1
  python3 -I \"$D/control_coordinador_w2.py\" w2/test_010_g3.jsonl > w2/test_010_g3.coord 2>&1
  python3 \"$D/verificar_w2.py\" --lista $ALL_JSONL > w2/p13_r4_lista_a.txt 2>&1
  python3 -I \"$D/control_coordinador_w2.py\" --lista $ALL_JSONL > w2/p13_r4_lista_coord.txt 2>&1
  for f in w2/ronda4/r4_*.jsonl; do
    [ -s \"\$f\" ] && python3 \"$D/control_ideales_w2.py\" \"\$f\" 8 50 >> w2/p13_r4_ideales.txt 2>&1
  done
  shasum -a 256 $ALL_JSONL w2/orbitas_10080.txt > w2/p13_r4_huellas_final.txt
" > w2/p13_r4_global_cola.log 2>&1

date +%s > w2/p13_r4_fin.txt
echo listo > w2/p13_r4_listo.txt
