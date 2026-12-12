"""Tres puntos pesados v1, v2, v3 (pesos a1, a2, a3; los demas pesan 1).

Marco general (Teorema PC de RESULTADO.md): pila con fase A virtual y cola geometrica.
  - L_0: recta final. B: conjunto de cola, con L_0 y los tres pesados y todas las rectas v_i v_j.
  - Fase A: pisos finos que borran los puntos de A = N - B, de a uno.
    Items: torres (una por pesado), cadenas (rectas sin pesados que tocan A) y arena.
    Transiciones: Lema L1 de ../dos-pesados-fusion (generaliza MT seccion 1).
  - Cola: pila geometrica sobre B que borra B - L_0 en un orden fijo. Termina en L_0.
Controles:
  - (M1)+(M2) de las cadenas con el perfil exacto H_s.
  - Ventanas simbolicas (Lema 4) en la cola y en la union, para todo peso de una region a_h >= lo_h.
  - Verificador completo del multicomplejo (ideal de orden, pureza, Hilbert) para pesos concretos.
Disenos (RESULTADO.md, secciones 3 a 6): MT3, MA3, M0 (colineales) y MTA, P1, TA3 (no colineales) en disenos.py;
F2 (fusion) en fusion.py; pilas reales R en pila_real.py."""
import os, sys, itertools
from bisect import bisect_left
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
for sub in (('avances-2026-11-29', 'algoritmo-t'), ('avances-2026-11-30', 'punto-arriba'),
            ('avances-2026-11-30', 'dos-pesados-fusion')):
    sys.path.insert(0, os.path.join(BASE, *sub))
from construye_arriba import hvec, verifica                      # noqa: E402
from construccion import multicomplejo_rapido, control_capas     # noqa: E402
from tablero_arriba import todas_las_rectas                      # noqa: E402
from cadenas_ple import cadenas_exactas, verifica_M1_M2          # noqa: E402


# ------------------------------------------------------------------ geometria
class Geo:
    def __init__(self, m, L):
        self.m = m
        self.L = [tuple(sorted(R)) for R in L]
        self.por_par = {}
        for R in self.L:
            for p, q in itertools.combinations(R, 2):
                self.por_par[(p, q)] = R
                self.por_par[(q, p)] = R
        self.por_punto = {p: [R for R in self.L if p in R] for p in range(m)}

    def recta(self, p, q):
        return self.por_par[(p, q)]


# ------------------------------------------------------------------ formas lineales en los pesos
# Una forma es una tupla (c0, c_h1, c_h2, c_h3): c0 + sum c_h a_h, con h en el orden de H.
def suma(f, g):
    return tuple(x + y for x, y in zip(f, g))


def resta(f, g):
    return tuple(x - y for x, y in zip(f, g))


def no_neg(f, lo):
    """f(a) >= 0 para todo a con a_h >= lo_h (lo_h >= 1)."""
    if any(c < 0 for c in f[1:]):
        return False
    return f[0] + sum(c * l for c, l in zip(f[1:], lo)) >= 0


def forma_masa(puntos, H):
    f = [0] * (1 + len(H))
    for p in puntos:
        if p in H:
            f[1 + H.index(p)] += 1
        else:
            f[0] += 1
    return tuple(f)


def cortes_forma(partes):
    out, acc = [], None
    for f in partes[:-1]:
        acc = f if acc is None else suma(acc, f)
        out.append(acc)
    return out


def ventana_simbolica(viejo, nuevo, tau, lo):
    """Lema 4 para todo peso de la region: cada corte l' de nuevo tiene un corte l de viejo con
    0 <= l - l' <= tau. viejo, nuevo: listas de formas (partes). tau: forma."""
    cv = cortes_forma(viejo)
    for lp in cortes_forma(nuevo):
        if not any(no_neg(resta(l, lp), lo) and no_neg(resta(tau, resta(l, lp)), lo) for l in cv):
            return False
    return True


