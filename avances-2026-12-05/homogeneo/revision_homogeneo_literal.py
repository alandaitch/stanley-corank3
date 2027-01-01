"""Control literal de la clase 0 del informe: (F) por su definición (sumas de pesos de fichas), sin el modelo de paquetes.
Busca (sigma, omega) con (F) para todo sigma de 7 puntos, con un punto de peso x y seis de peso w.
Uso: python3 revision_homogeneo_literal.py fallas7.txt X W [procesos]"""
import sys, itertools, multiprocessing as mp
import revision_homogeneo_pesos as PS

K = 7


def literal_omega_exists(args):
    bp, sigma, a = args
    owner = {}
    for u, bl in enumerate(bp):
        for (x, y) in bl:
            owner[(x, y)] = u
    lug = lambda p, q: owner[(min(p, q), max(p, q))]
    # fichas de la etapa s (0-based): lista de (lugar, peso)
    fich = [[(lug(sigma[s], sigma[t]), a[sigma[t]]) for t in range(s + 1, K)] for s in range(K)]
    m = len(bp)
    full = (1 << m) - 1
    failed = set()

    def ok_prefix(P):
        for s in range(K - 1):
            d = sum(w for (u, w) in fich[s] if (P >> u) & 1) - sum(w for (u, w) in fich[s + 1] if (P >> u) & 1)
            if d < 0 or d > a[sigma[s + 1]]:
                return False
        return True

    def dfs(P):
        if P == full:
            return True
        if P in failed:
            return False
        for u in range(m):
            if (P >> u) & 1:
                continue
            Q = P | (1 << u)
            if ok_prefix(Q) and dfs(Q):
                return True
        failed.add(P)
        return False

    return sigma if dfs(0) else None


if __name__ == "__main__":
    path, X, W = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    cases = [PS.parse(l) for l in open(path) if l.strip()]
    classes = {}
    for v, bl in cases:
        classes.setdefault(PS.canon(v, bl), (v, bl))
    key, (v, bl) = sorted(classes.items())[0]
    print("clase 0: punto distinguido", key[0], "bloques (pares por lugar):", ["".join(f"{a}{b}" for a, b in sorted(b_)) if False else ",".join(f"{a}{b}" for a, b in b_) for b_ in key[1]] if False else key[1])
    a = {p: W for p in range(K)}
    a[v] = X
    print(f"pesos: punto {v} pesa {X}; los otros seis pesan {W}")
    jobs = [(bl, list(sg), a) for sg in itertools.permutations(range(K))]
    with mp.Pool(nproc) as pool:
        found = [r for r in pool.imap_unordered(literal_omega_exists, jobs, chunksize=20) if r is not None]
    print(f"sigma probados={len(jobs)}; sigma con orden omega que cumple (F) literal={len(found)}")
    if found:
        print("ejemplo:", found[0])
