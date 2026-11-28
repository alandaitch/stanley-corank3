"""Lectura propia de los catálogos de pilas (formato G/S/T/P/X) y chequeo de conos con numpy."""
import gzip
from itertools import permutations
import numpy as np


def leer(ruta):
    geos = []
    with gzip.open(ruta, "rt") as f:
        for s in f:
            s = s.strip()
            if not s:
                continue
            if s[0] == "G":
                t = s.split()
                geos.append({"cat": t[1], "idx": int(t[2]), "largas": [int(x) for x in t[3:]], "pilas": []})
                continue
            tipo = s[0]
            cuerpo = s[1:]
            lateral = None
            if "|" in cuerpo:
                cuerpo, lat = cuerpo.split("|")
                lateral = [int(x) for x in lat.split()]
            partes = cuerpo.split("/")
            semilla = int(partes[0])
            filas = []
            for p in partes[1:]:
                v = [int(x) for x in p.split()]
                filas.append((v[0], v[1:]))
            geos[-1]["pilas"].append({"tipo": tipo, "semilla": semilla, "filas": filas, "lateral": lateral})
    return geos


def rectas_de(largas, n):
    """Todas las rectas como máscaras (agrega pares)."""
    rs = list(largas)
    for i in range(n):
        for j in range(i):
            b = (1 << i) | (1 << j)
            k = sum(1 for l in rs if l & b == b)
            assert k <= 1, "par en dos rectas"
            if k == 0:
                rs.append(b)
    return rs


def grupos(rs, usados, q):
    return {l & usados for l in rs if (l >> q) & 1 and l & usados}


def validar_estructura(pila, rs, n):
    """Comprueba con las rectas que cada fila lista exactamente los cortes de su contracción.

    Devuelve lista de (centro, cortes, conjunto_previo) y ventanas (lo, hi, candidatos).
    """
    usados = pila["semilla"]
    assert bin(usados).count("1") >= 2
    assert any(l & usados == usados for l in rs), "semilla no colineal"
    datos = []
    for p, cortes in pila["filas"]:
        assert not (usados >> p) & 1
        gs = grupos(rs, usados, p)
        assert len(gs) >= 2
        acc = 0
        for c in cortes + [usados]:
            assert c & acc == acc and c != acc
            d = c ^ acc
            assert d in gs, "grupo inexistente"
            gs.discard(d)
            acc = c
        assert not gs, "faltan grupos"
        datos.append((p, cortes, usados))
        usados |= 1 << p
    ventanas = []
    for k in range(1, len(datos)):
        pprev, cprev, _ = datos[k - 1]
        for c in cprev:
            ventanas.append((c, c | (1 << pprev), datos[k][1]))
    return datos, usados, ventanas


class Conos:
    """Conos de órdenes totales de n pesos que extienden 0 > 1 > ... > m-1 (exteriores)."""

    def __init__(self, n, m):
        self.n = n
        ords = []
        for perm in permutations(range(n)):
            # perm = lista de elementos de mayor a menor peso
            ext = [e for e in perm if e < m]
            if ext == list(range(m)):
                ords.append(perm)
        self.ords = ords
        K = len(ords)
        # pref[m][k][r] = |mask ∩ primeros r+1 del orden k|
        pos = np.zeros((K, n), dtype=np.int16)
        for k, perm in enumerate(ords):
            for r, e in enumerate(perm):
                pos[k, e] = r
        self.pos = pos
        self.ind = [(pos[:, e][:, None] <= np.arange(n)[None, :]).astype(np.int8) for e in range(n)]
        self.prefc = {}
        self.cache = {}

    def pref(self, msk):
        if msk not in self.prefc:
            t = np.zeros((len(self.ords), self.n), dtype=np.int8)
            for e in range(self.n):
                if (msk >> e) & 1:
                    t += self.ind[e]
            self.prefc[msk] = t
        return self.prefc[msk]

    def le(self, a, b):
        k = (a, b)
        if k not in self.cache:
            self.cache[k] = (self.pref(a) <= self.pref(b)).all(axis=1)
        return self.cache[k]

    def ventanas_ok(self, ventanas):
        ok = np.ones(len(self.ords), dtype=bool)
        for lo, hi, cand in ventanas:
            v = np.zeros(len(self.ords), dtype=bool)
            for c in cand:
                v |= self.le(lo, c) & self.le(c, hi)
            ok &= v
        return ok


def generadores_parcial(n, m):
    """Generadores del cono parcial: prefijos exteriores e indicadores individuales del resto."""
    gens = [(1 << (g + 1)) - 1 for g in range(m)] + [1 << g for g in range(m, n)]
    return gens


def le_parcial(a, b, gens):
    return all(bin(a & g).count("1") <= bin(b & g).count("1") for g in gens)
