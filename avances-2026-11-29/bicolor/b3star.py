# Mide (B3*): #{s : A_s impar} <= b_O, y la cota suficiente u0 >= (K-1)/2, en corridas guardadas y en los arcos.
import pickle, sys
from collections import Counter
from dbic import correr
from arcos import perfil
def impares(x, K, co):
    return sum(1 for s in range(1, x + 1) if (K + sum(1 for c in co if c[0] >= s)) % 2)
st = Counter()
for fn in sys.argv[1:]:
    for f in pickle.load(open(fn, "rb")):
        c = impares(f["x"], f["K"], f["co"])
        st[fn + " total"] += 1; st[fn + " (B3*) vale"] += c <= f["bO"]
        st[fn + " (B3) vale"] += len(f["co"]) <= f["u0"]
        st[fn + " u0>=(K-1)/2"] += 2 * f["u0"] >= f["K"] - 1
for h in range(2, 6):
    q = 2 ** h
    for nn in [2 ** j for j in range(1, h)]:
        for u0 in range(0, q + 2):
            for a0 in range(0, q + 2 - u0):
                if u0 + a0 < 2: continue
                P = perfil(q, nn, u0, a0)
                if P is None: continue
                x, K, mi, me = P
                r = correr(x, K, mi, me, len(mi) + 2 * len(me))
                if r[0] is None: st["arcos sin filas"] += 1; continue
                co, ce = r[0]; c = impares(x, K, co)
                st["arcos total"] += 1; st["arcos (B3*) vale"] += c <= len(mi); st["arcos (B3) vale"] += len(co) <= u0
                if c > len(mi): print("B3* FALLA", q, nn, u0, a0, x, K, c, len(mi))
for k, v in sorted(st.items()): print(k, v)
