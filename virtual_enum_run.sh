#!/bin/sh
# Resuelve y verifica el Modelo C para todos los multiconjuntos admisibles con n de $1 a $2.
cd "$(dirname "$0")"
n=$1
while [ $n -le $2 ]; do
  python3 virtual_enum.py resolver $n
  n=$((n+1))
done
