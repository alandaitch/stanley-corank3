#!/usr/bin/env python3
"""Búsqueda sobre perfiles de D′: Lema 4 (b), (c), (d) y la conclusión del Teorema 6.

  python3 perfiles.py exhaustivo NMIN NMAX
  python3 perfiles.py local PASOS SEMILLA NMIN NMAX OBJETIVO

Un perfil es (n, K, ms): ms son los m_L = |L| - 1 >= 2 de las secundarias grandes.
D′ y los pisos dependen solo del perfil. Las rectas de dos puntos secundarias son
`unos` = Kκ + C(κ, 2) - Σ C(m + 1, 2). Con J >= 1 vale K >= 3, y Σλ₂ = 2·unos.

Condiciones pedidas (todas valen en un espacio lineal):
- J <= min(K - 2, κ - 1), unos >= 0;
- (1) del informe para 1 <= i <= J y (2) del informe;
- b + 1 >= n (de Bruijn y Erdős) y b >= (K - 1)(J + 1) + 1.
El conjunto es mayor que el de los perfiles realizables. La prueba del Lema 4 solo
usa la mecánica de D′. La del Teorema 6 usa además las dos cotas de b.
"""
import random
import sys
import time
from math import comb
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import nucleo as N          # noqa: E402


def datos_perfil(n, K, ms):
    kappa = n - K
    if not ms or kappa < 1:
        return None
    J = max(ms) - 1
    if J < 1 or J > min(K - 2, kappa - 1):
        return None
    A = K * kappa + comb(kappa, 2)
    unos = A - sum(comb(m + 1, 2) for m in ms)
    if unos < 0:
        return None
    b = len(ms) + unos
    for i in range(1, J + 1):
        R = sum(m - i for m in ms if m > i)
        beta = sum(1 for m in ms if m > i)
        if R - kappa > comb(beta, 2) - i * beta:
            return None
    if b < kappa // 2 + comb(J, 2) + J:
        return None
    if b + 1 < n or b < (K - 1) * (J + 1) + 1:
        return None
    return {"n": n, "K": K, "kappa": kappa, "J": J, "unos": unos, "b": b, "ms": list(ms)}


