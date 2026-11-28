#!/usr/bin/env bash
set -euo pipefail
source_dir=$(cd -- "$(dirname -- "$0")" && pwd)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
for src in pila_nueve_recta.cpp pila_nueve_toda_semilla.cpp ordenes_totales_nueve.cpp comprobar_recta_nueve.cpp posiciones_cinco_exteriores.py catalogo_recta_nueve.py; do
  cp "$source_dir/$src" "$build/$src"
done
cd -- "$build"
for program in pila_nueve_recta pila_nueve_toda_semilla ordenes_totales_nueve comprobar_recta_nueve; do
  g++ -O3 -std=c++17 "$program.cpp" -o "$build/$program"
done
python3 posiciones_cinco_exteriores.py > posiciones_cinco_exteriores.log
for grupo in uniformes no_uniformes; do
  "$build/pila_nueve_recta" "incidencias_cinco_${grupo}.dat" "${grupo}_pila.cert" "${grupo}_residuo.dat" > "${grupo}_pila.log"
  "$build/pila_nueve_toda_semilla" "${grupo}_residuo.dat" "${grupo}_semilla.cert" "${grupo}_semilla_res.dat" > "${grupo}_semilla.log"
  limite=600
  if [[ "$grupo" == uniformes ]]; then limite=2500; fi
  "$build/ordenes_totales_nueve" "${grupo}_semilla_res.dat" "${grupo}_totales.cert" "${grupo}_ordenes_res.dat" "$limite" > "${grupo}_totales.log"
done
awk 'NR==FNR {sel[$1]=1;next} $1 in sel' no_uniformes_ordenes_res.dat no_uniformes_semilla_res.dat >no_uniformes_siete_residuos.dat
"$build/ordenes_totales_nueve" no_uniformes_siete_residuos.dat no_uniformes_siete.cert no_uniformes_siete_final.dat 150000 >no_uniformes_siete.log
python3 catalogo_recta_nueve.py >catalogo_recta_nueve.log
gzip -dc recta_nueve.cert.gz | "$build/comprobar_recta_nueve" incidencias_cinco_uniformes.dat incidencias_cinco_no_uniformes.dat >comprobar_recta_nueve.log

cmp recta_nueve.cert.gz "$source_dir/recta_nueve.cert.gz"
cmp comprobar_recta_nueve.log "$source_dir/comprobar_recta_nueve.log"
cat comprobar_recta_nueve.log
