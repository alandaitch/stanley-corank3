#!/bin/sh
# Corre los controles de R2. Cada trabajo pasa por la cola de la Mac.
COLA="python3 $HOME/skills-compartidos/compartido/cola.py --gb 1 --nombre revregla --"
for k in 2 3 4; do
  $COLA python3 revision_regla_r2.py sistematico $k 3000 11 > revision_regla_r2_sist_k$k.log 2>&1
done
$COLA python3 revision_regla_r2.py sistematico 5 300 12 > revision_regla_r2_sist_k5.log 2>&1
for k in 2 3 4 5; do
  $COLA python3 revision_regla_r2.py azar $k 60000 13 > revision_regla_r2_azar_k$k.log 2>&1
done
for k in 6 7 8; do
  $COLA python3 revision_regla_r2.py azar $k 3000 14 > revision_regla_r2_azar_k$k.log 2>&1
done
$COLA python3 revision_regla_r2.py negativo 15 > revision_regla_r2_negativo.log 2>&1
for k in 6 7 8; do
  $COLA python3 revision_regla_r2.py denso $k 2000 16 > revision_regla_r2_denso_k$k.log 2>&1
done
