#!/bin/bash
# Repetición propia del caso recta mayor >= 5 (330 geometrías), con el buscador nuevo y el verificador rápido.
# 16 partes en 2 carriles; cada turno de la cola procesa a lo sumo 2 partes.
# Uso: correr_r5.sh dir_trabajo_r5   (con catalogo_10.txt, buscar_diez y verificar_rapido)
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
NL=2; P=16
for ((L = 0; L < NL; L++)); do
  (
    while true; do
      quedan=0
      for ((p = L; p < P; p += NL)); do
        grep -q "sin errores" "$W/logs/verificar_$p.log" 2>/dev/null || quedan=$((quedan + 1))
      done
      [ $quedan -eq 0 ] && break
      python3 ~/skills-compartidos/compartido/cola.py --gb 2 --nombre stanley-diez -- bash "$D/carril_r.sh" "$W" $L $NL $P 2 verificar_rapido 5 9
    done
  ) &
done
wait
echo "recta >= 5 terminada"
