"""Revisión propia de la afirmación 3: diez clases con pesos 1 o 2, cualquier geometría.

1. Recorre las 5.249 geometrías de diez puntos (geometrias_10.txt) y los 1.024 vectores de pesos.
   El h-vector sólo depende de W y de las masas de rectas >= 3 (lo comprobamos por definición
   en una muestra). Agrupa por esa clave.
2. Clasifica cada clave según las reducciones del documento y comprueba que las restantes
   tengan certificado con el mismo histograma.
3. Verifica todos los ideales certificados: cierre, pureza y coeficientes por la fórmula y por
   definición sobre una geometría real con ese histograma (cuando existe).
4. Para cada clave realizada busca un ideal propio (pila) o usa el certificado. Reporta huecos.
Uso: python3 rev_diez_binario.py
"""
import gzip
import random
import time
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

import numpy as np

from nucleo import completar, h_por_definicion, construir_pila, verificar_ideal
from busqueda import buscar_pila, ideal_de_monomios

AQUI = Path(__file__).parent
RAIZ = AQUI.parents[2] / "continuacion-ponderada" / "raiz"


def T(j):
    return comb(j + 2, 2) if j >= 0 else 0


def h_formula(W, masas):
    """Coeficientes 0..W-3 a partir de las masas de rectas (todas, incluida la principal)."""
    return [T(j) - sum(T(j - W + s) for s in masas if s >= 3) for j in range(W - 2)]


def leer_certs():
    certs = {}
    for k in range(5, 10):
        with gzip.open(RAIZ / f"diez_binario_{k}_cert.dat.gz", "rt") as f:
            for s in f:
                cab, mons = s.split("|")
                t = cab.split()
                assert t[0] == "ok"
                v = list(map(int, t[1:]))
                certs.setdefault(("bin", k), []).append((v, [tuple(map(int, m.split(","))) for m in mons.split()]))
    with open(RAIZ / "diez_cuatro_todos_ideales.dat") as f:
        for s in f:
            cab, mons = s.split("|")
            t = cab.split()
            assert t[0] == "ok"
            v = list(map(int, t[1:]))
            certs.setdefault(("cuatro", 4), []).append((v, [tuple(map(int, m.split(","))) for m in mons.split()]))
    return certs


def clave_cert(v):
    """Registro: largo, W-K, K, 0, 0, n_3..n_M  ->  (W, masas >= 3 ordenadas)."""
    L, WK, K = v[0], v[1], v[2]
    resto = v[3:]
    assert resto[0] == 0 and resto[1] == 0 and len(resto) == L + 2
    hist = resto[2:]
    masas = [K]
    for i, c in enumerate(hist):
        masas += [3 + i] * c
    W = WK + K
    return (W, tuple(sorted(masas, reverse=True)))


