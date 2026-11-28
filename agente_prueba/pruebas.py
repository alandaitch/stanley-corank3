"""Pruebas de una variante. Uso: python3 pruebas.py modulo funcion modo [args]
modos: contra | adm nmin nmax | planos qmax | disenos vmax
La funcion recibe (K, k, big) y devuelve (cadenas, info) o (None, motivo)."""
import sys, importlib
from collections import Counter
from algoD import STANLEY
sys.path.insert(0, STANLEY)
from virtual_labels import check_labels
from virtual_enum import candidates

CONTRA = [
    ("PG(2,11) en 4 rectas concurrentes", 45, 12, [12, 12, 12] + [4] * 121),
    ("5 rectas generales, orden 13", 60, 14, [14] * 4 + [5] * 73 + [4] * 90 + [3] * 15),
    ("admisible n=34", 34, 9, [9, 9, 9, 8] + [4] * 63 + [3] * 3),
]

def run(f, n, K, big):
    if not any(m >= 4 for m in big):
        # J = 0 o J = 1 se prueban igual
        pass
    if not any(m >= 3 for m in big):
        return True, None
    ch, info = f(K, n - K, big)
    if ch is None:
        return False, info
    check_labels(n, K, big, ch)
    return True, info

if __name__ == "__main__":
    mod, fn, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    f = getattr(importlib.import_module(mod), fn)
    if mode == "contra":
        for name, n, K, big in CONTRA:
            print(name, run(f, n, K, big))
    elif mode == "adm":
        for n in range(int(sys.argv[4]), int(sys.argv[5]) + 1):
            tot = bad = 0; why = Counter(); ex = []
            for K in range(3, n):
                for big in candidates(n, K):
                    tot += 1
                    ok, info = run(f, n, K, big)
                    if not ok:
                        bad += 1; why[info.split(" (")[0]] += 1
                        if len(ex) < 3: ex.append((K, big, info))
            print("n=%d admisibles=%d fallas=%d %s %s" % (n, tot, bad, dict(why), ex), flush=True)
    elif mode == "planos":
        bad = 0
        for q in range(2, int(sys.argv[4]) + 1):
            v = q * q + q + 1
            for name, n, K, big in (("PG", v, q + 1, [q + 1] * (v - 1)), ("AG", q * q, q, [q] * (q * q + q - 1))):
                if K < 3: continue
                ok, info = run(f, n, K, big)
                if not ok:
                    bad += 1; print("FALLA", name, q, info, flush=True)
        print("planos hasta orden", sys.argv[4], "fallas:", bad)
    elif mode == "disenos":
        vmax = int(sys.argv[4]); tot = bad = 0; m = 3
        while m * m - m + 1 <= vmax:
            for v in range(m * m - m + 1, vmax + 1):
                if (v - 1) % (m - 1) or (v * (v - 1)) % (m * (m - 1)): continue
                lines = v * (v - 1) // (m * (m - 1))
                tot += 1
                ok, info = run(f, v, m, [m] * (lines - 1))
                if not ok:
                    bad += 1; print("FALLA diseno v=%d m=%d %s" % (v, m, info), flush=True)
            m += 1
        print("disenos hasta v =", vmax, "| parametros:", tot, "| fallas:", bad)
