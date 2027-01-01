#!/bin/bash
# Ventanas con las genéricas en un tramo de pesos seguidos, y una muestra de C en cada una.
# Tipo L: B = {p,h},{r,r'} con p<h<r<r'; E = {u,v},{x,y} con u<v<x<y<h. Ocho especiales.
# Tipo T: B = {p,h},{r,n}, con n la letra nueva del primer paso. Siete especiales en L.
#         Sale del marco del §3 de la nota: una pareja de B tiene a n.
# Uso: BIN=<carpeta de ejecutables> bash explora_cor2.sh N nC maxPC filtro [L|T]
: "${BIN:?definir BIN}"
N=$1; NC=$2; MP=$3; FI=$4; TIPO=${5:-L}
if [ "$TIPO" = L ]; then E=8; else E=7; fi
G=$((N-E))
for ((w=0; w+G<=N; w++)); do
  s=()
  for ((i=0; i<N; i++)); do if (( i<w || i>=w+G )); then s+=($i); fi; done
  for p in 0 1 2 3 4; do
    rest=()
    for i in 0 1 2 3 4; do [ $i != $p ] && rest+=(${s[$i]}); done
    if [ "$TIPO" = L ]; then b="${s[$p]} ${s[5]} ${s[6]} ${s[7]}"; else b="${s[$p]} ${s[5]} ${s[6]} $N"; fi
    echo -n "tipo $TIPO; genericas desde $w; B = $b; E = ${rest[*]} :"
    "$BIN/cor2" una $N $b ${rest[*]} $NC $MP 1 $FI | tail -1 | cut -d'|' -f2-
  done
done
