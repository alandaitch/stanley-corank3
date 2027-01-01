#!/bin/sh
# Tipos chicos y de control: todos los tipos de R con a lo sumo 5 puntos que no son gp5, c3a ni c3b.
cd "$(dirname "$0")"
for t in r1 gp2 gp3 c3 gp4 k1 c4r4 c4 c5; do python3 barrer_rl.py $t 0 1 certs_otros 900; done
echo FIN chicos
