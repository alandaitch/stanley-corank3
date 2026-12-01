#!/bin/bash
# Control de P12 de la sesión coordinadora.
# Espera las 8 partes de correr_p12_ec.sh. Controla cada parte cuando termina su verificador A.
# Corre el control de lista sobre las 8 partes. Cada proceso pasa por la cola de la Mac.
# Al final espera ec_listo.txt y ec_listo_b.txt. Corta la espera si un programa del agente terminó sin su archivo.
# Uso: controlar_p12_coordinador.sh dir_trabajo
W="$1"
D="$(cd "$(dirname "$0")" && pwd)"
COLA="$HOME/skills-compartidos/compartido/cola.py"
cd "$W" || exit 1
mkdir -p coord
# caffeinate queda fuera de los hijos directos. Así "wait" no lo espera.
(caffeinate -i -w $$ &)
until [ -e f12/ec_0.ver ] && [ -e f12/ec_1.ver ] && [ -e f12/ec_2.ver ] && [ -e f12/ec_3.ver ] \
  && [ -e f12/ec_4.ver ] && [ -e f12/ec_5.ver ] && [ -e f12/ec_6.ver ] && [ -e f12/ec_7.ver ]; do
  sleep 120
done
date +%s > coord/p12_inicio.txt

parte() {
  # Espera el fin del verificador A de la parte. Sigue también si ese verificador terminó sin resumen.
  sleep 120
  until grep -q errores "f12/ec_$1.ver" 2> /dev/null \
    || ! pgrep -f "verificar_ec.py 12 --arboles f12/ec_$1.jsonl" > /dev/null; do
    sleep 120
  done
  python3 "$COLA" --gb 1 --nombre coord_ec_$1 -- \
    python3 -I "$D/control_coordinador_ec.py" 12 "f12/ec_$1.jsonl" > "coord/p12_$1.txt" 2>&1
}

pids=""
for p in 0 1 2 3 4 5 6 7; do
  parte $p &
  pids="$pids $!"
done
python3 "$COLA" --gb 1 --nombre coord_lista12 -- \
  python3 -I "$D/control_coordinador_ec.py" 12 --lista f12 f12/ec_0.jsonl f12/ec_1.jsonl f12/ec_2.jsonl \
  f12/ec_3.jsonl f12/ec_4.jsonl f12/ec_5.jsonl f12/ec_6.jsonl f12/ec_7.jsonl > coord/p12_lista.txt 2>&1 &
pids="$pids $!"
wait $pids
date +%s > coord/p12_fin.txt

until [ -s f12/ec_listo.txt ] && [ -s f12/ec_listo_b.txt ]; do
  if ! pgrep -f correr_p12_ec.sh > /dev/null && [ ! -s f12/ec_listo.txt ]; then
    echo 'correr_p12_ec.sh terminó sin f12/ec_listo.txt'
    break
  fi
  if ! pgrep -f verificar_b_p12.sh > /dev/null && [ ! -s f12/ec_listo_b.txt ]; then
    echo 'verificar_b_p12.sh terminó sin f12/ec_listo_b.txt'
    break
  fi
  sleep 300
done
cat coord/p12_[0-7].txt coord/p12_lista.txt
