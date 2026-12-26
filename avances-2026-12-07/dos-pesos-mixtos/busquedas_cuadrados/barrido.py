"""Barrido de vectores (H, C, V, V3) con condiciones necesarias por punto.
Tipos (w >= a): H=(2,1) [w,0], V=(1,2) [a;0], C=(2,2) [[w+a,a],[w,0]], V3=(1,3) [2a;a;0].
"""
import sys, signal, json, itertools
import z3
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from grid import buscar, mostrar



def empaque(m):
    v = (m * ((m - 1) // 2)) // 3
    if m % 6 == 5:
        v -= 1
    return max(v, 0)


def factible(n, m, H, C, V, V3):
    # pares distintos
    if H + C > n * (n - 1) // 2:
        return False
    if C + V + 3 * V3 > m * (m - 1) // 2:
        return False
    if 2 * H + 4 * C + 2 * V + 3 * V3 > n * m:
        return False
    if V3 > empaque(m):
        return False
    s = z3.Solver()
    hq = [z3.Int(f"hq{k}") for k in range(n)]
    cq = [z3.Int(f"cq{k}") for k in range(n)]
    vq = [z3.Int(f"vq{k}") for k in range(n)]
    tq = [z3.Int(f"tq{k}") for k in range(n)]
    for k in range(n):
        s.add(hq[k] >= 0, cq[k] >= 0, vq[k] >= 0, tq[k] >= 0)
        s.add(hq[k] + 2 * cq[k] + 2 * vq[k] + 3 * tq[k] <= m)
        s.add(cq[k] <= C, hq[k] <= H, hq[k] + cq[k] <= n - 1)
    s.add(z3.Sum(hq) == 2 * H, z3.Sum(cq) == 2 * C, z3.Sum(vq) == V, z3.Sum(tq) == V3)
    ht = [z3.Int(f"ht{k}") for k in range(m)]
    ct = [z3.Int(f"ct{k}") for k in range(m)]
    vt = [z3.Int(f"vt{k}") for k in range(m)]
    tt = [z3.Int(f"tt{k}") for k in range(m)]
    for k in range(m):
        s.add(ht[k] >= 0, ct[k] >= 0, vt[k] >= 0, tt[k] >= 0)
        s.add(2 * ht[k] + 2 * ct[k] + vt[k] + tt[k] <= n)
        s.add(vt[k] + ct[k] + 2 * tt[k] <= m - 1)
    s.add(z3.Sum(ht) == H, z3.Sum(ct) == 2 * C, z3.Sum(vt) == 2 * V, z3.Sum(tt) == 3 * V3)
    r = s.check()
    if r == z3.unknown:
        raise RuntimeError('factible: z3 no decidió %s' % ((n, m, H, C, V, V3),))
    return r == z3.sat


def cuenta_de(w, a, H, C, V, V3):
    c = {}
    def add(v, k):
        if k:
            c[v] = c.get(v, 0) + k
    add(w, H + C)
    add(a, V + C + V3)
    add(w + a, C)
    add(2 * a, V3)
    return c


def main():
    w, a = int(sys.argv[1]), int(sys.argv[2])
    nmax, mmax = int(sys.argv[3]), int(sys.argv[4])
    fallas = []
    total = 0
    for n in range(2, nmax + 1):
        for m in range(2, mmax + 1):
            for V3 in range(0, n * (m // 3) + 1):
                for C in range(0, (n // 2) * (m // 2) + 2):
                    for H in range(0, m * (n // 2) + 1):
                        for V in range(0, n * (m // 2) + 1):
                            if H + C + V + V3 == 0:
                                continue
                            if not factible(n, m, H, C, V, V3):
                                continue
                            total += 1
                            cnt = cuenta_de(w, a, H, C, V, V3)
                            filas2a = tuple(3 * b for b in range(min(m // 3, V3)))
                            sinT = (m <= 2) or (m == 3 and V3 >= 1)
                            sinQ = (n <= 2)
                            p, t = n // 2, m // 2
                            uni = tuple(range(1, 2 * (C - p * t) + 1)) if C > p * t else ()
                            D = buscar(n, m, w, a, cnt, filas2a=filas2a, unidades_T=uni, sinT=sinT, sinQ=sinQ, tope=30)
                            if D is None or D == "tope":
                                fallas.append((n, m, H, C, V, V3, str(D)))
                                print("FALLA", n, m, "H", H, "C", C, "V", V, "V3", V3, D, flush=True)
    print("total", total, "fallas", len(fallas))


if __name__ == "__main__":
    signal.alarm(int(sys.argv[5]) if len(sys.argv) > 5 else 1800)
    main()
