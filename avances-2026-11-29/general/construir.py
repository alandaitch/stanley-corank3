"""Pilas tropicales: construir un certificado agregando elementos de a uno.

Estado: pesos actuales (cero = punto ausente) y el conjunto T de maximos.
Paso: agregar un elemento al punto p.
  Se elige una firma monotona en T; cada maximo sube una unidad en su sector.
  Si p es nuevo, se agregan caras nuevas de grado maximo.
  El resultado debe tener la funcion de Hilbert de la matroide ampliada.
Base: tres puntos no colineales con peso uno; T = {(0,0,0)}.
Una pila real es el caso en que cada paso usa un solo sector (y un orden por clases).
"""
import itertools
import random
import sys
import geom_local  # noqa: F401
import geom
from pelar import clausura
from tropical import hilb
from camino import Camino, num_union, num_objetivo

_cache_h = {}


def sub_geo(m, big, pesos):
    """Geometria sobre los puntos de peso positivo."""
    idx = [i for i in range(m) if pesos[i] > 0]
    mapa = {v: k for k, v in enumerate(idx)}
    b2 = []
    for L in big:
        L2 = tuple(mapa[i] for i in L if i in mapa)
        if len(L2) >= 3:
            b2.append(L2)
    return geom.Geo(len(idx), b2, [pesos[i] for i in idx])


def h_de(m, big, pesos):
    k = (m, tuple(big), tuple(pesos))
    if k not in _cache_h:
        g = sub_geo(m, big, pesos)
        if g.m < 3 or g.collinear((1 << g.m) - 1):
            _cache_h[k] = None
        else:
            _cache_h[k] = geom.hvec_recursivo(g)
    return _cache_h[k]


class Constructor:
    def __init__(self, m, big, limite=20000, rng=None, solo_eje=False, estricto=True):
        self.m, self.big = m, big
        self.estricto = estricto
        self.limite = limite
        self.nodos = 0
        self.rng = rng
        self.solo_eje = solo_eje
        self.cam = Camino(m, big)
        self.muertos = set()

    def pasos(self, pesos, T, p):
        """Todos los T' que certifican pesos + e_p por un paso monotono."""
        p2 = list(pesos)
        p2[p] += 1
        h = h_de(self.m, self.big, p2)
        d = len(h) - 1
        T = sorted(T)
        firmas = self.cam.firmas_monotonas(T)
        if self.solo_eje:
            firmas = [f for f in firmas if len(set(f)) == 1]
        nuevas = h[d] - len(T)
        res = []
        vistos = set()
        tops = None
        for f in firmas:
            T1 = []
            for t, i in zip(T, f):
                q = list(t)
                q[i] += 1
                T1.append(tuple(q))
            G1 = clausura(T1)
            c1 = (hilb(G1) + [0] * (d + 1))[:d + 1]
            if any(c1[j] > h[j] for j in range(d + 1)):
                continue
            if nuevas == 0:
                if c1 == h:
                    k = frozenset(T1)
                    if k not in vistos:
                        vistos.add(k)
                        res.append(tuple(sorted(T1)))
                continue
            if tops is None:
                tops = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
            cand = [t for t in tops if t not in G1]
            if self.estricto:
                # una cara nueva vive en la recta tropical: t' - e_i no cae en el cono
                # del sector i de ningun maximo viejo con firma i
                def en_recta(tp):
                    for t, i in zip(T, f):
                        if tp[i] >= 1 and tp[i] - 1 >= t[i] and all(tp[j] <= t[j] for j in range(3) if j != i):
                            return False
                    return True
                cand = [t for t in cand if en_recta(t)]
            S = set(G1)
            cuenta = c1[:]
            eleg = []

            def rec(i0, faltan):
                if faltan == 0:
                    if cuenta == h:
                        k = frozenset(T1 + eleg)
                        if k not in vistos:
                            vistos.add(k)
                            res.append(tuple(sorted(T1 + eleg)))
                    return
                for i in range(i0, len(cand) - faltan + 1):
                    a, b, c = cand[i]
                    nv = [(x, y, z) for x in range(a + 1) for y in range(b + 1) for z in range(c + 1)
                          if (x, y, z) not in S]
                    for mm in nv:
                        cuenta[sum(mm)] += 1
                    if all(cuenta[j] <= h[j] for j in range(d + 1)):
                        S.update(nv)
                        eleg.append(cand[i])
                        rec(i + 1, faltan - 1)
                        eleg.pop()
                        S.difference_update(nv)
                    for mm in nv:
                        cuenta[sum(mm)] -= 1

            rec(0, nuevas)
        return res

    def construir(self, palabra):
        """palabra: lista de puntos; los tres primeros forman una base. Devuelve T final o None."""
        pesos = [0] * self.m
        for p in palabra[:3]:
            pesos[p] += 1
        assert h_de(self.m, self.big, pesos) is not None, "la palabra debe empezar con una base"
        return self._rec(pesos, ((0, 0, 0),), palabra, 3)

    def _rec(self, pesos, T, palabra, i):
        self.nodos += 1
        if self.nodos > self.limite:
            return None
        if i == len(palabra):
            return T
        clave = (tuple(pesos), frozenset(T), i)
        if clave in self.muertos:
            return None
        p = palabra[i]
        ops = self.pasos(pesos, T, p)
        if self.rng:
            self.rng.shuffle(ops)
        p2 = list(pesos)
        p2[p] += 1
        for T2 in ops:
            r = self._rec(p2, T2, palabra, i + 1)
            if r is not None:
                return r
            if self.nodos > self.limite:
                return None
        self.muertos.add(clave)
        return None


def palabras_validas(m, big, a, rng, cuantas):
    """Palabras al azar: ordenes de los elementos que empiezan con una base."""
    elems = [p for p in range(m) for _ in range(a[p])]
    out = []
    intentos = 0
    while len(out) < cuantas and intentos < 100 * cuantas:
        intentos += 1
        w = elems[:]
        rng.shuffle(w)
        pes = [0] * m
        for p in w[:3]:
            pes[p] += 1
        if len(set(w[:3])) == 3 and h_de(m, big, pes) is not None:
            out.append(w)
    return out


if __name__ == "__main__":
    rng = random.Random(11)
    m = int(sys.argv[1])
    tope = int(sys.argv[2])
    reps = int(sys.argv[3])
    cat = geom.catalogo(m)
    tot = fall = dud = fall_eje = 0
    for _ in range(reps):
        big = rng.choice(cat)
        a = [rng.randint(1, tope) for _ in range(m)]
        for w in palabras_validas(m, big, a, rng, 3):
            tot += 1
            c = Constructor(m, big, limite=3000, rng=random.Random(1))
            T = c.construir(w)
            if T is None:
                if c.nodos > c.limite:
                    dud += 1
                else:
                    fall += 1
                    print("FALLA orden prescrito", big, a, w, flush=True)
            else:
                g = geom.Geo(m, big, a)
                assert hilb(clausura(T)) == geom.hvec_recursivo(g)
            c2 = Constructor(m, big, limite=3000, solo_eje=True)
            if c2.construir(w) is None and c2.nodos <= c2.limite:
                fall_eje += 1
    print("m", m, "tope", tope, "palabras", tot, "sin pila tropical", fall, "indecisas", dud,
          "sin pila de ejes (misma palabra)", fall_eje, flush=True)
