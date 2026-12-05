#!/bin/sh
# Verificacion exhaustiva con 7 puntos, en 4 partes por la cola de la Mac. Registro: exhaustivo_k7.log.
cd "$(dirname "$0")"
for modo in correr primero; do
  for i in 0 1 2 3; do
    python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre homog7_${modo}_$i -- caffeinate -i python3 exhaustivo7.py $modo $i 4 > k7_${modo}_$i.tmp 2>&1 &
  done
  wait
  cat k7_${modo}_0.tmp k7_${modo}_1.tmp k7_${modo}_2.tmp k7_${modo}_3.tmp >> exhaustivo_k7.log
  rm -f k7_${modo}_*.tmp
done
echo "FIN k7" >> exhaustivo_k7.log
