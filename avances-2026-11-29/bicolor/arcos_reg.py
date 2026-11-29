# Guarda las corridas OE de los arcos (q <= 16) con su registro por ronda, para stats.py.
import pickle
from dbic import correr
from arcos import perfil
F = []
for h in range(2, 5):
    q = 2 ** h
    for nn in [2 ** j for j in range(1, h)]:
        for u0 in range(0, q + 2):
            for a0 in range(0, q + 2 - u0):
                if u0 + a0 < 2: continue
                P = perfil(q, nn, u0, a0)
                if P is None: continue
                x, K, mi, me = P
                r = correr(x, K, mi, me, len(mi) + 2 * len(me))
                co, ce = r[0]
                F.append(dict(m=q, gi=nn, bits=(u0, a0), x=x, K=K, u0=u0, a0=a0, bO=len(mi), bE=len(me), mi=mi, me=me, nO=len(co), co=co, ce=ce, reg=r[2]))
pickle.dump(F, open("corridas_arcos16.pkl", "wb")); print(len(F))
