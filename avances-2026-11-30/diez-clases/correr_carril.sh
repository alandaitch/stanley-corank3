#!/bin/bash
# Fase 1 (dominancia). Un carril recorre las partes carril, carril+carriles, ...
# Para cada parte: busca tipos, los verifica con el verificador de la revisión y borra los certificados.
# Guarda registros, fallas, muestras y la huella SHA-256 de cada certificado.
# Uso: correr_carril.sh dir_trabajo carril carriles partes
# dir_trabajo contiene catalogo_10.txt, buscar_diez y verificar_aplazados (compilado con -DIDX32).
W="$1"; L="$2"; NL="$3"; P="$4"
cd "$W" || exit 1
mkdir -p cert logs
for ((p = L; p < P; p += NL)); do
  if [ -f logs/verificar_$p.log ] && grep -q "sin errores" logs/verificar_$p.log; then continue; fi
  t0=$(date +%s)
  ./buscar_diez $P $p cert/d$p 2 4 > logs/buscar_$p.out 2> logs/buscar_$p.err || { echo "parte $p: falla del buscador"; continue; }
  t1=$(date +%s)
  shasum -a 256 cert/d$p.tipos cert/d$p.idx > logs/huella_$p.txt
  ./verificar_aplazados 10 cert/d$p 1 $P $p 1 logs/muestras_$p.txt 2 4 > logs/verificar_$p.log
  t2=$(date +%s)
  cp cert/d$p.fallas logs/fallas_$p.txt
  echo "parte $p buscar_s $((t1 - t0)) verificar_s $((t2 - t1))" >> logs/tiempos.txt
  rm -f cert/d$p.idx cert/d$p.tipos cert/d$p.fallas
done
