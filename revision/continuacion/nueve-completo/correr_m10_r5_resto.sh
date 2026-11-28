#!/bin/bash
# Parte 7 de recta 5 con índices de 32 bits, en cuatro subpartes.
i=0
for p in 7 15 23 31; do
  ./buscar32 10 32 $p cert/m10_r5b_p$i 5 5 > cert/m10_r5b_p$i.log 2> cert/m10_r5b_p$i.err &
  i=$((i+1))
done
wait
cat cert/m10_r5b_p*.log > buscar_m10_r5b.log
for p in 7 15 23 31; do
  ./verificar32 10 cert/m10_r5b 4 32 $p 0 - 5 5 > verificar_m10_r5b_$p.log &
done
wait
cat verificar_m10_r5b_*.log > verificar_m10_r5b.log
