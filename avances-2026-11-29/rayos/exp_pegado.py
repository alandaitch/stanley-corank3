"""Experimento 5. Pegado transversal de D'(Q) con la escalera de rayos, en el catalogo.

Uso: python3 exp_pegado.py mmin mmax
Cuenta los pares (N, p) donde el pegado sirve, y los cruza con el presupuesto (B) del tablero.
"""
import sys
from collections import Counter

import rayos as R
import pegado as P
from cobertura import hipotesis

if __name__ == "__main__":
    mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
    for m in range(mmin, mmax + 1):
        cuenta = Counter()
        ejemplos = []
        vistos = {}
        for rectas in R.catalogo(m):
            for p in range(m):
                rayos = [L for L in rectas if p in L]
                Lmax = max(rayos, key=len)
                pf = R.perfil(rectas, p, Lmax)
                if pf in vistos:
                    est = vistos[pf]
                else:
                    est, det = P.probar(rectas, m, p)
                    vistos[pf] = est
                gL, otros, ext = pf
                B = True if max(ext) < 3 else hipotesis(gL, otros, ext)[0]
                cuenta[(est, "B" if B else "no B")] += 1
                if est == "sin dominio" and not B and len(ejemplos) < 8:
                    ejemplos.append((rectas, p, pf))
        print("m = %d | perfiles %d | pares por (pegado, presupuesto): %s" % (m, len(vistos), dict(sorted(cuenta.items()))), flush=True)
        for rectas, p, pf in ejemplos:
            print("   ni pegado ni (B): p=%d rayos=%s ext=%s" % (p, (pf[0],) + pf[1], dict(Counter(pf[2]))))
