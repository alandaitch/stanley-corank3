#!/bin/bash
# Corrida reanudada y acelerada para completar las 10.080 órbitas 11D de PG(2,3) completo
# usando los 6 modos 11D (W2-Y/X/Z, W3-X/Z y W2-3E "g3" + Lema EC).
# Preserva intactos los árboles ya certificados en $W/w2/ronda1_vieja/ y $W/w2/test_010_g3.jsonl.
#
# Etapas:
#  1. Verifica los 1.835 árboles ya salvados en $W/w2/ronda1_vieja/p13_0..7.jsonl (en paralelo).
#  2. Corre en 8 partes las 7.642 órbitas rápidas ($W/w2/pendientes_rapidas.txt) con HOJAS=25000 REINTENTOS=0.
#  3. Corre en 8 partes las 602 órbitas con 3 más livianos en recta por 0 o 10 ($W/w2/pendientes_recta.txt)
#     más cualquier órbita de la etapa 2 que haya tocado HOJAS=25000, con HOJAS=60000 REINTENTOS=1 y modo g3.
#  4. Verifica TODAS las partes con verificar_w2.py y control_coordinador_w2.py, corre ambos --lista,
#     control_ideales_w2.py, negativos_w2.py y guarda SHA-256 en $W/w2/p13_huellas_final.txt.
#
# Uso: bash correr_p13_g3.sh dir_trabajo
set -u
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
mkdir -p "$W/w2/ronda2" "$W/w2/ronda3"
cd "$W" || exit 1

if [ ! -x "$W/arbol_w2xyz" ] || [ "$D/arbol_w2xyz.cpp" -nt "$W/arbol_w2xyz" ]; then
  c++ -O3 -std=c++17 -o "$W/arbol_w2xyz" "$D/arbol_w2xyz.cpp" || exit 1
fi

(caffeinate -i -w $$ &)
date +%s > w2/p13_g3_inicio.txt

# Etapa 1: 8 partes rápidas (pendientes_rapidas.txt, HOJAS=25000, REINTENTOS=0, g3 activo)
pids=""
for p in 0 1 2 3 4 5 6 7; do
  (
    python3 "$COLA" --gb 1 --nombre p13_r2_$p -- bash -c "
      HOJAS=25000 REINTENTOS=0 \"$W/arbol_w2xyz\" w2/ronda2/r2_$p.jsonl w2/pendientes_rapidas.txt $p 8 > w2/ronda2/r2_$p.log 2>&1
      python3 \"$D/verificar_w2.py\" --arboles w2/ronda2/r2_$p.jsonl > w2/ronda2/r2_$p.ver 2>&1
      python3 -I \"$D/control_coordinador_w2.py\" w2/ronda2/r2_$p.jsonl > w2/ronda2/r2_$p.coord 2>&1
    " > "w2/ronda2/r2_${p}_cola.log" 2>&1
  ) &
  pids="$pids $!"
done
wait $pids
date +%s > w2/p13_g3_fin_r2.txt

# Reunir pendientes_recta.txt + cualquier SIN de ronda2 -> pendientes_r3.txt
python3 - <<PYEOF
import re
W = "$W"
pat = re.compile(r'^SIN CERTIFICADO orden ([0-9 ]+):')
extra = []
for p in range(8):
    with open(f"{W}/w2/ronda2/r2_{p}.log") as fh:
        for line in fh:
            m = pat.match(line.strip())
            if m:
                extra.append("orden " + m.group(1))
base = [l.strip() for l in open(f"{W}/w2/pendientes_recta.txt") if l.strip()]
seen = set()
out = []
for l in base + extra:
    if l not in seen:
        seen.add(l)
        out.append(l)
with open(f"{W}/w2/pendientes_r3.txt", "w") as fh:
    for l in out:
        fh.write(l + "\n")
print(f"ronda3 pendientes: {len(out)} (recta={len(base)}, sin_r2={len(extra)})")
PYEOF

# Etapa 2: 8 partes difíciles (pendientes_r3.txt, HOJAS=60000, REINTENTOS=1, g3 activo)
pids=""
for p in 0 1 2 3 4 5 6 7; do
  (
    python3 "$COLA" --gb 1 --nombre p13_r3_$p -- bash -c "
      HOJAS=60000 REINTENTOS=1 \"$W/arbol_w2xyz\" w2/ronda3/r3_$p.jsonl w2/pendientes_r3.txt $p 8 > w2/ronda3/r3_$p.log 2>&1
      python3 \"$D/verificar_w2.py\" --arboles w2/ronda3/r3_$p.jsonl > w2/ronda3/r3_$p.ver 2>&1
      python3 -I \"$D/control_coordinador_w2.py\" w2/ronda3/r3_$p.jsonl > w2/ronda3/r3_$p.coord 2>&1
    " > "w2/ronda3/r3_${p}_cola.log" 2>&1
  ) &
  pids="$pids $!"
done
wait $pids
date +%s > w2/p13_g3_fin_r3.txt

# Etapa 3: verificar los 8 archivos salvados de ronda1_vieja en paralelo
pids=""
for p in 0 1 2 3 4 5 6 7; do
  (
    python3 "$COLA" --gb 1 --nombre p13_ver_r1_$p -- bash -c "
      python3 \"$D/verificar_w2.py\" --arboles w2/ronda1_vieja/p13_$p.jsonl > w2/ronda1_vieja/p13_$p.ver 2>&1
      python3 -I \"$D/control_coordinador_w2.py\" w2/ronda1_vieja/p13_$p.jsonl > w2/ronda1_vieja/p13_$p.coord 2>&1
    " > "w2/ronda1_vieja/p13_${p}_vercola.log" 2>&1
  ) &
  pids="$pids $!"
done
wait $pids

# Etapa 4: controles globales (--lista, ideales 3D, negativos, SHA-256)
ALL_JSONL="w2/ronda1_vieja/p13_[0-7].jsonl w2/test_010_g3.jsonl w2/ronda2/r2_[0-7].jsonl w2/ronda3/r3_[0-7].jsonl"
python3 "$COLA" --gb 1 --nombre p13_g3_global -- bash -c "
  python3 \"$D/verificar_w2.py\" --lista $ALL_JSONL > w2/p13_lista_a.txt 2>&1
  python3 -I \"$D/control_coordinador_w2.py\" --lista $ALL_JSONL > w2/p13_lista_coord.txt 2>&1
  python3 \"$D/control_ideales_w2.py\" w2/ronda2/r2_0.jsonl 6 100 > w2/p13_ideales_r2.txt 2>&1
  python3 \"$D/control_ideales_w2.py\" w2/ronda3/r3_0.jsonl 8 50 > w2/p13_ideales_r3.txt 2>&1
  head -n 3 w2/ronda3/r3_0.jsonl > w2/p13_neg_muestra.jsonl
  python3 \"$D/negativos_w2.py\" w2/p13_neg_muestra.jsonl > w2/p13_negativos.txt 2>&1
  shasum -a 256 $ALL_JSONL w2/orbitas_10080.txt > w2/p13_huellas_final.txt
" > w2/p13_g3_global_cola.log 2>&1

date +%s > w2/p13_g3_fin.txt
echo listo > w2/p13_g3_listo.txt
