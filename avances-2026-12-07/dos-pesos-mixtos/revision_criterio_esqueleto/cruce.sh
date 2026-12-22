#!/bin/zsh
# cruce.sh -- compara el programa rapido (rev dump) con la fuerza bruta literal en Python (bruto.py).
cd "$(dirname "$0")"
ok=0; mal=0
while read -r c p2 p1 p0; do
  [ -z "$c" ] && continue
  a=$(./rev dump $c "$p2" "$p1" "$p0")
  b=$(python3 -B bruto.py $c "$p2" "$p1" "$p0")
  n0=$(echo -n "$b" | tr -cd '0' | wc -c | tr -d ' ')
  n1=$(echo -n "$b" | tr -cd '1' | wc -c | tr -d ' ')
  n2=$(echo -n "$b" | tr -cd '2' | wc -c | tr -d ' ')
  if [ "$a" = "$b" ]; then ok=$((ok+1)); echo "IGUAL  c=$c W2=$p2 W1=$p1 W0=$p0 cadena=$n0 falla=$n1 sincont=$n2"; else mal=$((mal+1)); echo "DIFIERE c=$c W2=$p2 W1=$p1 W0=$p0"; fi
done < "$1"
echo "iguales=$ok distintas=$mal"
