"""Experimento 7. Pegado mixto en el catalogo, cruzado con el presupuesto (B).

Uso: python3 exp_mixto.py mmin mmax
Verifica contra h cada ideal pegado (a = 1 y a = 3).
"""
import sys
from collections import Counter

import rayos as R
import mixto as M
from cobertura import hipotesis

if __name__ == "__main__":
    mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
    for m in range(mmin, mmax + 1):
        cuenta = Counter()
        ejemplos = []
        vistos = {}
        nver = 0
        for rectas in R.catalogo(m):
            for p in range(m):
                rayos = [L for L in rectas if p in L]
                Lmax = max(rayos, key=len)
                pf = R.perfil(rectas, p, Lmax)
                if pf in vistos:
                    est = vistos[pf]
                else:
                    est, det = M.probar(rectas, m, p)
                    vistos[pf] = est
                    nver += 1
                gL, otros, ext = pf
                B = True if max(ext) < 3 else hipotesis(gL, otros, ext)[0]
                cuenta[(est, "B" if B else "no B")] += 1
                if est == "no" and not B and len(ejemplos) < 8:
                    ejemplos.append((p, pf))
        print("m = %d | perfiles %d | pares por (pegado mixto, presupuesto): %s" % (m, len(vistos), dict(sorted(cuenta.items()))), flush=True)
        for p, pf in ejemplos:
            print("   ni pegado ni (B): rayos=%s ext=%s" % ((pf[0],) + pf[1], dict(Counter(pf[2]))))
