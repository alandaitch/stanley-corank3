#!/bin/bash
# Reproduce todos los registros de esta carpeta. Tiempo total aproximado: 15 minutos en un nucleo.
cd "$(dirname "$0")"
python3 control_teorema_a.py > control_teorema_a.log 2>&1
python3 cobertura_criterios.py > cobertura_criterios.log 2>&1
python3 ejemplos.py > ejemplos.log 2>&1
python3 scan_f1.py 20 > scan_f1.log 2>&1
{ python3 explora.py cat
  for args in "4 14 300" "5 20 300" "7 30 200" "7 45 200" "8 50 100" "9 60 100" "11 80 60" "13 120 40"; do python3 explora.py pg $args; done
} > explora.log 2>&1
{ for q in 5 7 9 11; do python3 explora_f2.py $q 300 azar,rectas,rayos,mixto; done
  for q in 13 16 17; do python3 explora_f2.py $q 400 mixto; done
} > explora_f2.log 2>&1
{ python3 caza_abstracta.py 3000 1 sq; python3 caza_abstracta.py 2000 2 mixto; python3 caza_abstracta.py 2000 3 denso; } > caza_abstracta.log 2>&1
{ for q in 5 7 8 9; do python3 descenso.py $q 12 $q; done; python3 descenso.py 11 10 11; python3 descenso.py 13 8 13; } > descenso.log 2>&1
python3 mapa_od.py > mapa_od.log 2>&1
{ for q in 5 7 8 9; do python3 descenso_b.py $q 12 $q; done; python3 descenso_b.py 11 8 11; } > descenso_b.log 2>&1
echo LISTO
