#!/bin/bash
# Fase 1 (dominancia). Un carril recorre las partes carril, carril+carriles, ...
# Para cada parte: busca tipos, los verifica y borra los certificados.
# Guarda registros, fallas, muestras y la huella SHA-256 de cada certificado.
# Variante de carril.sh con el filtro de recta mayor como argumento.
# Es idempotente: saltea las partes ya verificadas y completa su limpieza.
# Procesa a lo sumo K partes nuevas y termina (así la cola de la Mac intercala otros trabajos).
# Uso: carril_r.sh dir_trabajo carril carriles partes K verificador rmin rmax
# dir_trabajo contiene catalogo_10.txt, buscar_diez y el verificador (por defecto verificar_rapido, con -DIDX32).
W="$1"; L="$2"; NL="$3"; P="$4"; K="${5:-1000}"; V="${6:-verificar_rapido}"; RMIN="${7:-2}"; RMAX="${8:-4}"
cd "$W" || exit 1
mkdir -p cert logs
hechas=0
for ((p = L; p < P; p += NL)); do
  if [ -f logs/verificar_$p.log ] && grep -q "sin errores" logs/verificar_$p.log; then
    if [ -f cert/d$p.fallas ]; then cp cert/d$p.fallas logs/fallas_$p.txt; fi
    rm -f cert/d$p.idx cert/d$p.tipos cert/d$p.fallas
    continue
  fi
  [ $hechas -ge $K ] && break
  t0=$(date +%s)
  ./buscar_diez $P $p cert/d$p $RMIN $RMAX > logs/buscar_$p.out 2> logs/buscar_$p.err || { echo "parte $p: falla del buscador"; continue; }
  t1=$(date +%s)
  shasum -a 256 cert/d$p.tipos cert/d$p.idx > logs/huella_$p.txt
  ./$V 10 cert/d$p 1 $P $p 1 logs/muestras_$p.txt $RMIN $RMAX > logs/verificar_$p.log
  t2=$(date +%s)
  cp cert/d$p.fallas logs/fallas_$p.txt
  echo "parte $p buscar_s $((t1 - t0)) verificar_s $((t2 - t1)) verificador $V" >> logs/tiempos.txt
  rm -f cert/d$p.idx cert/d$p.tipos cert/d$p.fallas
  hechas=$((hechas + 1))
done