def margenes(d, rng):
    """Corre D′ y devuelve los márgenes. Lanza Falla si una afirmación no vale."""
    n, K, kappa, J, b = d["n"], d["K"], d["kappa"], d["J"], d["b"]
    c = N.dprima(K, kappa, d["ms"], rng=rng)
    N.controla_cadenas(c)
    rep = N.controla_reparto(c)
    labs = N.etiquetas(c)
    Lam = c.libres_final
    area = sum(Lam)
    if area != b - c.W:
        raise N.Falla("(a)")
    m_b = kappa // 2 + comb(J + 1, 2) - c.W
    if m_b < 0:
        raise N.Falla("(b)")
    m_c = None
    for s in range(1, kappa + 1):
        lad = N.ladrillos(labs, s)
        ell = (n - s) - sum(lad.values())
        cnt = sum(1 for f in Lam if f >= s)
        m = ell - cnt
        if m < 0:
            raise N.Falla("(c)")
        m_c = m if m_c is None else min(m_c, m)
    comps = N.pisos(n, kappa, labs, orden="unidad_primero", rng=rng)
    ts = 0
    for partes in comps:
        if partes[0] == ("U",):
            ts += 1
        else:
            break
    maxL = max(Lam) if Lam else 0
    if Lam and ts < min(maxL, kappa):
        raise N.Falla("(d)")
    out = {"m_b": m_b, "m_c": m_c, "m_r": rep["margen_reserva"], "W": c.W,
           "maxL": maxL, "tstar": ts, "area": area}
    u2 = min(2 * d["unos"] // n, n - 2, kappa - 1)
    out["u2"] = u2
    if u2 >= 2:
        T = kappa // 2 + comb(J + 1, 2) + comb(u2, 2)
        if not b > T:
            raise N.Falla("Teorema 6: b <= T")
        if not area > comb(u2, 2):
            raise N.Falla("Teorema 6: área")
        if maxL < u2 or ts < u2:
            raise N.Falla("Teorema 6: conclusión")
        out["m_6"] = min(maxL, ts) - u2
        out["m_area"] = area - comb(u2, 2) - 1
        out["l1"] = (n - 1) - sum(N.ladrillos(labs, 1).values()) - u2
    return out


def multiconjuntos(maximo, presupuesto, minimo=2):
    """Multiconjuntos no crecientes de valores en [minimo, maximo] con Σ C(m+1, 2) <= presupuesto."""
    def rec(tope, resto, pref):
        yield list(pref)
        for m in range(min(tope, maximo), minimo - 1, -1):
            c = comb(m + 1, 2)
            if c <= resto:
                pref.append(m)
                yield from rec(m, resto - c, pref)
                pref.pop()
    yield from rec(maximo, presupuesto, [])


def exhaustivo(nmin, nmax):
    rng = random.Random(1)
    t0 = time.time()
    tot = validos = con6 = 0
    mins = {}
    for n in range(nmin, nmax + 1):
        cuenta_n = 0
        for K in range(3, n):
            kappa = n - K
            A = K * kappa + comb(kappa, 2)
            for ms in multiconjuntos(min(K - 1, kappa), A):
                if not ms:
                    continue
                tot += 1
                d = datos_perfil(n, K, ms)
                if d is None:
                    continue
                validos += 1
                cuenta_n += 1
                m = margenes(d, rng)
                for k in ("m_b", "m_c", "m_r", "m_6", "m_area", "l1"):
                    if k in m and m[k] is not None:
                        if k not in mins or m[k] < mins[k][0]:
                            mins[k] = (m[k], (n, K, tuple(ms)))
                con6 += "m_6" in m
        print("  n = %d: %d perfiles válidos, %.0f s" % (n, cuenta_n, time.time() - t0), flush=True)
    print("exhaustivo n en [%d, %d]: %d multiconjuntos, %d perfiles válidos, %d con u2 >= 2"
          % (nmin, nmax, tot, validos, con6))
    print("fallas: 0")
    for k in sorted(mins):
        print("  mínimo %-6s = %s" % (k, mins[k]))
    print("tiempo %.0f s" % (time.time() - t0))


def mueve(d, rng, nmin, nmax):
    n, K, ms = d["n"], d["K"], list(d["ms"])
    r = rng.random()
    if r < 0.25 and ms:
        ms.pop(rng.randrange(len(ms)))
    elif r < 0.5:
        ms.append(rng.randint(2, max(2, min(K - 1, n - K))))
    elif r < 0.7 and ms:
        i = rng.randrange(len(ms))
        ms[i] = max(2, ms[i] + rng.choice([-1, 1]))
    elif r < 0.85:
        K = max(3, K + rng.choice([-1, 1]))
    else:
        n = min(nmax, max(nmin, n + rng.choice([-1, 1])))
    ms.sort(reverse=True)
    return datos_perfil(n, K, ms)


def local(pasos, semilla, nmin, nmax, objetivo):
    rng = random.Random(semilla)
    t0 = time.time()
    mejor_global = None
    reinicios = 0
    evaluados = 0
    while evaluados < pasos:
        reinicios += 1
        d = None
        while d is None:
            n = rng.randint(nmin, nmax)
            K = rng.randint(3, n - 2)
            ms = [rng.randint(2, max(2, min(K - 1, n - K))) for _ in range(rng.randint(1, 6))]
            d = datos_perfil(n, K, sorted(ms, reverse=True))
        cur = margenes(d, rng)
        val = cur.get(objetivo, 10 ** 6)
        val = 10 ** 6 if val is None else val
        T = 2.0
        for it in range(400):
            d2 = mueve(d, rng, nmin, nmax)
            if d2 is None:
                continue
            evaluados += 1
            m2 = margenes(d2, rng)
            v2 = m2.get(objetivo, 10 ** 6)
            v2 = 10 ** 6 if v2 is None else v2
            if v2 <= val or rng.random() < pow(2.718, -(v2 - val) / T):
                d, val = d2, v2
                if mejor_global is None or val < mejor_global[0]:
                    mejor_global = (val, (d["n"], d["K"], tuple(d["ms"])))
            T = max(0.05, T * 0.99)
    print("local objetivo=%s pasos=%d semilla=%d n en [%d, %d], reinicios=%d"
          % (objetivo, evaluados, semilla, nmin, nmax, reinicios))
    print("fallas: 0")
    print("  mínimo %s = %s" % (objetivo, mejor_global))
    print("tiempo %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "exhaustivo":
        exhaustivo(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == "local":
        local(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
