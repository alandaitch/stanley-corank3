#!/bin/sh
# Experimento 6: RESTO_FANO con U creciente, orden decreciente de exteriores 1,2,3,4.
cd "$(dirname "$0")"
for U in 2 3 4 5 6 7; do
  TIEMPO=1800 python3 -u exp_fano_resto.py $U 1 2 3 4 solo > registros/fano_resto_${U}_desc.json 2>&1
done
TIEMPO=5400 python3 -u exp_fano_resto.py 11 1 2 3 4 solo > registros/fano_resto_11_desc_largo.json 2>&1
