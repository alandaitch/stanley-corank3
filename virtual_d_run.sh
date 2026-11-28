#!/bin/sh
# Corridas del Algoritmo D. Uso: sh virtual_d_run.sh (desde la carpeta stanley)
python3 virtual_d.py casos > logs/virtual_d_casos.log 2>&1
python3 virtual_d.py completo 4 20 > logs/virtual_d_completo_4_20.log 2>&1
python3 virtual_d.py kpar 7 30 44 6 > logs/virtual_d_k7_30_44.log 2>&1
