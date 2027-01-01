#!/bin/sh
# corre_final2.sh -- la reciproca con (k,c) = (1,12), en cinco procesos; y un sexto proceso con:
#   ventanas al azar con c = 11 a 14; una muestra de ventanas no finales con c = 11; una muestra sin (K2) con c = 10.
c++ -O2 -std=c++17 -o tipo_t tipo_t.cpp || exit 1
for r in 0 1 2 3 4; do ( ./tipo_t rec 12 1 5 $r > rec_12_1_$r.log 2>&1 ) & done
( ./tipo_t azar 11 1000000 101 > azar_11.log 2>&1
  ./tipo_t azar 12 1000000 102 > azar_12.log 2>&1
  ./tipo_t azar 13 1000000 103 > azar_13.log 2>&1
  ./tipo_t azar 14 600000 104 > azar_14.log 2>&1
  ./tipo_t nofinal 11 1 2 50 7 > nofinal_11_muestra.log 2>&1
  ./tipo_t nofinal 10 0 3 sink2 12 5 > hip_sink2_10_muestra.log 2>&1 ) &
wait
echo listo
