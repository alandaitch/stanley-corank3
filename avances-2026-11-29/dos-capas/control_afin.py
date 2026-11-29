# Primer piso de D′ en el plano afín AG(2,q). El haz de un punto del infinito pide q ladrillos de tamaño q-1.
import sys
from base import *
sys.path.insert(0, os.path.join(RAIZ, "avances-2026-11-28", "pesos-uno-y-dos"))
from dprima import dprime_chains
for q in (4, 5, 7, 9, 11):
    n, K = q*q, q
    sec = [q]*(q*q + q - 1)
    ch, why = dprime_chains(n, K, sec)
    tam1 = sorted((1 + len(c) for c in ch), reverse=True)
    print("q", q, "cadenas", len(ch), "| ladrillos del piso 1:", tam1[:10], "| de tamaño >= q-1:", sum(1 for t in tam1 if t >= q - 1), "| el haz pide", q)
