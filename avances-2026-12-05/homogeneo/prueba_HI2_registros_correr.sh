#!/bin/sh
# Registros de los controles de prueba_HI2, por la cola de la Mac, con tope de tiempo (perl alarm).
C="python3 $HOME/skills-compartidos/compartido/cola.py --gb 1 --nombre hi2 --"
tope() { s=$1; shift; perl -e 'alarm shift; exec @ARGV' "$s" "$@" || echo "TERMINO CON ERROR O POR TOPE: $*"; }
{ python3 prueba_HI2_lemaR.py 5 0 1 exhaustivo; tope 1500 $C python3 prueba_HI2_lemaR.py 6 300 2; tope 1500 $C python3 prueba_HI2_lemaR.py 7 300 3; } > prueba_HI2_lemaR.log 2>&1
{ tope 600 $C python3 prueba_HI2_u1.py 200 7; } > prueba_HI2_u1.log 2>&1
{ tope 1500 $C python3 prueba_HI2_p2.py 600 5; tope 5400 $C python3 prueba_HI2_p2.py 3 6 8; } > prueba_HI2_p2.log 2>&1
