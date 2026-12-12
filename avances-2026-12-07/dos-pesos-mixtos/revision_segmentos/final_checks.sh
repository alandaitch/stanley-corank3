#!/bin/zsh
# Controles finales de la revisión de SEGMENTOS.md, en serie (un núcleo).
# Cada script tiene su propio signal.alarm. Tiempo total estimado: unos 90 minutos.
# Requiere Python 3, z3 y SciPy. Reutiliza ../revision_cuadrados/lib.py.
cd "$(dirname "$0")"
echo INICIO $(date)
python3 espacios.py 600 > espacios.log 2>&1; echo espacios $? $(date)
python3 ideales.py 3000 8 > ideales.log 2>&1; echo ideales $? $(date)
python3 teorema_s.py 2400 10 13 3000 > teorema_s.log 2>&1; echo teorema_s $? $(date)
python3 obs_teoI.py 1200 10 12 300 > obs_teoI.log 2>&1; echo obs_teoI $? $(date)
python3 prop_e.py 3000 prop_e.jsonl > prop_e.log 2>&1; echo prop_e $? $(date)
python3 catorce.py 2400 120 300 > catorce.log 2>&1; echo catorce $? $(date)
python3 contra_5_11.py 3000 600 > contra_5_11.log 2>&1; echo contra_5_11 $? $(date)
python3 contra_5_11_milp.py 1500 > contra_5_11_milp.log 2>&1; echo contra_5_11_milp $? $(date)
python3 familia.py 2400 12 15 99 > familia.log 2>&1; echo familia $? $(date)
python3 exceso.py 1500 12 13 > exceso.log 2>&1; echo exceso $? $(date)
# Cobertura: SEG NMIN NMAX MMAX HOL MUESTRA SEMILLA PARTE PARTES SALIDA (HOL -1: toda holgura; MUESTRA 0: todos)
python3 cobertura.py 1800 2 5 9 -1 0 1 0 1 cob_n5.jsonl > cob_n5.log 2>&1; echo cob_n5 $? $(date)
python3 cobertura.py 1800 5 5 11 1 0 1 0 1 cob_n5_m11_h1.jsonl > cob_n5_m11_h1.log 2>&1; echo cob_n5_m11 $? $(date)
python3 cobertura.py 1200 3 3 14 1 0 1 0 1 cob_n3_m14_h1.jsonl > cob_n3_m14_h1.log 2>&1; echo cob_n3_m14 $? $(date)
python3 cobertura.py 600 2 4 10 1 0 1 0 1 cob_n24_m10_h1.jsonl > cob_n24_m10_h1.log 2>&1; echo cob_n24_m10 $? $(date)
python3 cobertura.py 1800 6 6 9 -1 2000 11 0 1 cob_n6_toda.jsonl > cob_n6_toda.log 2>&1; echo cob_n6 $? $(date)
python3 cobertura.py 2400 6 8 10 1 2500 13 0 1 cob_n68_h1.jsonl > cob_n68_h1.log 2>&1; echo cob_n68 $? $(date)
echo FIN_CONTROLES $(date)
