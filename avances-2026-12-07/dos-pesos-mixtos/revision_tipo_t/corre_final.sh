#!/bin/sh
# corre_final.sh -- casos finales del Teorema de los rasgos del tipo T (tabla 1 del §2).
# Seis procesos a la vez como maximo. Los registros quedan en final_*.log.
c++ -O2 -std=c++17 -o tipo_t tipo_t.cpp || exit 1
( ./tipo_t final 13 2 gen 3 0 > final_13_2_a.log 2>&1 ) &
( ./tipo_t final 13 2 gen 3 1 > final_13_2_b.log 2>&1 ) &
( ./tipo_t final 13 2 gen 3 2 > final_13_2_c.log 2>&1 ) &
( ./tipo_t final 12 1 filtro > final_12_1.log 2>&1 ) &
( ./tipo_t final 12 2 gen > final_12_2.log 2>&1 ; ./tipo_t final 14 3 gen > final_14_3.log 2>&1 ; ./tipo_t final 13 3 gen > final_13_3.log 2>&1 ; ./tipo_t final 12 3 gen > final_12_3.log 2>&1 ) &
( for ck in "8 0" "9 0" "10 0" "11 0" "9 1" "10 1" "11 1"; do set -- $ck; ./tipo_t final $1 $2 filtro; done > final_chicas_filtro.log 2>&1
  for ck in "8 0" "9 0" "10 0" "9 1" "10 1" "10 2" "11 2" "11 3"; do set -- $ck; ./tipo_t final $1 $2 gen; done > final_chicas_gen.log 2>&1
  for ck in "10 2" "11 2" "11 3"; do set -- $ck; ./tipo_t final $1 $2 filtro; done > final_k23_filtro.log 2>&1 ) &
wait
echo listo
