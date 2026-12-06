# Evidencia para la Conjetura P2 (prueba_HI2_INFORME.md §4): una familia de conjuntos de sitios 1..k-1 donde cada
# sitio s esta en a lo sumo min(2, k - s) conjuntos se dispara en el proceso libre. P2 implica la Conjetura D2.
# Partes: (a) familias puras al azar (con y sin conjuntos de un elemento); (b) familias exhaustivas chicas;
# (c) patrones con a lo sumo 2 pares fusionados por primer punto (sigma dado), decididos con la busqueda completa.
# Uso: python3 prueba_HI2_p2.py SEGUNDOS SEMILLA [K1,K2,...]   (K de la parte exhaustiva; por omision 3..7)
import sys, random, time, itertools
from prueba_HI2_lib import *

def fam_azar(k, rng, minlen):
    cap = [0] + [min(2, k - s) for s in range(1, k)]; Ss = []
    for _ in range(rng.randint(1, 2 * k)):
        av = [s for s in range(1, k) if cap[s] > 0]
        if len(av) < minlen: break
        S = sorted(rng.sample(av, rng.randint(minlen, min(len(av), 5))))
        for s in S: cap[s] -= 1
        Ss.append(S)
    return Ss

def exhaustivas(k):
    """Todas las familias (multiconjuntos de conjuntos no vacios) con multiplicidad <= min(2, k - s), salvo orden."""
    sub = [list(c) for r in range(1, k) for c in itertools.combinations(range(1, k), r)]
    cap0 = [0] + [min(2, k - s) for s in range(1, k)]
    def rec(i, cap, fam):
        yield list(fam)
        for j in range(i, len(sub)):
            S = sub[j]
            if all(cap[s] > 0 for s in S):
                for s in S: cap[s] -= 1
                fam.append(S); yield from rec(j, cap, fam); fam.pop()
                for s in S: cap[s] += 1
    yield from rec(0, cap0, [])

if __name__ == "__main__":
    seg, sem = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem); t0 = time.time()
    for minlen in (1, 2):
        n = mal = 0; t1 = time.time()
        while time.time() - t1 < seg / 3:
            k = rng.choice([3, 4, 5, 6, 7, 8, 9, 10, 11]); Ss = fam_azar(k, rng, minlen)
            if not Ss: continue
            n += 1
            if reducido(k, Ss) is None: mal += 1; print("CONTRAEJEMPLO P2:", k, Ss, flush=True)
        print("(a) familias puras al azar, conjuntos de tamano >= %d: %d familias; sin disparo %d" % (minlen, n, mal), flush=True)
    for k in [int(x) for x in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['3', '4', '5', '6', '7'])]:
        n = mal = 0
        for Ss in exhaustivas(k):
            n += 1
            if reducido(k, Ss) is None: mal += 1; print("CONTRAEJEMPLO P2:", k, Ss, flush=True)
        print("(b) exhaustivo, k = %d (sitios 1..%d): %d familias; sin disparo %d" % (k, k - 1, n, mal), flush=True)
    n = mal = 0; t1 = time.time()
    while time.time() - t1 < seg / 3:
        k = rng.choice([7, 8, 9, 10, 12, 14]); bl = patron_libre(k, rng, rng.choice([0.6, 0.8, 0.95]), rng.choice([2, 3, 4]))
        for _ in range(40):
            sigma = rng.sample(range(k), k); Ss = fusionados(k, bl, sigma)
            f = [0] * (k + 1)
            for S in Ss:
                for s in S: f[s] += 1
            if max(f) > 2: continue
            n += 1
            if not completo(k, bl, sigma): mal += 1; print("CONTRAEJEMPLO (patron):", bl, sigma, flush=True)
    print("(c) patrones con <= 2 pares fusionados por primer punto: %d casos (patron, sigma); sin omega %d" % (n, mal), flush=True)
    print("(%.0f s)" % (time.time() - t0))