# ------------------------------------------------------------------ datos de la fase A
def datos_fase_A(G, H, B):
    """Torres, demandas y perfil exacto de la fase A. Devuelve None si el diseno no aplica.
    H: lista de los tres pesados. B: conjunto de cola."""
    m = G.m
    A = [p for p in range(m) if p not in B]
    kA = len(A)
    Aset = set(A)
    X = {}
    for v in H:
        Xv = []
        for R in G.por_punto[v]:
            enA = [p for p in R if p in Aset]
            if not enA:
                continue
            otros_pes = [h for h in H if h in R and h != v]
            if otros_pes:
                return None                     # (P0): un punto de A sobre una recta de dos pesados
            d = sum(1 for p in R if p in B and p != v)
            Xv += list(range(d, d + len(enA)))
        Xv.sort(reverse=True)
        if any(Xv[i] - Xv[i + 1] > 1 for i in range(len(Xv) - 1)):
            return None                         # (P2): el perfil de la torre salta 2 o mas
        assert len(Xv) == kA
        X[v] = Xv
    partes = Counter()
    for R in G.L:
        if any(h in R for h in H):
            continue
        enA = [p for p in R if p in Aset]
        if not enA:
            continue
        b = len(R) - len(enA)
        for c in range(len(enA)):
            if b + c >= 2:
                partes[b + c] += 1
    J = max(partes) - 1 if partes else 0
    nu = [0] + [sum(c for w, c in partes.items() if w >= i + 1) for i in range(1, J + 1)]
    if J == 0:
        nu = [0]
    Hs = [None] + [m - len(H) - s - sum(X[v][s - 1] for v in H) for s in range(1, kA + 1)]
    return dict(A=A, kA=kA, X=X, nu=nu, H=Hs, partes=partes, m=m)


# ------------------------------------------------------------------ cadenas
def run_D_filas(free, nu_init):
    """Algoritmo D original (control_teorema_od.run_original_D) sobre un multiconjunto arbitrario de filas."""
    free = sorted(free)
    nu = list(nu_init)
    p = len(nu) - 1
    chains = []
    while p >= 1:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            break
        if len(free) <= p:
            return None
        for i in range(2, p + 1):
            if nu[i - 1] <= nu[i]:
                return None
        f = [free[-(i + 1)] for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= f[q + 1]:
            q += 1
        chain = []
        if q >= 1:
            for i in range(1, q + 1):
                chain.append(f[i])
                nu[i] -= f[i]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            v = nu[i]
            chain.append(v)
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, v)
                if pos >= len(free):
                    return None
                del free[pos]
            nu[i] = 0
        chains.append(tuple(chain))
        p = q
    return chains


def filas_envolvente(Hs, k):
    """Filas del mayor perfil no creciente R <= H: R(s) = min_{t <= s} H_t. None si algun H_t < 0."""
    R, cur = [], None
    for s in range(1, k + 1):
        cur = Hs[s] if cur is None else min(cur, Hs[s])
        if cur < 0:
            return None
        R.append(cur)
    R.append(0)
    filas = []
    for s in range(1, k + 1):
        filas += [s] * (R[s - 1] - R[s])
    return filas


def T_empates(ch, k):
    return max([sum(1 for v in c if v == k) for c in ch], default=0)


def buscar_cadenas(fa, ple=False, sin_empates=True):
    """Cadenas con (M1)+(M2) para el perfil exacto. Primero D; si falla o hay empates, PLE (opcional).
    Devuelve (cadenas, metodo) o (None, razon)."""
    k, nu, Hs = fa['kA'], fa['nu'], fa['H']
    if len(nu) <= 1 or max(nu) == 0:
        if k == 0 or min(Hs[1:]) >= 0:
            return [], 'vacio'
        return None, 'capacidad'
    if k == 0:
        return None, 'sin pisos'
    filas = filas_envolvente(Hs, k)
    mejor = None
    if filas is not None:
        ch = run_D_filas(filas, nu)
        if ch is not None and verifica_M1_M2(k, Hs, nu, ch):
            mejor = (ch, 'D')
            if T_empates(ch, k) <= 1:
                return mejor
    if ple:
        ch = cadenas_exactas(k, 0, [], nu, sin_empates=sin_empates, H=Hs)
        if ch is not None and verifica_M1_M2(k, Hs, nu, ch):
            return ch, 'PLE'
    if mejor is not None:
        return mejor
    return None, 'D falla'


# ------------------------------------------------------------------ fase A: pisos con etiquetas
def ancho_cadena(c, s):
    return (1 + sum(1 for v in c if v >= s)) if c[0] >= s else 0


