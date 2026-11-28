"""Prueba reglas para elegir f en el Problema U.
Reglas: f = recta mayor; f = 2; f = cada tamano de recta presente."""
import random
import sys
from catalog3 import load_catalog, all_lines
from forced import random_linear_space
from virtual_u import solve_u, check_u

def dists_catalog(m):
    seen = {}
    for big in load_catalog(m):
        lines = all_lines(m, big)
        sizes = tuple(sorted((len(H) for H in lines), reverse=True))
        if len(sizes) > 1:
            seen[sizes] = seen.get(sizes, 0) + 1
    return seen

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "catalogo":
        for m in (8, 9, 10):
            seen = dists_catalog(m)
            failK = []
            fail_each = {}
            for sizes in seen:
                K = sizes[0]
                N = solve_u(m, sizes, K)
                if N is None:
                    failK.append(sizes)
                else:
                    check_u(m, sizes, K, N)
                for f in sorted(set(sizes)):
                    if solve_u(m, sizes, f) is None:
                        fail_each.setdefault(f, []).append([x for x in sizes if x > 2])
            print("puntos", m, "| distribuciones", len(seen), "| fallas con f = recta mayor:", len(failK))
            for f, lst in sorted(fail_each.items()):
                print("   f =", f, "(tamano presente) falla en", len(lst), "casos; ejemplos:", lst[:4])
    else:
        trials, seed = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(seed)
        done = fail = 0
        maxn = 0
        while done < trials:
            m = rng.randint(8, 40)
            m, lines = random_linear_space(m, rng, tries=rng.randint(3, 200), maxsize=rng.choice([3, 4, 5, 6, 8, 10]))
            sizes = tuple(sorted((len(H) for H in lines), reverse=True))
            if len(sizes) <= 1:
                continue
            K = sizes[0]
            N = solve_u(m, sizes, K)
            if N is None:
                fail += 1
                print("FALLA f=K:", m, [x for x in sizes if x > 2], flush=True)
            else:
                check_u(m, sizes, K, N)
            done += 1
            maxn = max(maxn, m)
        print("espacios al azar:", done, "| fallas con f = recta mayor:", fail, "| maximo de puntos:", maxn)
