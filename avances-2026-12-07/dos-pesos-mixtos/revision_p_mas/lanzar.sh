#!/bin/zsh
# Lanza los controles de la revisión del Teorema P+ en segundo plano.
# Si COLA nombra un programa de cola, lo antepone a cada trabajo.
# Uso: zsh lanzar.sh LOTE   (LOTE = 1, 2, 3, 4 o 5)
# Cada trabajo escribe NOMBRE.log y, si corresponde, NOMBRE_fallas.jsonl.
cd "$(dirname "$0")"
COLA=${COLA:-}

trabajo() {
  local nombre=$1; shift
  if [[ -n $COLA ]]; then
    nohup python3 $COLA --gb 1 --nombre revP-$nombre -- python3 "$@" > $nombre.log 2>&1 &
  else
    nohup python3 "$@" > $nombre.log 2>&1 &
  fi
}

case $1 in
  1)
    trabajo tablas tablas.py 40 30 40 16
    trabajo todo_n4_p0 recorrido.py todo 4 1 12 --parte 0/3 --cruce 50 --log todo_n4_p0
    trabajo todo_n4_p1 recorrido.py todo 4 1 12 --parte 1/3 --cruce 50 --log todo_n4_p1
    trabajo todo_n4_p2 recorrido.py todo 4 1 12 --parte 2/3 --cruce 50 --log todo_n4_p2
    trabajo todo_n6_p0 recorrido.py todo 6 1 6 --parte 0/2 --cruce 50 --log todo_n6_p0
    trabajo todo_n6_p1 recorrido.py todo 6 1 6 --parte 1/2 --cruce 50 --log todo_n6_p1
    ;;
  2)
    trabajo todo_n8_p0 recorrido.py todo 8 1 5 --parte 0/3 --cruce 50 --log todo_n8_p0
    trabajo todo_n8_p1 recorrido.py todo 8 1 5 --parte 1/3 --cruce 50 --log todo_n8_p1
    trabajo todo_n8_p2 recorrido.py todo 8 1 5 --parte 2/3 --cruce 50 --log todo_n8_p2
    trabajo todo_n10 recorrido.py todo 10 1 4 --cruce 50 --log todo_n10
    trabajo todo_n2 recorrido.py todo 2 1 24 --cruce 1 --log todo_n2
    trabajo controles controles.py 2:16 4:10 6:5 8:4
    ;;
  3)
    trabajo sincota_n2 recorrido.py todo 2 1 16 --sin-cota --cruce 10 --log sincota_n2
    trabajo sincota_n4_p0 recorrido.py todo 4 1 9 --sin-cota --parte 0/2 --cruce 50 --log sincota_n4_p0
    trabajo sincota_n4_p1 recorrido.py todo 4 1 9 --sin-cota --parte 1/2 --cruce 50 --log sincota_n4_p1
    trabajo sincota_n6 recorrido.py todo 6 6 6 --sin-cota --cruce 50 --log sincota_n6
    trabajo variantes_n4 recorrido.py todo 4 1 10 --variantes 3 --cruce 100 --log variantes_n4
    trabajo variantes_n6 recorrido.py todo 6 1 5 --variantes 3 --cruce 100 --log variantes_n6
    ;;
  4)
    trabajo variantes_n8 recorrido.py todo 8 1 4 --variantes 3 --cruce 100 --log variantes_n8
    trabajo todas_n4 recorrido.py todo 4 1 9 --todas --cruce 200 --log todas_n4
    trabajo todas_n6 recorrido.py todo 6 1 5 --todas --cruce 200 --log todas_n6
    trabajo todas_n8 recorrido.py todo 8 1 3 --todas --cruce 200 --log todas_n8
    trabajo azar recorrido.py azar 100000 2 20 1 24 7 --variantes 2 --cruce 20 --log azar
    trabajo sesgado recorrido.py sesgado 100000 2 20 1 24 8 --variantes 2 --cruce 20 --log sesgado
    ;;
  5)
    # rangos de la §10 de la nota, con x máximo; cruce externo; ideales 3D
    trabajo xmax_n2 recorrido.py todo 2 3 16 --xmax --cruce 50 --log xmax_n2
    trabajo xmax_n4 recorrido.py todo 4 3 12 --xmax --cruce 50 --log xmax_n4
    trabajo xmax_n6 recorrido.py todo 6 3 6 --xmax --cruce 50 --log xmax_n6
    trabajo xmax_n8 recorrido.py todo 8 3 4 --xmax --cruce 50 --log xmax_n8
    trabajo xmax_n10 recorrido.py todo 10 3 3 --xmax --cruce 50 --log xmax_n10
    trabajo cruce_externo cruce_externo.py 3000 5
    trabajo ideales_p_mas ideales_p_mas.py 3000 400 11
    trabajo ideales_p_mas_s12 ideales_p_mas.py 3000 400 12
    ;;
esac
