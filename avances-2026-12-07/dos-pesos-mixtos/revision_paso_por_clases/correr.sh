#!/bin/bash
# Corre los controles cortos de la revisión. Cada registro termina con el tiempo de cada orden.
# Uso: BIN=<carpeta de ejecutables, fuera del repositorio> bash correr.sh
set -e
cd "$(dirname "$0")"
: "${BIN:?definir BIN}"
mkdir -p "$BIN" reg
for p in lemas tabla cor2; do c++ -O2 -std=c++17 -o "$BIN/$p" $p.cpp; done
T() { /usr/bin/time -p "$@" 2>&1; }
# 1. Lema de clases, Lema de borrado e inversión.
{ for n in 2 3 4 5; do T "$BIN/lemas" general $n; done
  T "$BIN/lemas" dos 5; T "$BIN/lemas" dos 6; T "$BIN/lemas" dos 7 4000 1; T "$BIN/lemas" dos 8 200 1; } > reg/lemas.log
# 2. Tabla del §5 con k = 0 a 4: régimen, a antes que b, hasta tres parejas, todo reparto de pesos.
{ for k in 0 1 2 3 4; do T "$BIN/tabla" $k 3 1 0 1 15; done; } > reg/tabla.log
# 3. Corolario 1 con todo origen: las tres formas de las parejas de Y.
{ for q in 0 1 2; do for k in 0 1 2 3; do T "$BIN/tabla" $k 9 0 $q 1 1; done; done
  T "$BIN/tabla" 4 9 0 0 1 1; } > reg/cor1.log
# 4. Régimen con b antes que a. Régimen sin tope de parejas.
{ for k in 1 2 3 4; do T "$BIN/tabla" $k 3 2 0 1 2; done
  for k in 1 2 3 4; do T "$BIN/tabla" $k 9 1 0 0 0; done; } > reg/tabla_variantes.log
# 5. Corolario 2.
{ T "$BIN/cor2" todas 6 9 0 1; T "$BIN/cor2" todas 7 9 0 1; T "$BIN/cor2" todas 8 2 300 1
  T "$BIN/cor2" una 5 0 1 2 3 0 2 1 3 0 9 1 0; T "$BIN/cor2" una 6 0 3 4 5 1 2 3 4 0 9 1 0; } > reg/cor2.log
{ T bash explora_cor2.sh 10 100000 2 1 L; } > reg/cor2_tipoL_N10.log
{ T bash explora_cor2.sh 11 20000 2 1 L; } > reg/cor2_tipoL_N11.log
{ T bash explora_cor2.sh 9 100000 2 0 T; } > reg/cor2_tipoT_N9.log
{ for f in tipoL_N10 tipoL_N11 tipoT_N9; do echo -n "$f: "; awk -F'|' -f suma_cor2.awk reg/cor2_$f.log; done; } > reg/cor2_resumen.log
# 6. Control literal en Python.
{ T python3 literal.py trans 4 general; T python3 literal.py trans 5 dos; T python3 literal.py trans 5 general
  T python3 literal.py cadena 5 0 1 2 3 0 2 1 3; T python3 literal.py cadena 6 0 3 4 5 1 2 3 4; } > reg/literal.log
{ T python3 literal.py familias; } > reg/familias_literal.log
# 7. Las 26 mínimas sin parejas y las ocho de k = 4: lista de la nota contra lista calculada.
grep '^MIN' reg/tabla.log | grep -e 'p=0' -e 'k=4' | sort > reg/minimas_calculadas.txt
grep '^MIN' reg/familias_literal.log | sed 's/   <-- FALLA//' | sort > reg/minimas_de_la_nota.txt
if diff reg/minimas_calculadas.txt reg/minimas_de_la_nota.txt > /dev/null; then echo "listas iguales: $(wc -l < reg/minimas_calculadas.txt) palabras"; else echo "listas distintas"; fi > reg/familias.log
echo fin > reg/corto.fin
