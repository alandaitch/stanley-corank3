#!/bin/bash
# Control de P12 de la sesión coordinadora.
# Espera el fin de correr_p12_ec.sh y de verificar_b_p12.sh. Después corre control_coordinador_ec.py
# sobre las 8 partes y el control de lista. Cada proceso pasa por la cola de la Mac.
# Uso: controlar_p12_coordinador.sh dir_trabajo
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
mkdir -p coord
caffeinate -i -w $$ &
until [ -s f12/ec_listo.txt ] && [ -s f12/ec_listo_b.txt ]; do sleep 300; done
date +%s > coord/p12_inicio.txt
for p in 0 1 2 3 4 5 6 7; do
  python3 "$COLA" --gb 1 --nombre coord_ec_$p -- \
    python3 -I "$D/control_coordinador_ec.py" 12 f12/ec_$p.jsonl > coord/p12_$p.txt 2>&1 &
done
python3 "$COLA" --gb 2 --nombre coord_lista12 -- \
  python3 -I "$D/control_coordinador_ec.py" 12 --lista f12 f12/ec_0.jsonl f12/ec_1.jsonl f12/ec_2.jsonl \
  f12/ec_3.jsonl f12/ec_4.jsonl f12/ec_5.jsonl f12/ec_6.jsonl f12/ec_7.jsonl > coord/p12_lista.txt 2>&1 &
wait
date +%s > coord/p12_fin.txt
cat coord/p12_[0-7].txt coord/p12_lista.txt
