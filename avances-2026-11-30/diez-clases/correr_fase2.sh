#!/bin/bash
# Fase 2: certificados por celdas para las órbitas aplazadas, más sus tres controles.
# Uso: correr_fase2.sh dir_trabajo
# dir_trabajo contiene catalogo_10.txt. La carpeta de este script contiene fase1_aplazados.txt.
# construir_conos.py y control_conos_z3.py usan z3 (pip install z3-solver); los otros dos, solo la biblioteca estándar.
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
cd "$W" || exit 1
python3 "$D/construir_conos.py" catalogo_10.txt "$D/fase1_aplazados.txt" conos.jsonl > "$D/fase2_construir.log" 2>&1
gzip -9 -c conos.jsonl > "$D/fase2_certificados.jsonl.gz"
python3 -I "$D/verificar_conos.py" catalogo_10.txt conos.jsonl "$D/fase1_aplazados.txt" > "$D/fase2_verificar.log" 2>&1
python3 "$D/control_conos_z3.py" conos.jsonl > "$D/fase2_control_z3.log" 2>&1
python3 -I "$D/control_conos_numerico.py" catalogo_10.txt conos.jsonl 8 > "$D/fase2_control_numerico.log" 2>&1
echo "fase 2 terminada"