def fase_A(fa, H, ch, orden, zona_z):
    """Pisos 1..kA con partes etiquetadas: ('T', v, x) torre de v (ancho a_v + x); ('C', i, w); ('S',) arena.
    orden: lista de items ('T', v), ('C', i) y ('S',) (posicion de la arena inicial).
    zona_z: torres de la zona final (politica de borrado, Lema L1). Devuelve lista de pisos."""
    kA, X = fa['kA'], fa['X']
    if kA == 0:
        return []

    def ancho(it, s):
        if it[0] == 'T':
            return X[it[1]][s - 1]
        return ancho_cadena(ch[it[1]], s)

    # piso 1
    usados = sum(1 + sum(1 for v in c if v >= 1) for c in ch if c[0] >= 1)
    arena = fa['H'][1] - usados
    if arena < 0:
        raise ValueError('capacidad del piso 1')
    piso = []
    for it in orden:
        if it[0] == 'S':
            piso += [('S',)] * arena
        elif it[0] == 'T':
            piso.append(('T', it[1], X[it[1]][0]))
        else:
            w = ancho_cadena(ch[it[1]], 1)
            if w > 0:
                piso.append(('C', it[1], w))
    pisos = [piso]
    for s in range(1, kA):
        afect = set()
        for it in orden:
            if it[0] == 'S':
                continue
            a0, a1 = ancho(it, s), ancho(it, s + 1)
            if a0 > a1:
                assert a0 - a1 == 1 or (it[0] == 'C' and a0 == 2 and a1 == 0)
                afect.add(it)
        # eleccion del punto de borrado D (Lema L1)
        idx_items = {(p[0], p[1]): j for j, p in enumerate(piso) if p[0] != 'S'}
        ini_z = min((idx_items[('T', v)] for v in zona_z), default=len(piso))
        D = None
        az = [idx_items[it] for it in afect if it[0] == 'T' and it[1] in zona_z]
        if az:
            D = ('item', max(az))
        else:
            arena_z = [j for j in range(ini_z, len(piso)) if piso[j][0] == 'S']
            if arena_z:
                D = ('arena', max(arena_z))
            elif afect:
                D = ('item', max(idx_items[it] for it in afect))
            else:
                ar = [j for j in range(len(piso)) if piso[j][0] == 'S']
                if not ar:
                    raise ValueError('sin arena en la transicion %d' % s)
                D = ('arena', max(ar))
        nuevo = []
        for j, p in enumerate(piso):
            esD = (j == D[1])
            if p[0] == 'S':
                if not esD:
                    nuevo.append(p)
                continue
            it = (p[0], p[1])
            if it not in afect:
                nuevo.append(p)
                continue
            w1 = ancho(it, s + 1)
            if p[0] == 'T':
                np_ = ('T', p[1], X[p[1]][s])
            else:
                np_ = ('C', p[1], w1) if w1 > 0 else ('S',)
            if esD:
                nuevo.append(np_)
            elif j < D[1]:
                nuevo += [np_, ('S',)]
            else:
                nuevo += [('S',), np_]
        pisos.append(nuevo)
        piso = nuevo
    # control de masas: la parte constante del piso s suma m - |H| - s (los pesos van en las torres)
    for s, p in enumerate(pisos, 1):
        tot = sum(q[2] if q[0] in ('T', 'C') else 1 for q in p)
        assert tot == fa['m'] - len(H) - s, ('masa', s, tot)
    return pisos


def forma_parte(p, H):
    f = [0] * (1 + len(H))
    if p[0] == 'T':
        f[0] = p[2]
        f[1 + H.index(p[1])] = 1
    elif p[0] == 'C':
        f[0] = p[2]
    else:
        f[0] = 1
    return tuple(f)


def numerica(piso, a):
    return [a[p[1]] + p[2] if p[0] == 'T' else (p[2] if p[0] == 'C' else 1) for p in piso]


# ------------------------------------------------------------------ cola geometrica
def clases(G, S, q):
    """Clases de S - q vistas desde q (puntos de S - q sobre una misma recta por q)."""
    grupos = {}
    for p in S:
        if p == q:
            continue
        R = G.recta(q, p)
        grupos.setdefault(R, []).append(p)
    return list(grupos.values())


def cola_pisos(G, B, cola, pos):
    """Pisos de la cola: lista de (q, clases ordenadas por la menor posicion)."""
    S = set(B)
    out = []
    for q in cola:
        cl = clases(G, S, q)
        cl.sort(key=lambda c: min(pos[p] for p in c))
        out.append((q, cl))
        S.discard(q)
    return out


def control_cola(cp, H, lo):
    """Al menos dos clases por piso y ventanas simbolicas entre pisos seguidos de la cola."""
    for q, cl in cp:
        if len(cl) < 2:
            return False
    for (q0, c0), (q1, c1) in zip(cp, cp[1:]):
        tau = forma_masa([q1], H)
        if not ventana_simbolica([forma_masa(c, H) for c in c0], [forma_masa(c, H) for c in c1], tau, lo):
            return False
    return True


# ------------------------------------------------------------------ pila completa y verificacion
def capas_numericas(pisosA, cp, a):
    capas = [(numerica(p, a), 1) for p in pisosA]
    for q, cl in cp:
        capas.append(([sum(a[p] for p in c) for c in cl], a[q]))
    return capas


def verificar_pila(G, pisosA, cp, a):
    """a: lista de pesos de los m puntos. Devuelve 'ok' o la razon de la falla."""
    capas = capas_numericas(pisosA, cp, a)
    n = sum(a)
    if not control_capas(capas):
        return 'anidamiento'
    return verifica(multicomplejo_rapido(capas), hvec(G.m, G.L, a), n)
