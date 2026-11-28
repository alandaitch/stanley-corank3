#!/bin/sh
# Reejecuta los enumeradores del material (binarios compilados aquí). Salidas en este directorio.
cd "$(dirname "$0")"
G="../../../continuacion-ponderada/geometry"; L="../../../continuacion-ponderada/local"
(time ./bin/presupuesto_cuatro) > ext_presupuesto_cuatro.log 2>&1
(time ./bin/rev_cuatro_entero) > ext_rev_cuatro_entero.log 2>&1
(time ./bin/rev_cinco_entero) > ext_rev_cinco_entero.log 2>&1
(time ./bin/seis_finito 6 42 $G/seleccion_seis.words $G/seis_muestras.words) > ext_seis_finito.log 2>&1
(time ./bin/rev_seis_finito 6 42 $G/seleccion_seis.words $G/seis_muestras.words) > ext_rev_seis_finito.log 2>&1
(cd $G && time python3 verificar_seis_grande.py) > ext_verificar_seis_grande.log 2>&1
