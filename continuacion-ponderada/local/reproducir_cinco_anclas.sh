#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
for s in pila_anclas_activas cara_anclas_activas cinco_anclas_ordenes cinco_anclas_con_cara; do
  g++ -O3 -std=c++17 "$s.cpp" -o "$build/$s"
done
python3 activos_cinco.py
"$build/pila_anclas_activas" anclas_activas_5.dat anclas_activas_5.cert anclas_activas_5_res.dat 5
"$build/cara_anclas_activas" anclas_activas_5_res.dat cara_activas_5.cert cara_activas_5_res.dat 5
"$build/cinco_anclas_ordenes" cara_activas_5_res.dat cinco_anclas_totales.cert cinco_anclas_totales_res.dat 1300
"$build/cinco_anclas_con_cara" cinco_anclas_totales_res.dat anclas_activas_5.dat cinco_anclas_cara.cert 480
python3 catalogo_cinco_anclas.py
