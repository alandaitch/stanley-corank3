"""Recalcula el nivel de cubrimiento universal de los casos sin nivel de un registro de exp_uc_sts.

Uso: python3 caso_uc.py registro geometria kmax
"""
import json
import sys
import time

from base import ag23, sts13, sts15
from exp_uc_k import nivel
from pisos import Pisos

d = json.load(open(sys.argv[1]))
m, R = {"ag23": ag23, "sts13": sts13, "sts15": sts15}[sys.argv[2]]()
kmax = int(sys.argv[3])
for c in d["casos"]:
    if c["nivel"] is None:
        t0 = time.time()
        P = Pisos(m, R, c["a"])
        k = nivel(P, (1 << m) - 1, c["p"], kmax)
        print("pesos", c["a"], "p", c["p"], "modo", c["modo"], "nivel con kmax=%d:" % kmax, k, "seg", round(time.time() - t0, 1), flush=True)
