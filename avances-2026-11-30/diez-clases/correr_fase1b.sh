#!/bin/bash
# Fase 1, segunda forma: 6 carriles; cada turno de la cola procesa a lo sumo 4 partes.
# Cada carril pide turnos hasta que todas sus partes digan "sin errores".
# Uso: correr_fase1b.sh dir_trabajo
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
NL=6; P=160
for ((L = 0; L < NL; L++)); do
  (
    while true; do
      quedan=0
      for ((p = L; p < P; p += NL)); do
        grep -q "sin errores" "$W/logs/verificar_$p.log" 2>/dev/null || quedan=$((quedan + 1))
      done
      [ $quedan -eq 0 ] && break
      python3 ~/skills-compartidos/compartido/cola.py --gb 2 --nombre stanley-diez -- bash "$D/carril.sh" "$W" $L $NL $P 4
    done
  ) &
done
wait
echo "fase 1 terminada"
