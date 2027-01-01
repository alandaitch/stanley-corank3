#!/bin/bash
# Certifica las 10.080 órbitas 11D de PG(2,3) completo (Teoremas W2-Y, W2-X, W2-Z, W3-X, W3-Z + Lema EC).
# Corre 8 partes intercaladas por la cola de la Mac, verifica cada parte con dos verificadores
# independientes (verificar_w2.py y control_coordinador_w2.py) y al final corre --lista,
# control_ideales_w2.py, negativos_w2.py y guarda los SHA-256 en $W/w2/p13_huellas.txt.
#
# Uso: bash correr_p13_w2.sh dir_trabajo
set -u
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
mkdir -p "$W/w2"
cd "$W" || exit 1

if [ ! -x "$W/arbol_w2xyz" ] || [ "$D/arbol_w2xyz.cpp" -nt "$W/arbol_w2xyz" ]; then
  c++ -O3 -std=c++17 -o "$W/arbol_w2xyz" "$D/arbol_w2xyz.cpp" || exit 1
fi
if [ ! -s "$W/w2/orbitas_10080.txt" ]; then
  python3 "$D/generar_orbitas_w2.py" "$W/w2/orbitas_10080.txt" || exit 1
fi

(caffeinate -i -w $$ &)
date +%s > w2/p13_inicio.txt

pids=""
for p in 0 1 2 3 4 5 6 7; do
  (
    python3 "$COLA" --gb 1 --nombre p13_w2_$p -- bash -c "
      \"$W/arbol_w2xyz\" w2/p13_$p.jsonl w2/orbitas_10080.txt $p 8 > w2/p13_$p.log 2>&1
      python3 \"$D/verificar_w2.py\" --arboles w2/p13_$p.jsonl > w2/p13_$p.ver 2>&1
      python3 -I \"$D/control_coordinador_w2.py\" w2/p13_$p.jsonl > w2/p13_$p.coord 2>&1
    " > "w2/p13_${p}_cola.log" 2>&1
  ) &
  pids="$pids $!"
done
wait $pids

date +%s > w2/p13_fin_partes.txt

python3 "$COLA" --gb 1 --nombre p13_w2_global -- bash -c "
  python3 \"$D/verificar_w2.py\" --lista w2/p13_[0-7].jsonl > w2/p13_lista_a.txt 2>&1
  python3 -I \"$D/control_coordinador_w2.py\" --lista w2/p13_[0-7].jsonl > w2/p13_lista_coord.txt 2>&1
  python3 \"$D/control_ideales_w2.py\" w2/p13_0.jsonl 6 100 > w2/p13_ideales.txt 2>&1
  python3 \"$D/negativos_w2.py\" w2/p13_0.jsonl > w2/p13_negativos.txt 2>&1
  shasum -a 256 w2/p13_[0-7].jsonl w2/orbitas_10080.txt > w2/p13_huellas.txt
" > w2/p13_global_cola.log 2>&1

date +%s > w2/p13_fin.txt
echo listo > w2/p13_listo.txt
