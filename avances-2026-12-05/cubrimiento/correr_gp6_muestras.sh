#!/bin/sh
# Muestras con 6 puntos en posicion general: una camara de cada configuracion de prueba_gp6.py, con tope de 25 minutos.
cd "$(dirname "$0")"
python3 prueba_gp6.py mixta 012345 1500
python3 prueba_gp6.py mixta 350142 1500
python3 prueba_gp6.py simples 012345 1500
python3 prueba_gp6.py simples 402513 1500
echo FIN muestras gp6
