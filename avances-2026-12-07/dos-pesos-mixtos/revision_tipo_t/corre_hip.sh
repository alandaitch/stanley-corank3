#!/bin/sh
# corre_hip.sh -- hipotesis quitadas. rpar: r emparejada en W_{c-2}. sink2: sin (K2).
c++ -O2 -std=c++17 -o tipo_t tipo_t.cpp || exit 1
for r in 0 1 2 3; do ( ./tipo_t nofinal 10 1 3 rpar 4 $r > hip_rpar_10_$r.log 2>&1 ) & done
( ./tipo_t nofinal 8 0 3 sink2 > hip_sink2_8.log 2>&1 ; ./tipo_t nofinal 9 0 3 sink2 > hip_sink2_9.log 2>&1 ) &
wait
echo listo
