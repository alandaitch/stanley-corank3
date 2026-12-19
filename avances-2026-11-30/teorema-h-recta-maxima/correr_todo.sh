#!/bin/bash
# Reproduce todos los registros de esta carpeta. La primera parte tarda unos 15 minutos; las corridas exhaustivas, unos 40 mas.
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
# Segunda parte (RESULTADO_2.md)
python3 control_resultado2.py > control_resultado2.log 2>&1
python3 parte2_mide.py > parte2_mide.log 2>&1
bash -c 'for args in "7 1 10 1 od" "7 2 10 2 od" "7 1 10 3 d" "9 1 8 4 od" "9 2 8 5 od" "9 1 8 6 d" "11 1 6 7 od" "11 2 6 8 d"; do python3 parte2_descenso.py $args; done' > parte2_descenso.log 2>&1
python3 ejemplos2.py > ejemplos2.log 2>&1
{ python3 exhaustivo.py F2 3; python3 exhaustivo.py F2 4; python3 exhaustivo.py F3 3; } > exhaustivo_chico.log 2>&1
python3 exhaustivo.py F3 4 2 > exhaustivo_f3_q4.log 2>&1
python3 exhaustivo.py F2 5 2 > exhaustivo_f2_q5.log 2>&1
python3 cobertura_hc_exhaustiva.py > cobertura_hc_exhaustiva.log 2>&1
python3 exhaustivo_pg.py 2 > exhaustivo_pg2.log 2>&1
python3 exhaustivo_pg.py 3 > exhaustivo_pg3.log 2>&1
# Tercera parte (RESULTADO_3.md): unos 15 minutos
python3 control_resultado3.py > control_resultado3.log 2>&1
python3 cobertura_fuera.py > cobertura_fuera.log 2>&1
python3 cargas_f.py > cargas_f.log 2>&1
# Cuarta parte (RESULTADO_4.md): unos 10 minutos
python3 control_resultado4.py > control_resultado4.log 2>&1
# Quinta parte (RESULTADO_5.md): unos minutos
python3 control_resultado5.py > control_resultado5.log 2>&1
# Sexta parte (RESULTADO_6.md): unos minutos
python3 control_resultado6.py > control_resultado6.log 2>&1
# Septima parte (RESULTADO_7.md)
python3 control_resultado7.py > control_resultado7.log 2>&1
# Corridas pesadas: pasan por la cola de la Mac
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre exhaustivo-f3-q5 -- python3 exhaustivo.py F3 5 4 > exhaustivo_f3_q5.log 2>&1
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre exhaustivo-pg4 -- python3 exhaustivo_pg.py 4 4 > exhaustivo_pg4.log 2>&1
echo LISTO