def main():
    t0 = time.time()
    rng = random.Random(3)
    geos = [[tuple(int(c) for c in t) for t in s.split()] for s in open(AQUI / "geometrias_10.txt")]
    print("geometrías de diez puntos:", len(geos))
    # pesos: bit i -> clase i doble
    Wmat = np.array([[1 + ((m >> i) & 1) for i in range(10)] for m in range(1024)], dtype=np.int16)
    claves = {}
    caso = Counter()
    pendientes = set()
    for gi, g in enumerate(geos):
        rs = completar(10, g)
        inc = np.zeros((len(rs), 10), dtype=np.int16)
        for r, l in enumerate(rs):
            for p in l:
                inc[r, p] = 1
        masas = Wmat @ inc.T  # 1024 x lineas
        largo = inc.sum(axis=1)
        hmax = int(largo.max())
        for m in range(1024):
            ms = masas[m]
            W = int(Wmat[m].sum())
            mm = tuple(sorted((int(x) for x in ms if x >= 3), reverse=True))
            key = (W, mm)
            d = W - 10
            K = mm[0] if mm else 2
            seg = mm[1] if len(mm) > 1 else 2
            if d <= 3:
                c = "<=3 dobles"
            elif d == 10:
                c = "dilatación"
            elif hmax >= 5:
                c = "recta >=5"
            elif K <= 6:
                c = "masa <=6"
            elif d == 4 and seg <= 5:
                c = "4 dobles, segunda <=5"
            else:
                c = "restante"
                pendientes.add(key)
            caso[c] += 1
            if key not in claves:
                claves[key] = (gi, m, c)
    print("pares (geometría, pesos):", sum(caso.values()), dict(caso))
    print("claves distintas:", len(claves), "claves restantes:", len(pendientes), "tiempo", round(time.time() - t0, 1), flush=True)
    # 0. la clave determina el h-vector: muestra por definición
    malos = 0
    muestra = rng.sample(list(claves.items()), min(400, len(claves)))
    for (W, mm), (gi, m, c) in muestra:
        w = [1 + ((m >> i) & 1) for i in range(10)]
        h = h_por_definicion(10, completar(10, geos[gi]), w)
        if h != h_formula(W, mm):
            malos += 1
    # y la misma clave en otra geometría al azar con igual clave
    print("fórmula vs definición en", len(muestra), "claves: diferencias", malos, flush=True)
    # 1. certificados
    certs = leer_certs()
    cert_por_clave = {}
    total = 0
    mal = 0
    for (tipo, k), lst in certs.items():
        for v, mons in lst:
            total += 1
            W, mm = clave_cert(v)
            if tipo == "bin":
                assert W == 10 + k, (tipo, k, v[:3])
            D = W - 3
            assert all(sum(x) == D for x in mons), "monomio de grado distinto"
            a = ideal_de_monomios(mons, (D + 2, D + 2, D + 2))
            ok, mot = verificar_ideal(a, h_formula(W, mm))
            if not ok:
                mal += 1
                print("CERT MAL", tipo, k, v, mot)
            cert_por_clave.setdefault((W, mm), (tipo, k, v, mons, ok))
    print("certificados:", total, "incorrectos:", mal, "claves distintas certificadas:", len(cert_por_clave), flush=True)
    faltan = [k for k in pendientes if k not in cert_por_clave]
    print("claves restantes sin certificado:", len(faltan))
    for k in faltan[:20]:
        print("   FALTA", k, claves[k])
    # certificados con geometría real: verificar contra definición
    reales = 0
    for key, (tipo, k, v, mons, ok) in cert_por_clave.items():
        if key in claves:
            gi, m, c = claves[key]
            w = [1 + ((m >> i) & 1) for i in range(10)]
            h = h_por_definicion(10, completar(10, geos[gi]), w)
            D = key[0] - 3
            a = ideal_de_monomios(mons, (D + 2, D + 2, D + 2))
            ok2, mot = verificar_ideal(a, h)
            reales += 1
            if not ok2:
                print("CERT NO COINCIDE CON DEFINICIÓN", key, mot)
    print("certificados comparados con h por definición en geometría real:", reales, flush=True)
    # 2. cobertura propia de todas las claves realizadas
    res = Counter()
    huecos = []
    for key, (gi, m, c) in claves.items():
        w = [1 + ((m >> i) & 1) for i in range(10)]
        rs = completar(10, geos[gi])
        r = buscar_pila(10, rs, w, tiempo=20)
        if r is not None and r != "tiempo":
            sem, filas = r
            a = construir_pila(w, sem, filas)
            ok, mot = verificar_ideal(a, h_formula(*key))
            if ok:
                res["pila propia"] += 1
                continue
            print("PILA PROPIA MAL", key, mot)
        if key in cert_por_clave and cert_por_clave[key][4]:
            res["sólo certificado"] += 1
            continue
        res["sin ideal"] += 1
        huecos.append((key, c, r))
    print("cobertura propia de claves:", dict(res), "tiempo", round(time.time() - t0, 1))
    for hq in huecos[:50]:
        print("   HUECO", hq)
    por_caso = Counter(c for _, c, _ in huecos)
    print("huecos por caso del documento:", dict(por_caso))


if __name__ == "__main__":
    main()
