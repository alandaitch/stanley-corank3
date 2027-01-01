#!/bin/sh
# Compila los programas del revisor. Los binarios van a un directorio aparte.
# Uso: sh compila.sh DIR_BINARIOS
BIN=$1
if [ -z "$BIN" ]; then echo "uso: sh compila.sh DIR_BINARIOS"; exit 2; fi
mkdir -p "$BIN"
for p in cruce marcas un_paso ventanas subida ejemplo14; do
    c++ -O2 -std=c++17 -Wno-deprecated-declarations -o "$BIN/$p" "$p.cpp" || exit 1
done
echo compilado
