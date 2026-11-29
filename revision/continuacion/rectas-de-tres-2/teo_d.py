"""Reproducción parcial del Teorema D con un programa propio.

Catálogo propio: sistemas parciales de ternas (rectas de 3 puntos) sobre n puntos, salvo isomorfismo.
Anidamiento por dominancia: conteos |X ∩ Top_r| sobre máscaras de bits de rangos.
Para cada orden de rangos y cada variante (tercero, A, B) busca una pila anidada por dominancia.
Uso:
  python3 teo_d.py catalogo 8          # cuenta el catálogo de 5 a 8 puntos
  python3 teo_d.py cat 5 7             # Teorema D en el catálogo de 5 a 7 puntos, todos los órdenes
  python3 teo_d.py cat 8 8 parte partes  # catálogo de 8 puntos, en partes
  python3 teo_d.py fano                # Fano, 5.040 órdenes
  python3 teo_d.py ag23 parte partes   # AG(2,3), todos los 9! órdenes, en partes
  python3 teo_d.py ag23rep             # AG(2,3), un representante por órbita de AGL(2,3)
"""
import itertools
import json
import os
import sys
import time

from geo2 import Geo

AQUI = os.path.dirname(os.path.abspath(__file__))


# ---------- catálogo ----------

def canon(n, ternas):
    """Forma canónica: mínimo lexicográfico de las ternas relabeladas.
    Solo prueba permutaciones que ordenan los puntos por grado no creciente."""
    grado = [0] * n
    for t in ternas:
        for x in t:
            grado[x] += 1
    clases = {}
    for x in range(n):
        clases.setdefault(grado[x], []).append(x)
    grupos = [clases[g] for g in sorted(clases, reverse=True)]
    mejor = None
    for partes in itertools.product(*[itertools.permutations(g) for g in grupos]):
        seq = [x for p in partes for x in p]
        nuevo = {x: i for i, x in enumerate(seq)}
        f = tuple(sorted(tuple(sorted(nuevo[x] for x in t)) for t in ternas))
        if mejor is None or f < mejor:
            mejor = f
    return mejor


def catalogo(n):
    """Todas las clases de sistemas parciales de ternas sobre n puntos."""
    todas = list(itertools.combinations(range(n), 3))
    nivel = {canon(n, [])}
    out = set(nivel)
    while nivel:
        sig = set()
        for c in nivel:
            usados = {p for t in c for p in itertools.combinations(t, 2)}
            for t in todas:
                if t in c:
                    continue
                if any(p in usados for p in itertools.combinations(t, 2)):
                    continue
                f = canon(n, list(c) + [t])
                if f not in out:
                    sig.add(f)
                    out.add(f)
        nivel = sig
    return sorted(out, key=lambda c: (len(c), c))


# ---------- dominancia ----------

class Dom:
    """Geometría con un orden de rangos. rango[x]: 0 es el más pesado."""

    def __init__(self, geo, rango):
        self.geo = geo
        self.m = geo.m
        self.rango = rango
        self.bit = [1 << rango[x] for x in range(self.m)]
        self.top = [(1 << r) - 1 for r in range(self.m + 1)]

    def mask(self, X):
        v = 0
        for x in X:
            v |= self.bit[x]
        return v

    def domina(self, mx, my):
        """X domina a Y: |X ∩ Top_r| >= |Y ∩ Top_r| para todo r."""
        for t in self.top[1:]:
            if bin(mx & t).count("1") < bin(my & t).count("1"):
                return False
        return True

    def orden(self, p1):
        Q = set(range(self.m)) - {p1}
        o = [p1]
        while not self.geo.colineal(Q):
            c = min(Q, key=lambda x: self.rango[x])
            o.append(c)
            Q.discard(c)
        return o

    def primer(self, variante):
        r = sorted(range(self.m), key=lambda x: self.rango[x])
        z = self.geo.tercero.get((r[0], r[1]))
        if z is not None:
            return z, "tercero"
        return (r[0], "A") if variante == "A" else (r[1], "B")

    def pila(self, orden):
        """True si hay una pila de órdenes de bloques anidada por dominancia."""
        geo = self.geo
        Q = set(range(self.m))
        P = []
        for c in orden:
            P.append(geo.bloques(c, Q))
            Q.discard(c)
        k = len(P)
        vivos = set(itertools.permutations(range(len(P[k - 1]))))
        for s in range(k - 2, -1, -1):
            q = orden[s + 1]
            mq = self.bit[q]
            binf = P[s]
            bsup = P[s + 1]
            msup = [self.mask(b) for b in bsup]
            tsup = [len(b) for b in bsup]
            nuevo = set()
            for oi in itertools.permutations(range(len(binf))):
                pref = {}
                acc, tam = 0, 0
                for i in oi[:-1]:
                    acc |= self.mask(binf[i])
                    tam += len(binf[i])
                    pref[tam] = acc
                # DFS sobre el orden superior
                ok = False
                pila = [(0, 0, ())]
                e = len(bsup)
                while pila and not ok:
                    acc, tam, pr = pila.pop()
                    if len(pr) == e:
                        if pr in vivos:
                            ok = True
                        continue
                    for j in range(e):
                        if j in pr:
                            continue
                        nacc = acc | msup[j]
                        ntam = tam + tsup[j]
                        if len(pr) + 1 < e and not self.corte_ok(nacc, ntam, pref, mq):
                            continue
                        pila.append((nacc, ntam, pr + (j,)))
                if ok:
                    nuevo.add(oi)
            vivos = nuevo
            if not vivos:
                return False
        return bool(vivos)

    def corte_ok(self, mS, l, pref, mq):
        if l in pref and l + 1 in pref:
            return True
        if l in pref and self.domina(pref[l], mS):
            return True
        if l + 1 in pref and self.domina(mS | mq, pref[l + 1]):
            return True
        return False


