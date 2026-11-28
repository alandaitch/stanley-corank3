#!/bin/sh
# Segunda tanda: Corolario H.2, modos nomax y concentrado, Conjetura P↑ exacta.
python3 rev_H2.py cumple 21 1500 > rev_H2_cumple.log
python3 rev_H2.py viola 22 500 > rev_H2_viola.log
python3 rev_H.py nomax 15 1500 > rev_H_nomax.log
python3 rev_H.py concentrado 16 1500 > rev_H_concentrado.log
python3 rev_pup.py catalogo > rev_pup_catalogo.log
python3 rev_pup.py azar 150 > rev_pup_azar.log
