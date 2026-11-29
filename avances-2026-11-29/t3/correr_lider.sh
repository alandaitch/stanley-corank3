#!/bin/sh
# Corridas largas de pilas de lider. La variable COLA puede traer el prefijo de la cola de la Mac.
cd "$(dirname "$0")"
$COLA python3 exp_lider_libre.py sts13 3000 2 > registros/lider_libre_sts13_2.log 2>&1 &
$COLA python3 exp_lider_libre.py sts15 1500 2 > registros/lider_libre_sts15_2.log 2>&1 &
$COLA python3 exp_lider_libre.py sts19 400 2 > registros/lider_libre_sts19_2.log 2>&1 &
$COLA python3 exp_lider_libre.py sts21 200 2 > registros/lider_libre_sts21_2.log 2>&1 &
$COLA python3 exp_lider_libre.py sub 2000 2 > registros/lider_libre_sub_2.log 2>&1 &
$COLA python3 exp_lider_libre.py azar 2000 2 > registros/lider_libre_azar_2.log 2>&1 &
wait
