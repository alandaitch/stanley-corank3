#!/bin/zsh
# Corre las mediciones grandes con la cola de la Mac. Uso: ./correr.sh
cd "$(dirname "$0")"
COLA=~/skills-compartidos/compartido/cola.py
corre() {  # geometria modo N semilla tope
  ( python3 $COLA --gb 1 --nombre giros-$1-$2 -- python3 experimento.py $1 $2 $3 $4 $5 > exp_$1_$2_$4.log 2>&1 \
    && gzip -f9 giros_$1_$2_$4.jsonl ) &
}
corre fano lejos 20000 101 20000
corre fano azar 20000 102 20000
corre fano salidas 20000 103 20000
corre ag23 lejos 2000 201 300
corre ag23 azar 2000 202 300
corre ag23 salidas 5000 203 300
corre pg10 lejos 1000 301 300
corre pg10 azar 1000 302 300
corre pg10 salidas 3000 303 300
wait
