#!/bin/sh
# Corre el Computo K y sus variantes. Uso: sh corre_marcas.sh DIR_BINARIOS
# Los registros quedan en reg/.
BIN=${1:-.}
for p in 1 2 2a 3 4; do "$BIN/marcas" $p > reg/marcas_$p.log; done
for p in 1 2 3; do "$BIN/marcas" $p v > reg/marcas_${p}_v.log; done
"$BIN/marcas" 1 lit 7 > reg/marcas_1_lit7.log
"$BIN/marcas" 2 lit 8 > reg/marcas_2_lit8.log
"$BIN/marcas" 3 lit 8 > reg/marcas_3_lit8.log
( for msk in 30 29 27; do echo "== parte 1, mascara $msk"; "$BIN/marcas" 1 m $msk | tail -6 | head -5 | tr '\n' ' '; echo; done
  for msk in 30 29 27 23 15 7; do echo "== parte 2, mascara $msk"; "$BIN/marcas" 2 m $msk | tail -6 | head -5 | tr '\n' ' '; echo; done
  for msk in 30 29 27; do echo "== parte 3, mascara $msk"; "$BIN/marcas" 3 m $msk | tail -6 | head -5 | tr '\n' ' '; echo; done ) > reg/marcas_quita_salidas.log 2>&1
