"""Controles del Lema 23 (forma numerica) y del Teorema 24 (cadena forzada).

Parte 1. Lema 23 con datos numericos al azar: tablero con huecos arbitrarios y demandas arbitrarias.
  Si valen (N1), (N2), (N3) y (N4), el algoritmo debe terminar.
Parte 2. Teorema 24 en familias: si valen (R1), (R2), (R3), D' termina en el resto,
  las cadenas cumplen las propiedades y valen (D) y (E) para la torre mixta de umbral q + 1.
  En espacios chicos arma el ideal y lo verifica contra h.
Uso: python3 control_forzada.py semilla cantidad
"""
import sys
from collections import Counter
from math import comb
from random import Random

import rayos as R
import grandes as G
import mixto as M
import forzada as F
import hueco


def lema23(rng):
    """Una instancia numerica al azar. Devuelve (hipotesis, termina)."""
    k = rng.randint(3, 40)
    J = rng.randint(1, min(8, k - 1))
    hmax = max(0, k - J - 1)
    h = rng.randint(0, min(hmax, 10))
    r = rng.randint(1, 12)
    Z = set(rng.sample(range(1, k), h)) if h else set()
    filas = [k] * r + [s for s in range(1, k) if s not in Z]
    # demandas estrictamente decrecientes
    betas = sorted((rng.randint(1, 30) for _ in range(J)), reverse=True)
    if rng.random() < 0.5:
        rng.shuffle(betas)
    nu = [0] * (J + 2)
    for i in range(J, 0, -1):
        nu[i] = nu[i + 1] + betas[i - 1]
    dem = nu[1:J + 1]
    area = sum(filas)
    e = area - (2 * dem[0] + sum(dem[1:]))
    orden = sorted(filas, reverse=True)
    N1 = k >= h + J + 1
    N2 = len(orden) >= J + 1 and all(orden[j] >= k - j for j in range(J + 1))
    N3 = True
    for i in range(2, J + 1):
        bprev = dem[i - 2] - dem[i - 1]
        if not any(dem[i - 1] - k <= comb(v, 2) - i * v for v in range(1, bprev + 1)):
            N3 = False
    N4 = e >= k // 2 + comb(J, 2) + J * (h + 1)
    res = R.cadenas(filas, k, dem)
    return (N1 and N2 and N3 and N4), res is not None


if __name__ == "__main__":
    semilla, cantidad = int(sys.argv[1]), int(sys.argv[2])
    rng = Random(semilla)
    c = Counter()
    for _ in range(cantidad):
        hip, ok = lema23(rng)
        if hip:
            assert ok, "CONTRAEJEMPLO al Lema 23"
        c[(hip, ok)] += 1
    print("Lema 23, instancias al azar: %d | con hipotesis: %d, termina en todas | sin hipotesis: termina %d, falla %d" % (
        cantidad, c[(True, True)], c[(False, True)], c[(False, False)]), flush=True)

    perfiles = {}
    for g in (5, 7, 11, 13, 17, 19, 23):
        for cc in range(2, g - 1):
            m, rectas = hueco.construir(g, cc)
            perfiles[(g, cc, None)] = (m, rectas)
        for c2 in (3, 4, 5):
            for c1 in range(c2, g - 1 - c2):
                m, rectas = hueco.construir_doble(g, c1, c2=c2)
                perfiles[(g, c1, c2)] = (m, rectas)
    c = Counter()
    for clave, (m, rectas) in sorted(perfiles.items(), key=lambda x: str(x[0])):
        rayos = [len(L) - 1 for L in rectas if 0 in L]
        exts = [len(L) for L in rectas if 0 not in L]
        if max(rayos) < max(exts):
            continue
        for q in range(1, max(exts) - 2):
            hip = F.hipotesis(rayos, exts, q)
            res = F.construir(rayos, exts, q)
            if hip:
                assert res is not None, ("Teorema 24: D' no termina", clave, q)
                chs, K, k, T = res
                ch = chs[0]
                lam = [(1 + sum(1 for lab in ch if lab >= s)) if ch[0] >= s else 1 for s in range(1, k + 1)]
                js = M.torre_mixta(T, (), q + 1)
                assert M.condiciones(js, lam, k), ("Teorema 24: fallan (D) o (E)", clave, q)
                c["con hipotesis"] += 1
                if m <= 55 and q <= 2:
                    assert F.probar(rectas, m, 0, q) is True
                    c["ideales verificados (a = 1, 2)"] += 2
            else:
                c["sin hipotesis, termina" if res is not None else "sin hipotesis, no termina"] += 1
    print("Teorema 24, familia construida: %s" % dict(sorted(c.items())), flush=True)
