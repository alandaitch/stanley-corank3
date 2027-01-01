#!/bin/bash
# P12 completo con arbol_ec: 8 partes con la cola; cada parte se verifica al terminar.
# Al final corre verificar_ec.py --lista y guarda el SHA-256 de cada certificado.
# Uso: correr_p12_ec.sh dir_trabajo
# Requiere dir_trabajo/arbol_ec compilado y dir_trabajo/f12/sin_todos.txt.
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
date +%s > f12/ec_inicio.txt
bash "$D/correr_ec.sh" "$W" 12 f12/sin_todos.txt f12/ec 8
date +%s > f12/ec_fin_partes.txt
python3 "$COLA" --gb 2 --nombre lista12 -- python3 "$D/verificar_ec.py" 12 --lista f12/sin_todos.txt \
  f12/ec_0.jsonl f12/ec_1.jsonl f12/ec_2.jsonl f12/ec_3.jsonl f12/ec_4.jsonl f12/ec_5.jsonl f12/ec_6.jsonl f12/ec_7.jsonl \
  > f12/ec_lista.txt 2>&1
shasum -a 256 f12/ec_*.jsonl > f12/ec_huellas.txt
date +%s > f12/ec_fin.txt
echo listo > f12/ec_listo.txt
