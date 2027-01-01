#!/bin/sh
# Corre el censo de familias en varios regimenes. Uso: sh correr_censo.sh > censo_familias.log
cd "$(dirname "$0")"
python3 censo_familias.py 101 300 5 1 20 2 4 0.4
python3 censo_familias.py 102 300 5 1 30 2 4 0.4
python3 censo_familias.py 103 300 5 1 9 2 9 0.4
python3 censo_familias.py 104 300 5 1 20 2 20 0.3
python3 censo_familias.py 105 300 5 5 9 1 9 0.0
python3 censo_familias.py 106 300 6 1 20 2 4 0.4
python3 censo_familias.py 107 300 6 1 9 2 9 0.4
python3 censo_familias.py 108 300 6 5 9 1 9 0.0
python3 censo_familias.py 109 300 6 1 20 2 20 0.3
python3 censo_familias.py 110 200 7 1 12 2 6 0.4
python3 censo_familias.py 111 200 7 4 9 1 9 0.2
python3 censo_familias.py 112 300 4 1 20 1 20 0.2
echo FIN censo
