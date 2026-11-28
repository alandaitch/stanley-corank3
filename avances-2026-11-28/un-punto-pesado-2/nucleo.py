"""Nucleo comun: perfiles, pilas virtuales finas y verificacion.

Una pila virtual con espesores (PVE) es una lista de pisos (tau, composicion).
Un piso fino tiene espesor 1. Ventana: cada corte nuevo l' tiene un corte
anterior l con l' <= l <= l' + tau del piso nuevo.

Perfil de (N, p): tamanos de los rayos sin p y tamanos de las exteriores.
El Lema 1 de la propuesta solo usa el perfil. Por eso las busquedas
reciben perfiles, no geometrias.
"""
import itertools
import os
import pickle
import sys
from functools import lru_cache

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(AQUI, "..", "un-punto-pesado"))
import verificador as V  # noqa: E402

sys.setrecursionlimit(100000)


# ------------------------------------------------------------ geometria

def rectas_completas(m, big):
    cub = set()
    for L in big:
        cub.update(itertools.combinations(sorted(L), 2))
    rs = [tuple(sorted(L)) for L in big]
    rs += [pq for pq in itertools.combinations(range(m), 2) if pq not in cub]
    return rs


def catalogo(m):
    d = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    out = []
    for big in d[m]:
        if any(len(L) == m for L in big):
            continue
        out.append(list(big))
    return out


def perfil(m, rectas, p):
    """(rayos, exteriores): rayos = tamanos sin p; exteriores = tamanos >= 3."""
    rayos = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
    ext = sorted((len(L) for L in rectas if p not in L and len(L) >= 3), reverse=True)
    return tuple(rayos), tuple(ext)


def hvec(m, rectas, pesos):
    return V.hvec_por_rectas(list(pesos), [list(L) for L in rectas])


# ------------------------------------------------------------ ideales

def ideal_pve(taus, comps):
    """Union de E(pi_s) x [c_{s-1}, c_s)."""
    pts = set()
    c = 0
    for t, comp in zip(taus, comps):
        W = sum(comp)
        acc = 0
        for w in comp[:-1]:
            acc += w
            for z in range(c, c + t):
                for u in range(W - acc):
                    for v in range(acc):
                        pts.add((u, v, z))
        c += t
    return pts


def ventanas_ok(taus, comps):
    prev = None
    for t, comp in zip(taus, comps):
        cuts = list(itertools.accumulate(comp))[:-1]
        if len(comp) < 2:
            return False
        if prev is not None:
            for l2 in cuts:
                if not any(l2 <= l <= l2 + t for l in prev):
                    return False
        prev = cuts
    return True


def verificar(taus, comps, h):
    """Cierre, pureza y funcion de Hilbert contra h."""
    I = ideal_pve(taus, comps)
    if not V.es_cerrado(I):
        return False, "no cerrado"
    ok, gs = V.es_puro(I)
    if not ok:
        return False, "no puro %s" % sorted(gs)
    hh = V.hilbert(I)
    if hh != list(h):
        return False, "hilbert %s != %s" % (hh, list(h))
    return True, "ok"


# ------------------------------------------------------------ pila fina

def cortes(comp):
    return tuple(itertools.accumulate(comp))[:-1]


PODA = [True]


