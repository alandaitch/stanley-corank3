#!/usr/bin/env bash
set -euo pipefail
source_dir=$(cd -- "$(dirname -- "$0")" && pwd)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
for source_file in pila_nueve_recta.cpp ultima_ancla_o_primera_recta.cpp pila_con_cara_generica.cpp posiciones_cinco_exteriores.py catalogo_recta_prolongable.py; do
  cp "$source_dir/$source_file" "$build/$source_file"
done
cd -- "$build"
for s in pila_nueve_recta ultima_ancla_o_primera_recta pila_con_cara_generica; do
  g++ -O3 -std=c++17 "$s.cpp" -o "$build/$s"
done
python3 posiciones_cinco_exteriores.py
for g in uniformes no_uniformes; do
  "$build/pila_nueve_recta" "incidencias_cinco_${g}.dat" "${g}_pila.cert" "${g}_residuo.dat" > "${g}_pila.log"
  "$build/ultima_ancla_o_primera_recta" "${g}_residuo.dat" "${g}_prolongables.cert" "${g}_prolongables_res.dat" 1000 > "${g}_prolongables.log"
done
awk 'NR==FNR {sel[$1]=1;next} $1 in sel' no_uniformes_prolongables_res.dat no_uniformes_residuo.dat >no_uniformes_prolongables_siete.dat
"$build/ultima_ancla_o_primera_recta" no_uniformes_prolongables_siete.dat no_uniformes_prolongables_siete.cert no_uniformes_prolongables_final.dat 75000 >no_uniformes_prolongables_siete.log
"$build/pila_con_cara_generica" no_uniformes_prolongables_final.dat incidencias_cinco_no_uniformes.dat cara_generica_total.cert 400 >cara_generica_total.log
python3 catalogo_recta_prolongable.py
g++ -O3 -std=c++17 "$source_dir/../geometry/rev_nueve_colineales.cpp" -o "$build/revisor"
gzip -dc recta_nueve_prolongable.cert.gz | "$build/revisor" extend

cmp recta_nueve_prolongable.cert.gz "$source_dir/recta_nueve_prolongable.cert.gz"
