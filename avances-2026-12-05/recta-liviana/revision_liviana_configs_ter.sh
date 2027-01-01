#!/bin/sh
# Extra no pedido: la cota "tercer punto mas pesado" (TER, pendiente en la nota) con el barrido por configuracion. Registro: revision_liviana_configs_ter.log
cd "$(dirname "$0")"
for t in "ter gp5 4 30" "ter c3a 4 30" "ter c3b 5 60" "ter gp5 6 8"; do python3 revision_liviana_configs.py $t 13; done
