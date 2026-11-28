#!/bin/sh
# Repite las pruebas de evidencia con semillas fijas y guarda los registros.
# Cada linea de salida incluye la cantidad de casos que agotaron el limite de busqueda.
cd "$(dirname "$0")"
mkdir -p logs/evidencia
L=logs/evidencia
# Conjetura A: pilas anidadas con pesos al azar (verificacion completa de cada multicomplejo)
python3 run_rand.py 9 1 3000 11 > $L/rand_a.log 2>&1
python3 run_rand.py 9 3 3000 12 > $L/rand_b.log 2>&1
python3 run_rand.py 10 8 2000 13 > $L/rand_c.log 2>&1
python3 run_rand.py 12 3 2000 14 3 > $L/rand_d.log 2>&1
python3 run_rand.py 12 2 2000 15 5 > $L/rand_e.log 2>&1
python3 run_rand.py 11 6 2000 16 7 > $L/rand_f.log 2>&1
python3 run_pg.py 3 1 1 pg > $L/pg3_unit.log 2>&1
python3 run_pg.py 3 4 40 pg > $L/pg3_pesos.log 2>&1
python3 run_pg.py 5 1 1 pg > $L/pg5_unit.log 2>&1
python3 run_pg.py 5 3 10 ag > $L/ag5_pesos.log 2>&1
# Conjetura B: dominancia con ordenes al azar
python3 domstack.py 7 300 1 K4 > $L/dom_k4.log 2>&1
python3 domstack.py 7 300 1 FANO > $L/dom_fano.log 2>&1
python3 domstack.py 8 600 2 > $L/dom_rand.log 2>&1
python3 domstack.py 9 300 3 AG23 > $L/dom_ag23.log 2>&1
# Conjetura C: tres direcciones con ordenes de borrado al azar
python3 threeway.py rand 7 4 400 1 > $L/tres_a.log 2>&1
python3 threeway_check.py 7 3 300 1 > $L/tres_b.log 2>&1
python3 threeway_check.py 8 5 300 2 > $L/tres_c.log 2>&1
python3 threeway_check.py 7 2 200 3 FANO > $L/tres_d.log 2>&1
python3 threeway_check.py 9 3 150 4 AG23 > $L/tres_e.log 2>&1
python3 threeway_cmp.py 8 4 800 1 > $L/tres_f.log 2>&1
python3 threeway_cmp.py 8 1 500 2 > $L/tres_g.log 2>&1
python3 threeway_cmp.py 7 5 400 3 FANO > $L/tres_h.log 2>&1
python3 threeway_cmp.py 9 3 300 4 AG23 > $L/tres_i.log 2>&1
python3 threeway_stress.py 11 3 200 1 > $L/tres_j.log 2>&1
python3 threeway_stress.py 13 2 150 2 3 > $L/tres_k.log 2>&1
python3 threeway_stress.py 14 1 150 3 5 > $L/tres_l.log 2>&1
python3 threeway_stress.py 12 4 150 4 7 > $L/tres_m.log 2>&1
# Pesos unitarios sobre todo el catalogo
python3 unit_all.py 9 > $L/unit9.log 2>&1
python3 unit_all.py 10 > $L/unit10.log 2>&1
echo terminado > $L/FIN
