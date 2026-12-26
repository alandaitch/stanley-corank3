#!/bin/sh
# Corre las familias con estructura por la cola de la Mac, con tope de tiempo por corrida (perl alarm).
C="python3 $HOME/skills-compartidos/compartido/cola.py --gb 1 --nombre hi2 --"
T="perl -e 'alarm shift; exec @ARGV'"
for args in "duro 5 30 1 2000000" "steiner 0 3 2 2000000" "arco 11,10 20 3 2000000" "arco 13,12 10 4 3000000" \
            "hall 9 20 5 2000000" "tres 10 20 6 2000000" "tres 12 15 7 3000000" "duro 7 4 8 3000000"; do
  perl -e 'alarm shift; exec @ARGV' 1800 $C python3 prueba_HI2_estructura.py $args || echo "CORTADA POR TIEMPO: $args"
done
