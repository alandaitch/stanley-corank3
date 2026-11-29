# Casos del catálogo con pérdida igual a x-1 y casos al azar con muchas unidades del medio.
import sys, random
from collections import Counter
from base import *

def analiza(m, L, L0):
    K, x, sec, b, bext = datos(m, L, L0)
    tr = []
    ch = dprima(m, K, sec, tr)
    if ch is None:
        return None
    fl = pisos(m, K, ch, orden=True)
    rs = [r_ for c, r_, U in fl]
    Us = [U for c, r_, U in fl]
    mid = sum(U - r_ for U, r_ in zip(Us, rs))
    sub_ = sum(max(0, rs[i + 1] - rs[i]) for i in range(len(rs) - 1))
    return dict(m=m, K=K, x=x, b=b, bext=bext, ch=ch, rs=rs, Us=Us, mid=mid, sub=sub_, perd=mid + sub_, tr=tr, sec=sorted(sec, reverse=True), fl=fl)

def muestra(d, pisos_=False):
    print("holgura", d["x"] - 1 - d["perd"], "medio", d["mid"], "subidas", d["sub"], "m", d["m"], "K", d["K"], "x", d["x"], "b", d["b"], "bext", d["bext"], "sec", d["sec"])
    print("  cadenas", d["ch"])
    print("  r", d["rs"])
    print("  U", d["Us"])
    for info in d["tr"]:
        if "p" in info:
            print("   ronda p=%d fp=%d q=%d u=%s f=%s sal=%s" % (info["p"], info["fp"], info["q"], info["u"], info["f"], info["sal"]))
        else:
            print("   libres finales", info["final_libres"])
    if pisos_:
        for j, (c, r, U) in enumerate(d["fl"], start=1):
            print("   piso", j, c)

if __name__ == "__main__":
    if sys.argv[1] == "catalogo":
        vistos = set()
        for m, L in catalogo(4, int(sys.argv[2])):
            big = max(len(y) for y in L)
            for L0 in L:
                if len(L0) != big:
                    continue
                d = analiza(m, L, L0)
                if d and d["perd"] == d["x"] - 1:
                    key = (m, d["K"], tuple(d["sec"]))
                    if key in vistos:
                        continue
                    vistos.add(key)
                    muestra(d)
    else:
        rng = random.Random(int(sys.argv[3]))
        res = []
        for it in range(int(sys.argv[2])):
            q, sub, r = azar(rng, qs=(5, 7, 11), nmax=40)
            if r is None:
                continue
            m, L = r
            big = max(len(y) for y in L)
            L0 = [y for y in L if len(y) == big][0]
            d = analiza(m, L, L0)
            if d:
                res.append(d)
        res.sort(key=lambda d: -d["mid"])
        for d in res[:int(sys.argv[4])]:
            muestra(d, True)
