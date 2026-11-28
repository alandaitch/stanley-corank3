#!/bin/sh
# Corre las cuatro muestras del Teorema H.
python3 rev_H.py arco 11 2000 > rev_H_arco.log
python3 rev_H.py borde 12 3000 > rev_H_borde.log
python3 rev_H.py curva 13 600 > rev_H_curva.log
python3 rev_H.py azar 14 3000 > rev_H_azar.log
