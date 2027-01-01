#!/bin/bash
# Control de las fallas de la Conjetura B con el buscador de la revisión (NC/buscar.cpp, índices de 32 bits).
# Corre buscar32 sobre cada geometría pedida y junta sus líneas FALLA.
# buscar.cpp busca en profundidad sin memoria: es un programa distinto de buscar_diez.cpp.
# Uso: control_fallas_revision.sh dir_trabajo salida espacio [espacio ...]
# dir_trabajo contiene catalogo_10.txt y buscar32 (c++ -O3 -DIDX32 buscar.cpp).
W="$1"; OUT="$2"; shift 2
cd "$W" || exit 1
mkdir -p rev
: > "$OUT"
for e in "$@"; do
  ./buscar32 10 5249 $e rev/r$e > rev/r$e.out 2> rev/r$e.err
  grep FALLA rev/r$e.out >> "$OUT"
  tail -1 rev/r$e.out
  rm -f rev/r$e.idx rev/r$e.tipos
done
