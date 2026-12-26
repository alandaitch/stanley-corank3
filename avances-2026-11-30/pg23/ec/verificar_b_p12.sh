#!/bin/bash
# Segunda verificación de P12 con verificar_ec_b.py (otra implementación, mismo autor).
# Cada parte espera a que termine su verificación con verificar_ec.py. Así ocupa el mismo hueco.
# Uso: verificar_b_p12.sh dir_trabajo
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
for p in 0 1 2 3 4 5 6 7; do
  (
    until [ -s f12/ec_$p.ver ] && grep -q "^archivo" f12/ec_$p.ver; do sleep 60; done
    python3 "$COLA" --gb 1 --nombre verb_12_$p -- python3 "$D/verificar_ec_b.py" 12 f12/ec_$p.jsonl > f12/ec_$p.verb 2>&1
  ) &
done
wait
cat f12/ec_*.verb > f12/ec_verificador_b.txt
echo listo > f12/ec_listo_b.txt
