"""Buscador exacto de paredes (forma general, uno o dos lados) para una torre dada.

Problema. Torre j_1..j_k dada. Capacidades H_s = W - s - j_s.
Cada piso tiene pared izquierda (masa x_s) y pared derecha (masa rho_s), con x_s + rho_s = H_s.
Regla de pared: cada suma parcial nueva (incluido el total) es una suma parcial anterior o esa menos uno.
Conteo: las partes de tamano mu >= 2 de todas las paredes suman b_mu = #{exteriores de tamano > mu}.
El buscador recorre todas las composiciones. Sirve para espacios chicos.
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)


class Limite(Exception):
    pass


def buscar_pared(gL, js, ext, lados=1, limite=2000000):
    """Devuelve la lista de pisos (izq, der) o None. Lanza Limite si agota los nodos."""
    k = len(js)
    W = gL + k
    H = [W - s - js[s - 1] for s in range(1, k + 1)]
    if any(H[i] < H[i + 1] for i in range(k - 1)) or H[-1] < 1:
        return None
    top = max(ext) if ext else 2
    b = [0] * (top + 2)
    for mu in range(2, top + 1):
        b[mu] = sum(1 for l in ext if l > mu)
    b = tuple(b)
    nodos = [0]

    def comps_desde(permitidos, total):
        """Composiciones de `total` con sumas parciales dentro de `permitidos` (None = libres)."""
        if total == 0:
            yield ()
            return
        if permitidos is not None and total not in permitidos:
            return
        cand = list(range(1, total)) if permitidos is None else sorted(c for c in permitidos if 1 <= c < total)

        def rec(i, last, cur):
            yield tuple(cur) + (total,)
            for jx in range(i, len(cand)):
                cur.append(cand[jx])
                yield from rec(jx + 1, cand[jx], cur)
                cur.pop()
        yield from rec(0, 0, [])

    def partes(cuts):
        out = []
        last = 0
        for c in cuts:
            out.append(c - last)
            last = c
        return out

    def sumar(usados, ps):
        u = list(usados)
        for w in ps:
            if w >= 2:
                if w >= len(u) or u[w] >= b[w]:
                    return None
                u[w] += 1
        return tuple(u)

    def permitidos_de(cuts):
        s = set()
        for c in cuts:
            s.add(c)
            if c - 1 >= 1:
                s.add(c - 1)
        return s

    @lru_cache(maxsize=None)
    def rec(s, izq, der, usados):
        """Pisos s+1..k dados los cortes del piso s. Devuelve tupla de pisos o None."""
        nodos[0] += 1
        if nodos[0] > limite:
            raise Limite
        if s == k:
            return () if usados == b else None
        # poda: lo que falta no puede superar el area restante
        falta = sum(mu * (b[mu] - usados[mu]) for mu in range(2, len(b)))
        if falta > sum(H[s:]):
            return None
        Hn = H[s]
        pi = None if s == 0 else permitidos_de(izq)
        pd = None if s == 0 else permitidos_de(der)
        xmax = Hn if s == 0 else min(Hn, izq[-1] if izq else 0)
        rango = range(xmax, -1, -1) if lados == 2 else [Hn]
        for x in rango:
            rho = Hn - x
            if s > 0:
                if x > (izq[-1] if izq else 0) or rho > (der[-1] if der else 0):
                    continue
            if lados == 1 and rho != 0:
                continue
            for ci in comps_desde(pi, x):
                u1 = sumar(usados, partes(ci))
                if u1 is None:
                    continue
                for cd in comps_desde(pd, rho):
                    u2 = sumar(u1, partes(cd))
                    if u2 is None:
                        continue
                    r = rec(s + 1, ci, cd, u2)
                    if r is not None:
                        return ((partes(ci), partes(cd)),) + r
        return None

    return rec(0, (), (), tuple([0] * len(b)))


def pisos_completos(res, js, a):
    """Composiciones completas (izquierda, torre, derecha invertida) para el peso a."""
    out = []
    for (izq, der), j in zip(res, js):
        out.append(list(izq) + [a + j] + list(reversed(der)))
    return out
