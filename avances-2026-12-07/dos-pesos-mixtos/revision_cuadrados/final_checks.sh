#!/bin/zsh
# Controles finales en serie (un núcleo). Cada script tiene su propio signal.alarm.
cd "$(dirname "$0")"
echo INICIO $(date)
python3 estrella.py 600 > estrella.log 2>&1; echo estrella $? $(date)
python3 estrella_gt.py > estrella_gt.log 2>&1; echo estrella_gt $? $(date)
python3 estrella_uniforme.py > estrella_uniforme.log 2>&1; echo estrella_uniforme $? $(date)
python3 lemas34.py 600 > lemas34.log 2>&1; echo lemas34 $? $(date)
python3 ambig_K.py > ambig_K.log 2>&1; echo ambig_K $? $(date)
python3 prop_o_dfs.py 600 > prop_o_dfs.log 2>&1; echo prop_o_dfs $? $(date)
python3 prop_o_ilp.py 1500 prop_o_ilp.jsonl prop_o.jsonl > prop_o_ilp.log 2>&1; echo prop_o_ilp $? $(date)
echo FIN_CONTROLES
