#!/bin/sh
# Compila los programas de la revisión. Deja los binarios en esta carpeta.
# Borrá los binarios antes de guardar la carpeta en el repositorio.
cd "$(dirname "$0")"
for p in prueba_nucleo tipo_l tres_pasos inserta ejemplos obstruccion_literal; do
  c++ -O2 -std=c++17 -o $p $p.cpp || exit 1
done
mkdir -p reg
