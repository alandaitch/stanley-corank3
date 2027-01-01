#!/bin/sh
# Regenera los registros de la revisión de DOS_PASOS_PAREJA_ALTA.md.
#
# Uso: sh correr_todo.sh
# Pide Python 3 y g++ con -std=c++17. Probado con Python 3.12.
# Usa a lo sumo 4 procesos. Tarda unos 15 minutos.
# No lee el control ni el registro del autor.
set -e
cd "$(dirname "$0")"

echo "Compilar el motor"
g++ -O2 -std=c++17 -Wall -o motor motor.cpp -lpthread

echo "Definiciones"
python3 -B definiciones.py > definiciones.log 2>&1

echo "Lema I, Teorema A y ejemplos (Python, 3 procesos)"
python3 -B lema_i.py 7 > lema_i.log 2>&1 &
python3 -B teorema_a.py 7 > teorema_a.log 2>&1 &
python3 -B ejemplos.py > ejemplos.log 2>&1 &
wait

echo "Lema E (Python, 3 procesos)"
python3 -B lema_e.py 8 3 > lema_e.log 2>&1

echo "Intentos, hipótesis y fallas publicadas (Python, 3 procesos)"
python3 -B intentos.py 7 > intentos.log 2>&1 &
python3 -B hipotesis.py 8 > hipotesis.log 2>&1 &
python3 -B fallas_publicadas.py c10 > fallas_publicadas.log 2>&1 &
wait

echo "Motor en C++ (3 hilos)"
: > motor.log
for c in 7 8 9; do
  ./motor lemai $c 3 >> motor.log 2>&1
  ./motor leme $c 3 >> motor.log 2>&1
  ./motor intentos $c 3 >> motor.log 2>&1
  ./motor proceso $c 3 >> motor.log 2>&1
done
# Con K = 1 el modo dos corre también el proceso por ternas (C, B, cima).
# Con c = 9 eso pide más de 3 GB: se corre con K = 0.
./motor dos 7 3 1 fallas_c7.txt >> motor.log 2>&1
./motor dos 8 3 1 fallas_c8.txt >> motor.log 2>&1
./motor dos 9 3 0 fallas_c9.txt >> motor.log 2>&1

echo "Comparar con la lista publicada"
python3 -B comparar_fallas.py > comparar_fallas.log 2>&1

rm -f motor
echo "Listo. Buscar errores:"
grep -n "ERROR\|MAL:\|FALLA \|Traceback" *.log || echo "   ninguno"
grep -n "^Total" *.log || true
