"""Traza ronda por ronda del Algoritmo D original (misma logica que run_original_D)."""
from bisect import bisect_left


def traza_D(k, r, holes, nu_init, imprimir=True):
    h_set = set(holes)
    free = sorted([k] * r + [l for l in range(1, k) if l not in h_set])
    nu = list(nu_init)
    J = len(nu) - 1
    p = J
    t = 0
    W = 0
    log = []
    while p >= 1:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            break
        t += 1
        if len(free) <= p:
            log.append(("FALLA_FILAS", t, p, list(free)))
            if imprimir:
                print(f"  ronda {t}: FALLA (p={p}, filas libres={free})")
            return False, log, W
        for i in range(2, p + 1):
            if nu[i - 1] <= nu[i]:
                if imprimir:
                    print(f"  ronda {t}: FALLA DESCENSO i={i} nu={nu[:p+1]}")
                return False, log, W
        f = [free[-(i + 1)] for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= f[q + 1]:
            q += 1
        pagos = []
        Wr = 0
        if q >= 1:
            Wr = f[0] - f[1]
            for i in range(1, q + 1):
                pagos.append(f[i])
                nu[i] -= f[i]
            del free[len(free) - (q + 1):]
        salidas = []
        Ws = 0
        for i in range(q + 1, p + 1):
            v = nu[i]
            filas = []
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, v)
                if pos >= len(free):
                    if imprimir:
                        print(f"  ronda {t}: FALLA SALIDA i={i} v={v}")
                    return False, log, W
                w = free[pos]
                del free[pos]
                Ws += w - v
                filas.append(w)
            salidas.append((i, v, filas))
            nu[i] = 0
        W += Wr + Ws
        nk = sum(1 for x in free if x == k)
        log.append(dict(t=t, p=p, f=f, q=q, pagos=pagos, salidas=salidas, Wr=Wr, Ws=Ws, nu=list(nu[:q + 1]),
                        libres=len(free), libres_k=nk))
        if imprimir:
            menores = [x for x in free if x < k]
            print(f"  ronda {t}: p={p} f={f[:8]}{'...' if len(f) > 8 else ''} q={q} Wreg={Wr} Wsal={Ws} "
                  f"salidas={salidas} nu_rest={nu[1:q+1][:8]} libres={len(free)} (k:{nk}, <k: {menores[-12:]})")
        p = q
    return True, log, W
