#!/bin/sh
# Corre los barridos por configuracion (revision_liviana_configs.py). Registro: revision_liviana_configs.log
cd "$(dirname "$0")"
for t in "rl5 gp5 3 3000" "rl5 gp5 5 6" "rl5 c3a 3 3000" "rl5 c3a 5 6" "rl5 c3b 3 3000" "rl5 c3b 5 10" "rl5 c4 5 500" "rl5 c5 5 500" "rl5 gp4 6 500" "rl5 k1 6 500" "rl5 c4r4 6 500" "rl5 gp3 8 500" "rl5 c3 8 500" "rl5 gp2 30 500" "rl5 r1 30 500" \
         "rl4p gp4 6 500" "rl4p k1 6 500" "rl4p c4 5 500" "rl4p c5 5 500" "rl4p c4r4 6 500" "rl4p gp3 10 500" "rl4p c3 10 500" "rl4p gp2 30 500" "rl4p r1 30 500"; do
  python3 revision_liviana_configs.py $t 11
done
