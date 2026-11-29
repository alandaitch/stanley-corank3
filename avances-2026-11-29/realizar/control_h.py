"""Controla hvec (actividad externa) contra tutte_h (suma de rango, verificar.py) en todos los objetivos."""
from nucleo import hvec
from verificar import tutte_h
from objetivos import cat, FANO, AG23, CQ
import random
rng = random.Random(3); tot = bad = 0
casos = [(7, FANO, [1]*7), (7, FANO, [2,1,1,1,1,1,1]), (7, FANO, [2,2,1,1,1,1,1]), (9, AG23, [1]*9), (6, CQ, [2,1,1,1,1,2])]
for m in (4, 5, 6, 7):
    for big in cat(m):
        casos.append((m, list(big), [1]*m))
        if m < 7: casos.append((m, list(big), [rng.randint(1, 2) for _ in range(m)]))
for c in casos:
    tot += 1
    if hvec(*c) != tutte_h(*c):
        bad += 1; print("DIFERENTE", c)
print("casos", tot, "diferencias", bad)