def evaluar(geo, rango, cuenta):
    d = Dom(geo, rango)
    p1, tipo = d.primer("A")
    if tipo == "tercero":
        ok = d.pila(d.orden(p1))
        cuenta["tercero"][0 if ok else 1] += 1
        return ok
    okA = d.pila(d.orden(p1))
    p1b, _ = d.primer("B")
    okB = d.pila(d.orden(p1b))
    cuenta["A"][0 if okA else 1] += 1
    cuenta["B"][0 if okB else 1] += 1
    if not okA and not okB:
        cuenta["ninguna"] += 1
    return okA or okB


def nueva_cuenta():
    return {"tercero": [0, 0], "A": [0, 0], "B": [0, 0], "ninguna": 0, "ordenes": 0, "fallas": []}


def correr(geos, partes=(0, 1)):
    parte, npart = partes
    c = nueva_cuenta()
    idx = 0
    for n, ternas in geos:
        geo = Geo(n, ternas)
        for perm in itertools.permutations(range(n)):
            idx += 1
            if idx % npart != parte:
                continue
            rango = list(perm)
            c["ordenes"] += 1
            if not evaluar(geo, rango, c) and len(c["fallas"]) < 20:
                c["fallas"].append({"n": n, "ternas": ternas, "rango": rango})
    return c


FANO = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]


def ag23():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    rectas = set()
    for p, q in itertools.combinations(pts, 2):
        r = ((2 * p[0] - q[0]) % 3, (2 * p[1] - q[1]) % 3)  # p + (p - q)
        rectas.add(tuple(sorted((idx[p], idx[q], idx[r]))))
    return sorted(rectas), pts


def main():
    modo = sys.argv[1]
    t0 = time.time()
    if modo == "catalogo":
        out = {}
        for n in range(3, int(sys.argv[2]) + 1):
            cat = catalogo(n)
            out[n] = len(cat)
            print("n", n, "clases", len(cat), "%.1fs" % (time.time() - t0), flush=True)
            json.dump([list(map(list, c)) for c in cat], open(os.path.join(AQUI, "catalogo_%d.json" % n), "w"))
        res = out
    elif modo == "cat":
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        geos = []
        for n in range(lo, hi + 1):
            for c in json.load(open(os.path.join(AQUI, "catalogo_%d.json" % n))):
                geos.append((n, [tuple(t) for t in c]))
        partes = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
        res = correr(geos, partes)
        res["geometrias"] = len(geos)
    elif modo == "fano":
        res = correr([(7, FANO)])
    elif modo == "ag23":
        rectas, _ = ag23()
        res = correr([(9, rectas)], (int(sys.argv[2]), int(sys.argv[3])))
    elif modo == "ag23rep":
        # AGL(2,3) es simplemente transitivo sobre ternas ordenadas no colineales.
        # Representantes: rango 0 en el punto 0, rango 1 en el punto 1,
        # y el primer punto fuera de la recta {0,1,2} en el orden de rangos es el punto 3.
        rectas, pts = ag23()
        geo = Geo(9, rectas)
        recta01 = {0, 1, geo.tercero[(0, 1)]}
        c = nueva_cuenta()
        for resto in itertools.permutations(range(2, 9)):
            seq = [0, 1] + list(resto)
            fuera = next(x for x in seq if x not in recta01)
            if fuera != 3:
                continue
            rango = [0] * 9
            for r, x in enumerate(seq):
                rango[x] = r
            c["ordenes"] += 1
            if not evaluar(geo, rango, c) and len(c["fallas"]) < 20:
                c["fallas"].append({"rango": rango})
        res = c
    res_seg = time.time() - t0
    print(modo, sys.argv[2:], res if modo == "catalogo" else {k: v for k, v in res.items() if k != "fallas"},
          "fallas listadas", len(res.get("fallas", [])) if isinstance(res, dict) and "fallas" in res else "-",
          "%.1fs" % res_seg, flush=True)
    nombre = "teo_d_%s_%s.json" % (modo, "_".join(sys.argv[2:]) or "0")
    json.dump(res, open(os.path.join(AQUI, nombre), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
