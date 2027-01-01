#!/bin/bash
# Control cruzado de la fase 1 en algunas partes.
#  1. Regenera el certificado con buscar_diez y compara su huella SHA-256 con la guardada.
#  2. Lo verifica con verificar_aplazados (lógica original) y con verificar_rapido.
#  3. Compara las dos salidas entre sí y con el registro guardado de la parte.
# Uso: control_cruzado.sh dir_trabajo parte [parte ...]
W="$1"; shift
cd "$W" || exit 1
mkdir -p cruz
for p in "$@"; do
  ./buscar_diez 160 $p cruz/d$p 2 4 > /dev/null 2> /dev/null
  h1=$(shasum -a 256 cruz/d$p.tipos cruz/d$p.idx | awk '{print $1}' | tr '\n' ' ')
  h0=$(awk '{print $1}' logs/huella_$p.txt | tr '\n' ' ')
  [ "$h1" = "$h0" ] && echo "parte $p: huella igual a la guardada" || echo "parte $p: HUELLA DISTINTA"
  ./verificar_aplazados 10 cruz/d$p 1 160 $p 0 - 2 4 > cruz/orig_$p.log
  ./verificar_rapido 10 cruz/d$p 1 160 $p 0 - 2 4 > cruz/rap_$p.log
  cmp -s cruz/orig_$p.log cruz/rap_$p.log && echo "parte $p: verificadores con salida idéntica" || echo "parte $p: SALIDAS DISTINTAS"
  cmp -s cruz/orig_$p.log logs/verificar_$p.log && echo "parte $p: igual al registro guardado" || echo "parte $p: DISTINTO del registro guardado"
  tail -2 cruz/rap_$p.log
  rm -f cruz/d$p.idx cruz/d$p.tipos cruz/d$p.fallas
done
