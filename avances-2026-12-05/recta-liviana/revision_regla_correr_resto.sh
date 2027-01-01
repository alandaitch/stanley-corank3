#!/bin/sh
# Corre los controles de TP, bordes, AE, AE1, PREV y conteos. Cada trabajo pasa por la cola de la Mac.
COLA="python3 $HOME/skills-compartidos/compartido/cola.py --gb 1 --nombre revregla --"
for s in 1 2 3; do
  $COLA python3 revision_regla_tp.py $s > revision_regla_tp_s$s.log 2>&1
done
for s in 1 2 3 4 5; do
  $COLA python3 revision_regla_ae.py $s > revision_regla_ae_s$s.log 2>&1
done
$COLA python3 revision_regla_conteo.py 1 > revision_regla_conteo.log 2>&1
$COLA python3 revision_regla_prev.py 1 > revision_regla_prev.log 2>&1