def buscar_fina(M0, prev0, objetivo, cota, fin_permitido=None, limite=None):
    """Pisos finos de masas M0, M0-1, ..., Wk >= 2.

    prev0: cortes del piso anterior (pared) o None (primer piso libre).
    objetivo(Wk): dict mu -> cantidad exacta de partes de tamano mu >= 2.
    cota: dict mu -> maximo de partes de tamano mu (para podar).
    fin_permitido(Wk): si el ultimo piso puede tener masa Wk.
    Devuelve la lista de composiciones o None.
    """
    MX = M0 + 1
    cot = [cota.get(mu, 0) for mu in range(MX + 1)]
    objs = {}

    def obj(Wk):
        if Wk not in objs:
            o = objetivo(Wk)
            objs[Wk] = tuple(o.get(mu, 0) for mu in range(MX + 1))
        return objs[Wk]

    cuenta = [0]
    # mayor masa final con objetivo no negativo
    kmax = 2
    for Wk in range(2, M0 + 1):
        if all(x >= 0 for x in obj(Wk)[2:]):
            kmax = Wk

    def forzado_ok(comp, M, u2t):
        # Lema de arrastre: una parte v obliga partes >= v-1, v-2, ... arriba.
        emin = M - kmax
        if emin <= 0:
            return True
        vmax = max(comp)
        for x in range(2, vmax):
            need = 0
            for v in comp:
                e = min(v - x, emin)
                if e > 0:
                    need += e * (v - x + 1) - e * (e + 1) // 2
            if need == 0:
                break
            have = 0
            for mu in range(x, MX + 1):
                r = cot[mu] - u2t[mu]
                if r > 0:
                    have += r * (mu - x + 1)
            if have < need:
                return False
        return True

    @lru_cache(maxsize=None)
    def rec(prev, M, used):
        cuenta[0] += 1
        if limite is not None and cuenta[0] > limite:
            raise TimeoutError
        if prev is None:
            perm = list(range(1, M))
        else:
            s = set()
            for l in prev:
                if 1 <= l <= M - 1:
                    s.add(l)
                if 1 <= l - 1 <= M - 1:
                    s.add(l - 1)
            perm = sorted(s)
        usedl = list(used)
        res = []

        # enumerar subconjuntos no vacios de perm, con presupuesto
        def gen(i, last, cur):
            # last: ultimo corte elegido; cur: cortes elegidos
            # opcion: cerrar con la parte final [last, M]
            if cur:
                w = M - last
                if w == 1 or usedl[w] < cot[w]:
                    if w >= 2:
                        usedl[w] += 1
                    yield tuple(cur)
                    if w >= 2:
                        usedl[w] -= 1
            for j in range(i, len(perm)):
                l = perm[j]
                w = l - last
                if w >= 2 and usedl[w] >= cot[w]:
                    continue
                if w >= 2:
                    usedl[w] += 1
                cur.append(l)
                yield from gen(j + 1, l, cur)
                cur.pop()
                if w >= 2:
                    usedl[w] -= 1

        for cs in gen(0, 0, []):
            comp = []
            last = 0
            for l in cs:
                comp.append(l - last)
                last = l
            comp.append(M - last)
            u2 = list(used)
            for w in comp:
                if w >= 2:
                    u2[w] += 1
            u2t = tuple(u2)
            # fin aqui
            if fin_permitido is None or fin_permitido(M):
                if all(u2t[mu] == obj(M)[mu] for mu in range(2, MX + 1)):
                    return (tuple(comp),)
            # seguir: partes >= M-1 ya son finales
            if M - 1 >= 2:
                if fin_permitido is not None and not any(
                        fin_permitido(x) for x in range(2, M)):
                    continue
                o = obj(M - 1)
                if all(u2t[mu] == o[mu] for mu in range(M - 1, MX + 1)) and \
                        (not PODA[0] or forzado_ok(comp, M, u2t)):
                    r = rec(cs, M - 1, u2t)
                    if r is not None:
                        return (tuple(comp),) + r
        return None

    return rec(prev0, M0, tuple([0] * (MX + 1)))


def ordenes(multi):
    """Permutaciones distintas de un multiconjunto."""
    return sorted(set(itertools.permutations(multi)))


# ------------------------------------------------------------ objetivos

def lineas_Q(rayos, ext):
    """Tamanos de las rectas de Q = N - p con al menos 3 puntos."""
    return [g for g in rayos if g >= 3] + [l for l in ext if l >= 3]


def T_mayor(sizes, mu):
    return sum(1 for s in sizes if s > mu)


def objetivo_fino_unitario(sizes):
    """Pila fina de una matroide simple: C_mu = #{rectas > mu} - [Wk > mu]."""
    def obj(Wk):
        top = max(sizes + [Wk]) + 2
        return {mu: T_mayor(sizes, mu) - (1 if Wk > mu else 0) for mu in range(2, top + 1)}
    return obj


def cota_fina_unitaria(sizes, M):
    return {mu: T_mayor(sizes, mu) for mu in range(2, M + 2)}
