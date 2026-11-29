#!/bin/sh
# Corrida secuencial, un solo núcleo. Cada paso tarda segundos o pocos minutos.
python3 t_teo.py catalogo 10 > teo_cat10.log 2>&1
python3 t_teo.py azar 1 2000 > teo_azar1.log 2>&1
python3 t_teo.py u6 3 2000 > teo_u6_3.log 2>&1
python3 t_conj.py catalogo 10 > conj_cat10.log 2>&1
python3 t_conj.py azar 1 3000 > conj_azar1.log 2>&1
python3 t_conj.py planos > conj_planos.log 2>&1
echo FIN > fin_todo.txt
