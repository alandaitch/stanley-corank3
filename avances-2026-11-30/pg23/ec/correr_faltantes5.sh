#!/bin/bash
# Certifica las 5 órbitas de P12 que superaron los topes de arbol_ec (64 bits).
# Usa arbol_ec128 (máscaras de 128 bits, profundidad hasta 115) y la cola de la Mac.
# Al terminar, une los certificados y corre los tres verificadores independientes.
# Uso: correr_faltantes5.sh dir_trabajo
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
(caffeinate -i -w $$ &)
date +%s > f12/f5_inicio.txt
pids=""
for i in 0 1 2 3 4; do
  (
    python3 "$COLA" --gb 1 --nombre p12_f5_$i -- \
      env CORTE=0 PROF=115 HOJAS=100000 "$W/arbol_ec128" 12 "f12/ec_f5_$i.jsonl" "f12/faltantes5.txt" $i 5 \
      > "f12/ec_f5_$i.log" 2>&1
  ) &
  pids="$pids $!"
done
wait $pids
cat f12/ec_f5_[0-4].jsonl > f12/ec_faltantes5.jsonl
date +%s > f12/f5_fin_cons.txt

python3 "$COLA" --gb 1 --nombre p12_f5_ver -- bash -c "
  python3 \"$D/verificar_ec.py\" 12 --arboles f12/ec_faltantes5.jsonl > f12/ec_faltantes5.ver 2>&1
  python3 \"$D/verificar_ec_b.py\" 12 f12/ec_faltantes5.jsonl > f12/ec_faltantes5.verb 2>&1
  python3 -I \"$D/control_coordinador_ec.py\" 12 f12/ec_faltantes5.jsonl > coord/p12_faltantes5.txt 2>&1
  python3 \"$D/verificar_ec.py\" 12 --lista f12/sin_todos.txt f12/ec_[0-7].jsonl f12/ec_faltantes5.jsonl > f12/ec_lista_completa.txt 2>&1
  python3 -I \"$D/control_coordinador_ec.py\" 12 --lista f12 f12/ec_[0-7].jsonl f12/ec_faltantes5.jsonl > coord/p12_lista_completa.txt 2>&1
  shasum -a 256 f12/ec_faltantes5.jsonl > f12/ec_faltantes5_huella.txt
"
date +%s > f12/f5_fin.txt
echo listo > f12/f5_listo.txt
