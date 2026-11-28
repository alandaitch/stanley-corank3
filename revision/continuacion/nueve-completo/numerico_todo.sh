#!/bin/bash
# Control numérico de todas las muestras, en paralelo.
python3 -I numerico.py muestras_m3.txt muestras_m4.txt muestras_m5.txt muestras_m6.txt muestras_m7.txt > numerico_m3a7.log &
python3 -I numerico.py muestras_m8.txt > numerico_m8.log &
for p in 0 1 2 3 4 5 6 7; do python3 -I numerico.py muestras_m9_p$p.txt > numerico_m9_p$p.log & done
wait
