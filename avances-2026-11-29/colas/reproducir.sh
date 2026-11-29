#!/bin/sh
# Reproduce todos los registros de RESULTADO.md. Corre en serie, un núcleo, pocos minutos.
# Variante "literal": D' del informe. Variante "recorte": D' del código del autor.
cd "$(dirname "$0")"
unset VARIANTE
python3 cruce_autor.py 9 1500 > cruce_autor.log 2>&1
python3 redes.py > redes.log 2>&1
python3 redes_u0.py > redes_u0.log 2>&1
python3 contra_102.py 11 5 > contra_102.log 2>&1
python3 contra_102_b.py > contra_102_b.log 2>&1
python3 contra_109.py 8 5 8 19 > contra_109.log 2>&1
python3 familia_109.py > contra_109_familia.log 2>&1
python3 contra_107.py > contra_107.log 2>&1
python3 familia_107.py > contra_107_familia.log 2>&1
python3 contra_107_orden.py > contra_107_orden.log 2>&1
python3 contra_109_orden.py > contra_109_orden.log 2>&1
python3 contra_109_orden.py 8 11 15 4 19 > contra_109_orden_30.log 2>&1
python3 familia_orden.py > contra_109_orden_familia.log 2>&1
python3 control_A.py catalogo 10 > control_A_cat10.log 2>&1
python3 control_A.py azar 4000 11 > control_A_azar11.log 2>&1
python3 control_A.py numerico 80000 12 > control_A_num12.log 2>&1
python3 control_A.py sinhip 60000 13 > control_A_sinhip13.log 2>&1
(python3 control_cargos.py catalogo 10; python3 control_cargos.py azar 3000 1; python3 control_cargos.py sinhip 60000 2) > control_cargos.log 2>&1
python3 control_105.py catalogo 9 > control_105_cat9.log 2>&1
python3 control_105.py azar 3000 21 > control_105_azar21.log 2>&1
python3 control_C.py azar 1500 2 > control_C_azar2.log 2>&1
python3 control_C.py catalogo 10 40 > control_C_cat10.log 2>&1
python3 control_C.py corta 400 1 > control_C_corta1.log 2>&1
python3 control_C.py redes > control_C_redes.log 2>&1
python3 control_D.py larga 600 1 > control_D_larga1.log 2>&1
python3 control_D.py azar 1500 2 > control_D_azar2.log 2>&1
python3 control_D.py catalogo 10 40 > control_D_cat10.log 2>&1
export VARIANTE=recorte
python3 control_A.py catalogo 10 > control_A_cat10_recorte.log 2>&1
python3 control_A.py azar 4000 11 > control_A_azar11_recorte.log 2>&1
python3 control_A.py numerico 80000 12 > control_A_num12_recorte.log 2>&1
python3 control_A.py sinhip 60000 13 > control_A_sinhip13_recorte.log 2>&1
(python3 control_cargos.py catalogo 10; python3 control_cargos.py azar 3000 1; python3 control_cargos.py sinhip 60000 2) > control_cargos_recorte.log 2>&1
python3 control_105.py azar 3000 21 > control_105_azar21_recorte.log 2>&1
python3 control_C.py azar 1500 2 > control_C_azar2_recorte.log 2>&1
python3 control_C.py catalogo 10 40 > control_C_cat10_recorte.log 2>&1
python3 control_C.py redes > control_C_redes_recorte.log 2>&1
python3 control_D.py azar 1500 2 > control_D_azar2_recorte.log 2>&1
python3 control_D.py catalogo 10 40 > control_D_cat10_recorte.log 2>&1
date -u > reproducir_fin.txt
