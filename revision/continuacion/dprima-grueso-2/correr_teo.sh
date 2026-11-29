#!/bin/sh
# Controles de los teoremas, en paralelo dentro de un solo trabajo de la cola.
python3 t_teo.py catalogo 10 > teo_cat10.log 2>&1 &
python3 t_teo.py azar 1 3000 > teo_azar1.log 2>&1 &
python3 t_teo.py azar 2 3000 > teo_azar2.log 2>&1 &
python3 t_teo.py u6 3 2000 > teo_u6_3.log 2>&1 &
python3 t_teo.py u6 4 2000 > teo_u6_4.log 2>&1 &
wait
