#!/usr/bin/env python3
"""Control independiente de RESULTADO_4.md (modelo de fichas).

Implementacion propia desde las definiciones del texto. Solo biblioteca estandar.
Bloques:
 1. Lema de cobertura (condicion 1 contra condicion 2).
 2. Lema de fichas: (F) implica Lema 4 directo, en geometrias L u R al azar.
 3. Teorema T: posicion general sin fusiones.
 4. Tablas G4 y G5: filas (Lema de camara), cobertura de las reglas, cruce con el .md.
 5. Instancias numericas, pila real e ideales 3D explicitos.
"""
import gzip
import itertools
import json
import math
import os
import random
import re
import sys
import time
from collections import Counter
from fractions import Fraction

SEMILLA = 20261202
AQUI = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# Utilidades generales
# ---------------------------------------------------------------------------

class Bloque:
    """Cuenta fallas y guarda los primeros contraejemplos."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.fallas = 0
        self.ejemplos = []

    def falla(self, msg):
        self.fallas += 1
        if len(self.ejemplos) < 6:
            self.ejemplos.append(msg)


def cortes(pesos):
    """Sumas prefijas propias de una lista de pesos."""
    res = []
    acc = 0
    for w in pesos[:-1]:
        acc += w
        res.append(acc)
    return res


def lema4_directo(prev, sig, delta):
    """Lema 4 por definicion: cada corte l' de sig tiene un corte l de prev con l' <= l <= l'+delta."""
    if sum(prev) != sum(sig) + delta:
        return False
    cp = cortes(prev)
    for lp in cortes(sig):
        if not any(lp <= l <= lp + delta for l in cp):
            return False
    return True


# ---------------------------------------------------------------------------
# Generadores de pesos
# ---------------------------------------------------------------------------

def pesos_R(rng, n):
    est = rng.choice(('azar', 'chico', 'iguales', 'dos', 'pot', 'enorme', 'azar'))
    if est == 'azar':
        return [rng.randint(1, 12) for _ in range(n)]
    if est == 'chico':
        return [rng.randint(1, 3) for _ in range(n)]
    if est == 'iguales':
        v = rng.choice((1, 2, 5, 10 ** 6))
        return [v] * n
    if est == 'dos':
        return [rng.choice((1, 10 ** 6)) for _ in range(n)]
    if est == 'pot':
        return [2 ** rng.randint(0, 12) for _ in range(n)]
    return [rng.randint(1, 10 ** 9) for _ in range(n)]


def pesos_L(rng, nombres):
    est = rng.choice(('chico', 'mixto', 'enorme', 'mixto', 'uno'))
    res = {}
    for x in nombres:
        if est == 'chico':
            res[x] = rng.randint(1, 3)
        elif est == 'uno':
            res[x] = 1
        elif est == 'enorme':
            res[x] = rng.randint(10 ** 3, 10 ** 9)
        else:
            res[x] = rng.randint(1, 3) if rng.random() < 0.5 else rng.randint(10 ** 3, 10 ** 9)
    return res


# ---------------------------------------------------------------------------
# Geometria N = L u R (matroide simple de rango 3)
# ---------------------------------------------------------------------------

class Geom:
    """Puntos de L (cadenas) y de R (enteros). `lineas` son las rectas de 3 o mas puntos."""

    def __init__(self, L, R, lineas):
        self.L = list(L)
        self.R = list(R)
        self.Lset = frozenset(self.L)
        self.lineas = [frozenset(x) for x in lineas]
        self.pares = {}
        for ln in self.lineas:
            for p, q in itertools.combinations(sorted(ln, key=str), 2):
                k = frozenset((p, q))
                if k in self.pares:
                    raise ValueError("dos rectas comparten un par")
                self.pares[k] = ln
        self.puntos = self.L + self.R

    def recta(self, p, q):
        k = frozenset((p, q))
        return self.pares.get(k, k)

    def pos_recta(self, ln):
        x = ln & self.Lset
        if len(x) == 1:
            return next(iter(x))
        if len(x) == 0:
            return ('g', ln)
        raise ValueError("recta de R con dos puntos de L")

    def pos(self, r, t):
        return self.pos_recta(self.recta(r, t))

    def todas_las_rectas(self):
        res = list(self.lineas)
        for p, q in itertools.combinations(self.puntos, 2):
            k = frozenset((p, q))
            if k not in self.pares:
                res.append(k)
        return res

    def valida(self):
        """Axiomas de espacio lineal de rango 3."""
        # L es una recta (si tiene 3 o mas puntos debe estar entre las rectas)
        if len(self.L) >= 3 and self.Lset not in self.lineas:
            return False
        for ln in self.lineas:
            if ln != self.Lset and len(ln & self.Lset) > 1:
                return False
        for a, b in itertools.combinations(self.lineas, 2):
            if len(a & b) > 1:
                return False
        # rango 3: hay un punto fuera de L y L tiene 2 puntos como minimo
        return len(self.L) >= 2 and len(self.R) >= 1


def pila(geom, sigma, omega, a):
    """Pila real en 1 eje de mismo orden. Devuelve (ok_lema4, clases por etapa)."""
    idx = {}
    for i, p in enumerate(omega):
        if p in idx:
            raise ValueError("omega repite una posicion")
        idx[p] = i
    vivos = set(geom.L) | set(sigma)
    etapas = []
    for r in sigma:
        grupos = {}
        for q in vivos:
            if q == r:
                continue
            grupos.setdefault(geom.recta(r, q), []).append(q)
        cl = []
        for ln, mem in grupos.items():
            cl.append((idx[geom.pos_recta(ln)], sum(a[q] for q in mem)))
        cl.sort()
        if len({c[0] for c in cl}) != len(cl):
            raise ValueError("dos clases con la misma posicion")
        etapas.append([c[1] for c in cl])
        vivos.discard(r)
    ok = True
    for s in range(len(sigma) - 1):
        if not lema4_directo(etapas[s], etapas[s + 1], a[sigma[s + 1]]):
            ok = False
            break
    return ok, etapas


def chequear_F(geom, sigma, omega, a):
    """Condicion (F) exacta sobre todos los segmentos iniciales. Devuelve (ok, detalle)."""
    idx = {p: i for i, p in enumerate(omega)}
    k = len(sigma)
    n = len(omega)
    for s in range(k - 1):
        delta = [0] * n
        for t in range(s + 1, k):
            delta[idx[geom.pos(sigma[s], sigma[t])]] += a[sigma[t]]
        for t in range(s + 2, k):
            delta[idx[geom.pos(sigma[s + 1], sigma[t])]] -= a[sigma[t]]
        lim = a[sigma[s + 1]]
        acc = 0
        for i in range(n):
            acc += delta[i]
            if acc < 0 or acc > lim:
                return False, (s + 1, i + 1, acc, lim)
    return True, None


def insertar_libres(rng, omega, libres):
    om = list(omega)
    for x in libres:
        om.insert(rng.randint(0, len(om)), x)
    return om


# ---------------------------------------------------------------------------
# Construccion de geometrias al azar
# ---------------------------------------------------------------------------

def rlineas_de(m, grupos):
    res = list(grupos)
    for i in range(m):
        for j in range(i + 1, m):
            if not any(i in g and j in g for g in grupos):
                res.append(frozenset((i, j)))
    return res


def grupos_colineales(rng, m, prob):
    grupos = []
    if rng.random() < prob:
        for _ in range(rng.randint(1, 4)):
            tam = rng.choice((3, 3, 3, 4))
            if tam > m:
                continue
            g = frozenset(rng.sample(range(m), tam))
            if all(len(g & h) <= 1 for h in grupos):
                grupos.append(g)
    return grupos


def asignar(rng, rl, p_fant, p_fus):
    orden = list(rl)
    rng.shuffle(orden)
    pos = {}
    usados = {}
    nn = 0
    for ln in orden:
        if rng.random() < p_fant:
            pos[ln] = None
            continue
        cand = [x for x, ls in usados.items() if all(not (ln & l2) for l2 in ls)]
        if cand and rng.random() < p_fus:
            x = rng.choice(cand)
        else:
            x = 'x%d' % nn
            nn += 1
            usados[x] = []
        usados[x].append(ln)
        pos[ln] = x
    return pos


def armar_geom(m, rl_pos, nlib):
    L = []
    for x in rl_pos.values():
        if x is not None and x not in L:
            L.append(x)
    libres = ['f%d' % i for i in range(nlib)]
    while len(L) + len(libres) < 2:
        libres.append('f%d' % len(libres))
    L = L + libres
    lineas = []
    for ln, x in rl_pos.items():
        pts = set(ln)
        if x is not None:
            pts.add(x)
        if len(pts) >= 3:
            lineas.append(frozenset(pts))
    if len(L) >= 3:
        lineas.append(frozenset(L))
    return Geom(L, list(range(m)), lineas), libres


def posiciones_relevantes(geom, m, rl_pos):
    res = []
    vistos = set()
    for ln, x in rl_pos.items():
        p = x if x is not None else ('g', ln)
        if p not in vistos:
            vistos.add(p)
            res.append(p)
    return res


def buscar_omega(geom, sigma, a, pos_rel, rng, tope=3000):
    """Busca omega con (F) por DFS con memoria de conjuntos fallidos. Devuelve lista o None."""
    k = len(sigma)
    n = len(pos_rel)
    idx = {p: i for i, p in enumerate(pos_rel)}
    deltas = []
    lims = []
    for s in range(k - 1):
        d = [0] * n
        for t in range(s + 1, k):
            d[idx[geom.pos(sigma[s], sigma[t])]] += a[sigma[t]]
        for t in range(s + 2, k):
            d[idx[geom.pos(sigma[s + 1], sigma[t])]] -= a[sigma[t]]
        deltas.append(d)
        lims.append(a[sigma[s + 1]])
    full = (1 << n) - 1
    malos = set()
    nodos = [0]
    orden = []

    def dfs(mask, D):
        if mask == full:
            return True
        if mask in malos:
            return False
        nodos[0] += 1
        if nodos[0] > tope:
            return False
        cand = [i for i in range(n) if not (mask >> i) & 1]
        rng.shuffle(cand)
        for i in cand:
            D2 = [D[s] + deltas[s][i] for s in range(k - 1)]
            if all(0 <= D2[s] <= lims[s] for s in range(k - 1)):
                orden.append(i)
                if dfs(mask | (1 << i), D2):
                    return True
                orden.pop()
        malos.add(mask)
        return False

    if dfs(0, [0] * (k - 1)):
        return [pos_rel[i] for i in orden]
    return None


# ---------------------------------------------------------------------------
# Bloque 1: Lema de cobertura
# ---------------------------------------------------------------------------

def cob_cond1(pi, pj, delta):
    cp = cortes(pi)
    return all(any(lp <= l <= lp + delta for l in cp) for lp in cortes(pj))


def cob_cond2(pi, pj, delta):
    M = sum(pi)
    Mj = sum(pj)
    for r, w in enumerate(pi):
        if w > delta:
            izq = sum(pi[:r])
            der = M - izq - w
            ok = False
            izq2 = 0
            for w2 in pj:
                der2 = Mj - izq2 - w2
                if izq2 <= izq and der2 <= der:
                    ok = True
                    break
                izq2 += w2
            if not ok:
                return False
    return True


def comp_masa(rng, masa):
    partes = rng.randint(1, min(7, masa))
    cs = sorted(rng.sample(range(1, masa), partes - 1)) if partes > 1 else []
    puntos = [0] + cs + [masa]
    return [puntos[i + 1] - puntos[i] for i in range(partes)]


def bloque1(rng):
    b = Bloque('1')
    total = 40000
    ver = fal = 0
    for _ in range(total):
        pi = [rng.randint(1, 12) for _ in range(rng.randint(1, 7))]
        M = sum(pi)
        if M == 1:
            delta = 0
        elif rng.random() < 0.5:
            delta = rng.randint(0, min(3, M - 1))
        else:
            delta = rng.randint(0, M - 1)
        modo = rng.random()
        if modo < 0.5:
            pj = comp_masa(rng, M - delta)
        else:
            pj = list(pi)
            quitar = delta
            intentos = 0
            while quitar > 0 and intentos < 200:
                intentos += 1
                i = rng.randrange(len(pj))
                if pj[i] > 1:
                    pj[i] -= 1
                    quitar -= 1
            if quitar > 0:
                pj = comp_masa(rng, M - delta)
        c1 = cob_cond1(pi, pj, delta)
        c2 = cob_cond2(pi, pj, delta)
        if c1 != c2:
            b.falla("cobertura: pi=%s pj=%s delta=%d cond1=%s cond2=%s" % (pi, pj, delta, c1, c2))
        if c1:
            ver += 1
        else:
            fal += 1
    if ver == 0 or fal == 0:
        b.falla("cobertura: no aparecen los dos valores de verdad")
    return b, "pares %d, verdaderos %d, falsos %d" % (total, ver, fal)


# ---------------------------------------------------------------------------
# Bloque 2: Lema de fichas
# ---------------------------------------------------------------------------

def bloque2(rng):
    b = Bloque('2')
    casos = 0
    f_verd = 0
    f_falsa = 0
    f_falsa_l4 = 0
    con_ternas = 0
    con_fus = 0
    con_fant = 0
    por_busqueda = 0
    while casos < 3500:
        casos += 1
        m = rng.randint(3, 6)
        grupos = grupos_colineales(rng, m, 0.5)
        rl = rlineas_de(m, grupos)
        pos = asignar(rng, rl, rng.choice((0.0, 0.25, 0.4)), rng.choice((0.0, 0.4, 0.7)))
        geom, libres = armar_geom(m, pos, rng.randint(0, 3))
        if not geom.valida():
            b.falla("geometria invalida en el generador (m=%d)" % m)
            continue
        if grupos:
            con_ternas += 1
        usos = Counter(x for x in pos.values() if x is not None)
        if any(v >= 2 for v in usos.values()):
            con_fus += 1
        if any(x is None for x in pos.values()):
            con_fant += 1
        aR = pesos_R(rng, m)
        aL = pesos_L(rng, geom.L)
        a = dict(aL)
        for i in range(m):
            a[i] = aR[i]
        sigma = list(range(m))
        rng.shuffle(sigma)
        rel = posiciones_relevantes(geom, m, pos)
        candidatos = []
        om = rel + libres
        rng.shuffle(om)
        candidatos.append((om, False))
        sol = buscar_omega(geom, sigma, a, rel, rng)
        if sol is not None:
            candidatos.append((insertar_libres(rng, sol, libres), True))
        for om, buscado in candidatos:
            try:
                okF, det = chequear_F(geom, sigma, om, a)
                okL4, _ = pila(geom, sigma, om, a)
            except Exception as e:  # error inesperado
                b.falla("excepcion %r en caso %d" % (e, casos))
                continue
            if okF:
                f_verd += 1
                if buscado:
                    por_busqueda += 1
                if not okL4:
                    b.falla("(F) vale y Lema 4 falla: m=%d sigma=%s omega=%s a=%s lineas=%s" % (
                        m, sigma, om, a, [sorted(x, key=str) for x in geom.lineas]))
            else:
                f_falsa += 1
                if okL4:
                    f_falsa_l4 += 1
                if buscado:
                    b.falla("la busqueda devolvio un omega sin (F)")
    if f_verd < 500:
        b.falla("menos de 500 casos con (F) verdadera: %d" % f_verd)
    return b, ("geometrias %d (con ternas %d, con fusiones %d, con fantasmas %d), F verdadera %d "
               "(de busqueda %d), F falsa %d (Lema 4 igual verdadero en %d)" % (
                   casos, con_ternas, con_fus, con_fant, f_verd, por_busqueda, f_falsa, f_falsa_l4))


# ---------------------------------------------------------------------------
# Patrones, tablas y filas
# ---------------------------------------------------------------------------

def aristas_de(k):
    return [(i, j) for i in range(k) for j in range(i + 1, k)]


_CACHE_PAT = {}


def patrones_de(k):
    """Patrones etiquetados con a lo sumo 2 fusiones. Fusion = {arista, arista} disjuntas."""
    if k not in _CACHE_PAT:
        _CACHE_PAT[k] = _patrones_de(k)
    return _CACHE_PAT[k]


def _patrones_de(k):
    ar = aristas_de(k)
    fus = [frozenset((e, f)) for e, f in itertools.combinations(ar, 2) if not (set(e) & set(f))]
    res = [frozenset()]
    res += [frozenset((f,)) for f in fus]
    for f, g in itertools.combinations(fus, 2):
        if not (f & g):
            res.append(frozenset((f, g)))
    return res


def parsear_token(tok):
    pares = []
    for x in tok.split('='):
        x = x.strip()
        if len(x) != 2 or not x.isdigit():
            raise ValueError("token raro %r" % tok)
        pares.append((int(x[0]), int(x[1])))
    return tuple(pares)


def parsear_clave(clave):
    if clave.strip() == '':
        return frozenset()
    fus = []
    for parte in clave.split(';'):
        toks = parsear_token(parte.strip())
        fus.append(frozenset(toks))
    return frozenset(fus)


def cargar_tablas():
    with open(os.path.join(AQUI, 'tablas_fichas.json'), encoding='utf-8') as fh:
        datos = json.load(fh)
    res = {}
    for nombre, k in (('G4', 4), ('G5', 5)):
        tab = {}
        for clave, fila in datos[nombre].items():
            patron = parsear_clave(clave)
            if patron in tab:
                raise ValueError("patron repetido en la tabla %s" % nombre)
            tab[patron] = (clave, [parsear_token(t) for t in fila], fila)
        res[k] = tab
    return res, datos


def fila_T(k):
    """Orden del Teorema T: B_k, ..., B_2 con B_t = (u_1t, ..., u_{t-1,t})."""
    fila = []
    for t in range(k, 1, -1):
        for i in range(1, t):
            fila.append(((i, t),))
    return fila


def traducir(patron, sigma):
    idx = {p: i + 1 for i, p in enumerate(sigma)}

    def ar(e):
        x, y = idx[e[0]], idx[e[1]]
        return (min(x, y), max(x, y))

    return frozenset(frozenset(ar(e) for e in f) for f in patron)


def forma_ok(c, k):
    """Lema de camara: coeficiente de r_1 nulo y sumas prefijas >= 0 sobre 2..k."""
    if c[1] != 0:
        return False
    acc = 0
    for j in range(2, k + 1):
        acc += c[j]
        if acc < 0:
            return False
    return True


def verificar_fila_simb(k, patron, fila):
    errs = []
    pos = {}
    for ti, tok in enumerate(fila):
        for pr in tok:
            if pr in pos:
                errs.append("par %s repetido" % (pr,))
            pos[pr] = ti
    todos = {(i, j) for i in range(1, k + 1) for j in range(i + 1, k + 1)}
    if set(pos) != todos:
        errs.append("la fila no lista exactamente los pares")
        return errs
    fus_fila = frozenset(frozenset(tok) for tok in fila if len(tok) > 1)
    if fus_fila != patron:
        errs.append("las fusiones de omega no coinciden con la clave")
    for tok in fila:
        if len(tok) > 1:
            pts = [x for pr in tok for x in pr]
            if len(set(pts)) != len(pts):
                errs.append("fusion con aristas que se cortan: %s" % (tok,))
    for s in range(1, k):
        for j in range(len(fila) + 1):
            c = [0] * (k + 1)
            for t in range(s + 1, k + 1):
                if pos[(s, t)] < j:
                    c[t] += 1
            for t in range(s + 2, k + 1):
                if pos[(s + 1, t)] < j:
                    c[t] -= 1
            c2 = [-x for x in c]
            c2[s + 1] += 1
            if not forma_ok(c, k):
                errs.append("D_%d falla en el corte %d: %s" % (s, j, c[1:]))
            if not forma_ok(c2, k):
                errs.append("a(r_%d)-D_%d falla en el corte %d: %s" % (s + 1, s, j, c2[1:]))
    return errs


def F_fila_numerica(k, fila, a):
    """(F) numerica sobre una fila abstracta. a es lista indexada 1..k (a[0] sin uso)."""
    pos = {}
    for ti, tok in enumerate(fila):
        for pr in tok:
            pos[pr] = ti
    for s in range(1, k):
        for j in range(len(fila) + 1):
            D = 0
            for t in range(s + 1, k + 1):
                if pos[(s, t)] < j:
                    D += a[t]
            for t in range(s + 2, k + 1):
                if pos[(s + 1, t)] < j:
                    D -= a[t]
            if D < 0 or D > a[s + 1]:
                return False
    return True


# ---------------------------------------------------------------------------
# Reglas de eleccion de r_1 (implementadas desde el texto, §5 y §6)
# ---------------------------------------------------------------------------

def emparejamientos(pts):
    a, b, c, d = sorted(pts)
    return [frozenset(((a, b), (c, d))), frozenset(((a, c), (b, d))), frozenset(((a, d), (b, c)))]


def companero(M, x):
    for e in M:
        if x in e:
            return e[0] if e[1] == x else e[1]
    raise ValueError("x no esta en el emparejamiento")


def regla_G4(orden, patron):
    """orden: puntos del mas pesado al mas liviano. Devuelve r_1."""
    pesado = orden[0]
    if len(patron) == 0:
        return orden[0]
    if len(patron) == 1:
        M = next(iter(patron))
        return companero(M, pesado)
    libres = [M for M in emparejamientos(orden) if M not in patron]
    if len(libres) != 1:
        raise ValueError("no hay un unico emparejamiento libre")
    return companero(libres[0], pesado)


def clasificar_2f(patron, k):
    """Clasifica un patron de 2 fusiones en el 5-conjunto: ('A', e, Q, M0) o ('B', c)."""
    aris = [e for f in patron for e in f]
    grado = Counter(x for e in aris for x in e)
    aislados = [x for x in range(k) if grado[x] == 0]
    if len(aislados) == 1:
        e = aislados[0]
        Q = [x for x in range(k) if x != e]
        if any(grado[x] != 2 for x in Q):
            raise ValueError("clase A con grados raros")
        usados = set(patron)
        libres = [M for M in emparejamientos(Q) if M not in usados]
        if len(libres) != 1:
            raise ValueError("clase A sin M0 unico")
        return ('A', e, Q, libres[0])
    if sorted(grado.values()) != [1, 1, 2, 2, 2]:
        raise ValueError("grafo de fusiones fuera de las clases A y B: %s" % (sorted(grado.items()),))
    ext = [x for x in grado if grado[x] == 1]
    ady = {x: [] for x in grado}
    for e in aris:
        ady[e[0]].append(e[1])
        ady[e[1]].append(e[0])
    camino = [ext[0]]
    prev = None
    while len(camino) < 5:
        sig = [y for y in ady[camino[-1]] if y != prev]
        prev = camino[-1]
        camino.append(sig[0])
    e1 = tuple(sorted((camino[0], camino[1])))
    e2 = tuple(sorted((camino[1], camino[2])))
    e3 = tuple(sorted((camino[2], camino[3])))
    e4 = tuple(sorted((camino[3], camino[4])))
    if frozenset((frozenset((e1, e3)), frozenset((e2, e4)))) != patron:
        raise ValueError("las fusiones no alternan en el camino")
    return ('B', camino[2])


def regla_G5(orden, patron):
    k = 5
    if len(patron) == 0:
        return orden[0]
    if len(patron) == 1:
        f = next(iter(patron))
        usados = {x for e in f for x in e}
        resto = [x for x in range(k) if x not in usados]
        if len(resto) != 1:
            raise ValueError("1 fusion sin punto aislado unico")
        return resto[0]
    cl = clasificar_2f(patron, k)
    if cl[0] == 'B':
        return cl[1]
    _, e, Q, M0 = cl
    rho = orden.index(e) + 1
    ordQ = [x for x in orden if x != e]
    if rho <= 3:
        return ordQ[0]
    if rho == 4:
        qmin = ordQ[-1]
        # qmin es el mas liviano de Q (rho = 4 deja a e en el cuarto lugar)
        mala = companero(M0, qmin)
        for x in ordQ:
            if x != mala:
                return x
    return companero(M0, ordQ[0])


def bloque4a(tablas):
    b = Bloque('4a')
    filas = 0
    for k, tab in tablas.items():
        for patron, (clave, fila, _) in tab.items():
            filas += 1
            for er in verificar_fila_simb(k, patron, fila):
                b.falla("fila k=%d clave=%r: %s" % (k, clave, er))
    n4, n5 = len(tablas[4]), len(tablas[5])
    if (n4, n5) != (3, 25):
        b.falla("cantidad de filas %d y %d, se esperaban 3 y 25" % (n4, n5))
    return b, "filas verificadas %d (G4 %d, G5 %d)" % (filas, n4, n5)


def bloque4b(rng, tablas):
    b = Bloque('4b')
    cuentas = {}
    for k, regla in ((4, regla_G4), (5, regla_G5)):
        tab = tablas[k]
        n = 0
        ok = 0
        for patron in patrones_de(k):
            for perm in itertools.permutations(range(k)):
                # perm = orden estricto de pesos, del mas pesado al mas liviano
                n += 1
                try:
                    r1 = regla(list(perm), patron)
                    sigma = [r1] + [x for x in perm if x != r1]
                    clave = traducir(patron, sigma)
                except Exception as e:
                    b.falla("k=%d regla con excepcion %r: patron=%s orden=%s" % (k, e, sorted(map(sorted, patron)), perm))
                    continue
                if clave in tab:
                    ok += 1
                else:
                    b.falla("k=%d fuera de tabla: patron=%s orden=%s r1=%d sigma=%s patron en sigma=%s" % (
                        k, sorted(map(sorted, patron)), perm, r1, sigma, sorted(map(sorted, clave))))
        cuentas[k] = (n, ok)
    if cuentas[4][0] != 168 or cuentas[5][0] != 10920:
        b.falla("conteos %s, se esperaban 168 y 10920" % (cuentas,))
    # Empates: desempate arbitrario consistente (un solo orden estricto que refina los pesos).
    emp = 0
    emp_ok = 0
    lax_n = 0
    lax_mal = 0
    for k, regla in ((4, regla_G4), (5, regla_G5)):
        tab = tablas[k]
        for patron in patrones_de(k):
            for _ in range(40):
                alto = rng.choice((2, 3, 3))
                w = [rng.randint(1, alto) for _ in range(k)]
                t1 = [rng.random() for _ in range(k)]
                orden = sorted(range(k), key=lambda x: (-w[x], t1[x]))
                emp += 1
                try:
                    r1 = regla(orden, patron)
                    sigma = [r1] + [x for x in orden if x != r1]
                    clave = traducir(patron, sigma)
                except Exception as e:
                    b.falla("empates k=%d excepcion %r" % (k, e))
                    continue
                if clave not in tab:
                    b.falla("empates k=%d fuera de tabla: w=%s patron=%s sigma=%s" % (k, w, sorted(map(sorted, patron)), sigma))
                    continue
                fila = tab[clave][1]
                a = [0] + [w[p] for p in sigma]
                if any(a[i] < a[i + 1] for i in range(2, k)):
                    b.falla("empates k=%d: pesos de sigma no decrecen" % k)
                if not F_fila_numerica(k, fila, a):
                    b.falla("empates k=%d: (F) numerica falla w=%s sigma=%s fila=%s" % (k, w, sigma, tab[clave][0]))
                else:
                    emp_ok += 1
                # lectura laxa (informativa): regla con un desempate y sigma con otro
                t2 = [rng.random() for _ in range(k)]
                orden2 = sorted(range(k), key=lambda x: (-w[x], t2[x]))
                try:
                    r1b = regla(orden, patron)
                    sigma2 = [r1b] + [x for x in orden2 if x != r1b]
                    lax_n += 1
                    if traducir(patron, sigma2) not in tab:
                        lax_mal += 1
                except Exception:
                    lax_n += 1
                    lax_mal += 1
    desc = ("G4 %d parejas (%d en tabla), G5 %d parejas (%d en tabla), empates %d (%d bien); "
            "INFO lectura laxa de empates: %d de %d fuera de tabla (no cuenta como falla)" % (
                cuentas[4][0], cuentas[4][1], cuentas[5][0], cuentas[5][1], emp, emp_ok, lax_mal, lax_n))
    return b, desc


def bloque4c(datos):
    """Cruza las tablas del .md con el JSON (si el .md esta junto al programa)."""
    b = Bloque('4c')
    ruta = os.path.join(AQUI, 'RESULTADO_4.md')
    if not os.path.exists(ruta):
        return b, "RESULTADO_4.md ausente, cruce omitido"
    with open(ruta, encoding='utf-8') as fh:
        lineas = fh.read().split('\n')
    sec = None
    md = {'G4': {}, 'G5': {}}
    for ln in lineas:
        if ln.startswith('## 5.'):
            sec = 'G4'
        elif ln.startswith('## 6.'):
            sec = 'G5'
        elif ln.startswith('## 7.'):
            sec = None
        if sec and ln.startswith('|') and ' < ' in ln:
            cols = ln.split('|')
            patron = cols[3].strip().strip('`').strip()
            if patron in ('—', '-', ''):
                patron = ''
            om = [x.strip() for x in cols[4].strip().strip('`').split('<')]
            if patron in md[sec]:
                b.falla("md %s: patron repetido %r" % (sec, patron))
            md[sec][patron] = om
    for nombre in ('G4', 'G5'):
        js = {c: list(f) for c, f in datos[nombre].items()}
        if set(js) != set(md[nombre]):
            b.falla("%s: claves distintas entre md y json: %s" % (nombre, sorted(set(js) ^ set(md[nombre]))))
        for c in js:
            if c in md[nombre] and js[c] != md[nombre][c]:
                b.falla("%s clave %r: fila md %s distinta de json %s" % (nombre, c, md[nombre][c], js[c]))
    return b, "filas md G4 %d, G5 %d comparadas con el json" % (len(md['G4']), len(md['G5']))


# ---------------------------------------------------------------------------
# Geometria desde un patron de fusiones (puntos 0..k-1)
# ---------------------------------------------------------------------------

def geometria_desde_patron(rng, k, patron, p_fant, nlib_max):
    pos_ar = {}
    nn = 0
    for f in sorted(patron, key=lambda f: sorted(f)):
        x = 'x%d' % nn
        nn += 1
        for e in f:
            pos_ar[e] = x
    for e in aristas_de(k):
        if e in pos_ar:
            continue
        if rng.random() < p_fant:
            pos_ar[e] = None
        else:
            pos_ar[e] = 'x%d' % nn
            nn += 1
    rl_pos = {frozenset(e): x for e, x in pos_ar.items()}
    geom, libres = armar_geom(k, rl_pos, rng.randint(0, nlib_max))
    return geom, libres


def omega_desde_fila(geom, fila, sigma):
    """Traduce cada token de la fila a la posicion real. Verifica que los pares fusionados coincidan."""
    om = []
    for tok in fila:
        ps = {geom.pos(sigma[i - 1], sigma[j - 1]) for (i, j) in tok}
        if len(ps) != 1:
            raise ValueError("token %s sin posicion unica en la geometria" % (tok,))
        om.append(next(iter(ps)))
    return om


def armar_pesos(rng, geom, aR_por_punto, aL=None):
    a = dict(aL if aL is not None else pesos_L(rng, geom.L))
    for p, w in aR_por_punto.items():
        a[p] = w
    return a


# ---------------------------------------------------------------------------
# Bloque 3: Teorema T
# ---------------------------------------------------------------------------

def bloque3(rng):
    b = Bloque('3')
    casos = 0
    con_fant = 0
    con_lib = 0
    for _ in range(1500):
        k = rng.randint(3, 7)
        geom, libres = geometria_desde_patron(rng, k, frozenset(), 0.2, 3)
        if not geom.valida():
            b.falla("geometria invalida k=%d" % k)
            continue
        casos += 1
        if any(isinstance(geom.pos(i, j), tuple) for i, j in aristas_de(k)):
            con_fant += 1
        if libres:
            con_lib += 1
        aR = pesos_R(rng, k)
        a = armar_pesos(rng, geom, dict(enumerate(aR)))
        r1 = rng.randrange(k)
        resto = [x for x in range(k) if x != r1]
        rng.shuffle(resto)
        resto.sort(key=lambda x: -aR[x])
        sigma = [r1] + resto
        fila = fila_T(k)
        om = omega_desde_fila(geom, fila, sigma)
        om = insertar_libres(rng, om, libres)
        okF, det = chequear_F(geom, sigma, om, a)
        okL4, _ = pila(geom, sigma, om, a)
        if not okF:
            b.falla("Teorema T: (F) falla k=%d sigma=%s pesos=%s detalle=%s" % (k, sigma, [a[p] for p in sigma], det))
        if not okL4:
            b.falla("Teorema T: Lema 4 falla k=%d sigma=%s pesos=%s" % (k, sigma, [a[p] for p in sigma]))
    if casos < 600:
        b.falla("menos de 600 casos")
    return b, "casos %d (con fantasmas %d, con puntos libres %d)" % (casos, con_fant, con_lib)


# ---------------------------------------------------------------------------
# Bloque 5: instancias numericas e ideales
# ---------------------------------------------------------------------------

def instancia_aleatoria(rng, tipo, tablas, p_fant=0.2):
    if tipo == 'T':
        k = rng.randint(3, 7)
    elif tipo == 'G4':
        k = 4
    else:
        k = 5
    patron = frozenset() if tipo == 'T' else rng.choice(patrones_de(k))
    aR = pesos_R(rng, k)
    tie = [rng.random() for _ in range(k)]
    orden = sorted(range(k), key=lambda x: (-aR[x], tie[x]))
    if tipo == 'T':
        r1 = rng.randrange(k)
    elif tipo == 'G4':
        r1 = regla_G4(orden, patron)
    else:
        r1 = regla_G5(orden, patron)
    sigma = [r1] + [x for x in orden if x != r1]
    clave = traducir(patron, sigma)
    if tipo == 'T':
        fila = fila_T(k)
        if k in tablas:
            esperada = tablas[k][frozenset()][1]
            if esperada != fila:
                raise ValueError("la fila vacia de la tabla no es el orden del Teorema T (k=%d)" % k)
        nombre = ''
    else:
        if clave not in tablas[k]:
            raise ValueError("patron fuera de tabla")
        nombre, fila, _ = tablas[k][clave][0], tablas[k][clave][1], None
    geom, libres = geometria_desde_patron(rng, k, patron, p_fant, 3)
    if not geom.valida():
        raise ValueError("geometria invalida")
    a = armar_pesos(rng, geom, dict(enumerate(aR)))
    om = omega_desde_fila(geom, fila, sigma)
    om = insertar_libres(rng, om, libres)
    return geom, a, sigma, om, k, nombre, patron


def T_polinomio(j):
    return (j + 1) * (j + 2) // 2 if j >= 0 else 0


def h_cerrada(geom, a):
    n = sum(a[p] for p in geom.puntos)
    rectas = geom.todas_las_rectas()
    grado = Counter()
    for ln in rectas:
        for p in ln:
            grado[p] += 1
    res = []
    for t in range(0, n - 2):
        v = T_polinomio(t)
        for ln in rectas:
            v -= T_polinomio(t - n + sum(a[p] for p in ln))
        for p in geom.puntos:
            v += (grado[p] - 1) * T_polinomio(t - n + a[p])
        res.append(v)
    return res


def poly_suma(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def poly_mul_geom(p, a):
    """Multiplica por [a]_y = 1 + y + ... + y^(a-1)."""
    res = [0] * (len(p) + a - 1) if p else []
    for i, c in enumerate(p):
        if c:
            for j in range(a):
                res[i + j] += c
    return res


def escalera_hilbert(pesos):
    W = sum(pesos)
    cs = cortes(pesos)
    cuenta = Counter()
    for y in range(W):
        xmax = 0
        for c in cs:
            if y < c:
                xmax = max(xmax, W - c)
        for x in range(xmax):
            cuenta[x + y] += 1
    if not cuenta:
        return []
    return [cuenta.get(t, 0) for t in range(max(cuenta) + 1)]


def h_borrado(geom, a, rng):
    """H_N(y) por borrado-contraccion."""

    def colineal(S):
        if len(S) <= 2:
            return True
        Ss = set(S)
        return any(Ss <= ln for ln in geom.lineas)

    def H(S):
        if colineal(S):
            return []
        p = S[rng.randrange(len(S))]
        grupos = {}
        for q in S:
            if q != p:
                grupos.setdefault(geom.recta(p, q), []).append(q)
        pesos = [sum(a[q] for q in mem) for mem in grupos.values()]
        rng.shuffle(pesos)
        parte1 = poly_mul_geom(escalera_hilbert(pesos), a[p])
        resto = [q for q in S if q != p]
        parte2 = [0] * a[p] + H(resto)
        return poly_suma(parte1, parte2)

    res = H(list(geom.puntos))
    while res and res[-1] == 0:
        res.pop()
    return res


def ideal_gamma(etapas, a_sigma, n):
    gam = set()
    C = 0
    k = len(a_sigma)
    for s in range(k):
        Cs = C + a_sigma[s]
        Ms = n - Cs
        if sum(etapas[s]) != Ms:
            raise ValueError("masa de etapa distinta de M_s")
        for l in cortes(etapas[s]):
            for x in range(Ms - l):
                for y in range(C, Cs):
                    for z in range(l):
                        gam.add((x, y, z))
        C = Cs
    return gam


def verificar_ideal(b, rng, geom, a, sigma, om, etiqueta):
    okL4, etapas = pila(geom, sigma, om, a)
    if not okL4:
        b.falla("ideal %s: Lema 4 falla" % etiqueta)
        return
    n = sum(a[p] for p in geom.puntos)
    gam = ideal_gamma(etapas, [a[p] for p in sigma], n)
    for (x, y, z) in gam:
        if (x > 0 and (x - 1, y, z) not in gam) or (y > 0 and (x, y - 1, z) not in gam) \
                or (z > 0 and (x, y, z - 1) not in gam):
            b.falla("ideal %s: no es ideal de orden" % etiqueta)
            return
    hil = Counter()
    for (x, y, z) in gam:
        hil[x + y + z] += 1
        if (x + 1, y, z) not in gam and (x, y + 1, z) not in gam and (x, y, z + 1) not in gam:
            if x + y + z != n - 3:
                b.falla("ideal %s: maximal (%d,%d,%d) de grado %d, se esperaba %d" % (etiqueta, x, y, z, x + y + z, n - 3))
                return
    if gam and max(hil) > n - 3:
        b.falla("ideal %s: hay elementos de grado mayor que a(N)-3" % etiqueta)
        return
    h_gam = [hil.get(t, 0) for t in range(n - 2)]
    h1 = h_cerrada(geom, a)
    h2 = h_borrado(geom, a, rng)
    h2p = h2 + [0] * (n - 2 - len(h2))
    if len(h2) > n - 2:
        b.falla("ideal %s: H por borrado-contraccion tiene grado mayor que a(N)-3" % etiqueta)
        return
    if h_gam != h1:
        b.falla("ideal %s: Hilbert(Gamma) %s distinta de la formula cerrada %s (pesos=%s)" % (
            etiqueta, h_gam, h1, [a[p] for p in sigma]))
    if h1 != h2p:
        b.falla("ideal %s: formula cerrada %s distinta de borrado-contraccion %s" % (etiqueta, h1, h2p))
    if h_gam != h2p:
        b.falla("ideal %s: Hilbert(Gamma) %s distinta de borrado-contraccion %s" % (etiqueta, h_gam, h2p))


def bloque5a(rng, tablas):
    b = Bloque('5a')
    cuenta = Counter()
    empates = 0
    for tipo, cantidad in (('T', 1000), ('G4', 1000), ('G5', 1000)):
        for _ in range(cantidad):
            try:
                geom, a, sigma, om, k, nombre, patron = instancia_aleatoria(rng, tipo, tablas)
            except Exception as e:
                b.falla("%s: excepcion al armar la instancia: %r" % (tipo, e))
                continue
            cuenta[tipo] += 1
            ws = [a[p] for p in sigma]
            if len(set(ws)) < len(ws):
                empates += 1
            okF, det = chequear_F(geom, sigma, om, a)
            okL4, _ = pila(geom, sigma, om, a)
            if not okF:
                b.falla("%s: (F) falla fila %r sigma=%s pesos=%s detalle=%s" % (tipo, nombre, sigma, ws, det))
            if not okL4:
                b.falla("%s: Lema 4 falla fila %r sigma=%s pesos=%s" % (tipo, nombre, sigma, ws))
    total = sum(cuenta.values())
    if total < 2000:
        b.falla("menos de 2000 instancias")
    return b, "instancias %d (T %d, G4 %d, G5 %d), con empates de pesos %d" % (
        total, cuenta['T'], cuenta['G4'], cuenta['G5'], empates)


def instancia_ideal(rng, k, patron, fila, tope=36):
    # el patron de las tablas usa indices 1..k de sigma; la geometria usa puntos 0..k-1
    patron = frozenset(frozenset((e[0] - 1, e[1] - 1) for e in f) for f in patron)
    for intento in range(400):
        p_fant = min(0.9, 0.2 + 0.01 * intento)
        geom, libres = geometria_desde_patron(rng, k, patron, p_fant, 2)
        a1 = rng.randint(1, 4)
        resto = sorted((rng.randint(1, 3) for _ in range(k - 1)), reverse=True)
        aR = {0: a1}
        for i, w in enumerate(resto):
            aR[i + 1] = w
        aL = {x: rng.randint(1, 2) if rng.random() < 0.8 else 1 for x in geom.L}
        a = dict(aL)
        a.update(aR)
        if sum(a[p] for p in geom.puntos) <= tope and geom.valida():
            sigma = list(range(k))
            om = insertar_libres(rng, omega_desde_fila(geom, fila, sigma), libres)
            return geom, a, sigma, om
    raise ValueError("no se pudo armar una instancia chica")


def bloque5b(rng, tablas):
    b = Bloque('5b')
    total = 0
    por_fila = Counter()
    for k in (4, 5):
        for patron, (clave, fila, _) in tablas[k].items():
            for _ in range(4):
                try:
                    geom, a, sigma, om = instancia_ideal(rng, k, patron, fila)
                except Exception as e:
                    b.falla("fila G%d %r: %r" % (k, clave, e))
                    continue
                verificar_ideal(b, rng, geom, a, sigma, om, "G%d[%s]" % (k, clave))
                por_fila[(k, clave)] += 1
                total += 1
    for k in (3, 4, 5, 6):
        for _ in range(12):
            fila = fila_T(k)
            try:
                geom, a, sigma, om = instancia_ideal(rng, k, frozenset(), fila)
            except Exception as e:
                b.falla("T k=%d: %r" % (k, e))
                continue
            verificar_ideal(b, rng, geom, a, sigma, om, "T%d" % k)
            total += 1
    if total < 150:
        b.falla("menos de 150 ideales: %d" % total)
    if por_fila and min(por_fila.values()) < 3:
        b.falla("alguna fila tiene menos de 3 ideales")
    return b, "ideales %d (filas cubiertas %d, minimo por fila %d)" % (
        total, len(por_fila), min(por_fila.values()) if por_fila else 0)


# ---------------------------------------------------------------------------
# Bloques 6 y 7: certificados de posicion general (k = 6 y k = 7)
# ---------------------------------------------------------------------------

def cargar_cert(nombre):
    ruta = os.path.join(AQUI, nombre)
    if nombre.endswith('.gz'):
        fh = gzip.open(ruta, 'rt', encoding='utf-8')
    else:
        fh = open(ruta, encoding='utf-8')
    with fh:
        d = json.load(fh)
    rectas = [tuple(sorted(r)) for r in d['rectas']]
    clases = []
    for clave, v in d['clases'].items():
        fus = json.loads(clave)
        patron = frozenset(frozenset(tuple(sorted(l)) for l in f) for f in fus)
        clases.append({'clave': clave, 'patron': patron, 'host': list(v['anfitrion']),
                       'filas': [(tuple(s), tuple(o)) for s, o in v['filas']], 'sin': v['sin']})
    return {'k': d['k'], 'rectas': rectas, 'clases': clases,
            'idx': {r: i for i, r in enumerate(rectas)}}


def patrones_gp(k):
    """Patrones con a lo sumo 2 fusiones de 2 o 3 rectas disjuntas dos a dos."""
    ar = aristas_de(k)
    fus = []
    for tam in (2, 3):
        for cj in itertools.combinations(ar, tam):
            pts = [x for e in cj for x in e]
            if len(set(pts)) == len(pts):
                fus.append(frozenset(cj))
    res = [frozenset()]
    res += [frozenset((f,)) for f in fus]
    for f, g in itertools.combinations(fus, 2):
        if not (f & g):
            res.append(frozenset((f, g)))
    return res


def imagen_patron(patron, g):
    return frozenset(frozenset(tuple(sorted((g[a], g[b]))) for (a, b) in f) for f in patron)


def grupos_host(host):
    gr = {}
    for li, h in enumerate(host):
        gr.setdefault(h, []).append(li)
    return gr


def preparar_cert(cert):
    """Calcula orbita, estabilizador y mapa de cobertura de cada clase."""
    k = cert['k']
    perms = list(itertools.permutations(range(k)))
    cert['perms'] = perms
    for c in cert['clases']:
        orb = set()
        stab = []
        for g in perms:
            im = imagen_patron(c['patron'], g)
            orb.add(im)
            if im == c['patron']:
                stab.append(g)
        c['orbita'] = orb
        c['stab'] = stab
        mp = {}
        for fi, (sigma, omega) in enumerate(c['filas']):
            for g in stab:
                s2 = tuple(g[x] for x in sigma)
                for p in range(k):
                    resto = list(s2[1:])
                    resto.insert(p, s2[0])
                    mp.setdefault(tuple(resto), (fi, g))
        c['cob'] = mp


def fila_gp_tokens(rectas, host, sigma, omega):
    k = len(sigma)
    gr = grupos_host(host)
    if sorted(omega) != sorted(gr) or sorted(sigma) != list(range(k)):
        return None
    inv = {p: i + 1 for i, p in enumerate(sigma)}
    toks = []
    for h in omega:
        toks.append(tuple(sorted((min(inv[a], inv[b]), max(inv[a], inv[b]))
                                 for a, b in (rectas[li] for li in gr[h]))))
    return toks


def verificar_fila_gp(rectas, patron, host, sigma, omega):
    toks = fila_gp_tokens(rectas, host, sigma, omega)
    if toks is None:
        return ["omega o sigma no son permutaciones completas"]
    fus_host = frozenset(frozenset(rectas[li] for li in lis) for lis in grupos_host(host).values() if len(lis) > 1)
    errs = []
    if fus_host != patron:
        errs.append("los anfitriones no describen el patron de la clase")
    errs += verificar_fila_simb(len(sigma), traducir(patron, sigma), toks)
    return errs


def transportar_fila(rectas, idx_recta, host, sigma, omega, g):
    gr = grupos_host(host)
    sigma2 = tuple(g[x] for x in sigma)
    omega2 = []
    for h in omega:
        imgs = {host[idx_recta[tuple(sorted((g[rectas[li][0]], g[rectas[li][1]])))]] for li in gr[h]}
        if len(imgs) != 1:
            return None
        omega2.append(next(iter(imgs)))
    if len(set(omega2)) != len(omega2):
        return None
    return sigma2, tuple(omega2)


def bloque_gp_a(cert, n_filas, n_sin):
    b = Bloque('gp_a')
    k = cert['k']
    if cert['rectas'] != aristas_de(k):
        b.falla("las rectas del certificado no son los pares en orden lexicografico")
    total = 0
    sin = 0
    por = []
    for c in cert['clases']:
        por.append(len(c['filas']))
        sin += c['sin']
        for sigma, omega in c['filas']:
            total += 1
            for er in verificar_fila_gp(cert['rectas'], c['patron'], c['host'], sigma, omega):
                b.falla("clase %s fila %s %s: %s" % (c['clave'], sigma, omega, er))
    if total != n_filas:
        b.falla("filas %d, se esperaban %d" % (total, n_filas))
    if sin != n_sin:
        b.falla("camaras sin fila %d, se esperaban %d" % (sin, n_sin))
    return b, "clases %d, filas %d, camaras sin fila %d (por clase %s)" % (len(cert['clases']), total, sin, por)


def leer_clases_md_g6():
    ruta = os.path.join(AQUI, 'RESULTADO_4.md')
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding='utf-8') as fh:
        txt = fh.read()
    ini = txt.find('## 6 bis')
    fin = txt.find('## 6 ter')
    if fin < 0:
        fin = txt.find('## 7.')
    res = []
    for ln in txt[ini:fin].split('\n'):
        cols = ln.split('|')
        if not ln.startswith('|') or len(cols) < 5:
            continue
        c1 = cols[1].strip()
        if c1.startswith('sin fusiones'):
            res.append((frozenset(), int(cols[3].strip().replace('.', ''))))
        elif c1.startswith('`{'):
            fus = re.findall(r'\{([^}]*)\}', c1)
            pat = frozenset(frozenset((int(t[0]), int(t[1])) for t in x.replace(',', ' ').split()) for x in fus)
            res.append((pat, int(cols[3].strip().replace('.', ''))))
    return res


def clave_a_orden(clave):
    return tuple(int(x) for x in re.findall(r'\d+', clave))


def bloque_gp_b(rng, cert, n_pat, n_clases, exc=None, md6=False):
    """exc: dict {'camaras': [ordenes]} de las camaras sin fila (clase excepcional)."""
    b = Bloque('gp_b')
    k = cert['k']
    clases = cert['clases']
    nord = len(cert['perms'])
    todos = set(patrones_gp(k))
    if len(todos) != n_pat:
        b.falla("patrones enumerados %d, se esperaban %d" % (len(todos), n_pat))
    cubierto = {}
    orbitas = []
    for ci, c in enumerate(clases):
        orbitas.append(len(c['orbita']))
        if c['patron'] not in todos:
            b.falla("el representante %s no esta en la enumeracion" % c['clave'])
        for p in c['orbita']:
            if p in cubierto and cubierto[p] != ci:
                b.falla("un patron pertenece a dos clases: %s y %s" % (clases[cubierto[p]]['clave'], c['clave']))
            cubierto[p] = ci
    if set(cubierto) != todos:
        b.falla("las clases no cubren los patrones: faltan %d, sobran %d" % (len(todos - set(cubierto)), len(set(cubierto) - todos)))
    if len(clases) != n_clases:
        b.falla("clases %d, se esperaban %d" % (len(clases), n_clases))
    stabs = []
    cob_ok = 0
    sin_cubrir = 0
    for ci, c in enumerate(clases):
        stab = c['stab']
        stabs.append(len(stab))
        if len(stab) * orbitas[ci] != nord:
            b.falla("clase %s: |Stab|*|orbita| = %d" % (c['clave'], len(stab) * orbitas[ci]))
        faltan = set(cert['perms']) - set(c['cob'])
        if c['sin'] == 0:
            if faltan:
                b.falla("clase %s: las filas cubren %d de %d ordenes" % (c['clave'], nord - len(faltan), nord))
            else:
                cob_ok += 1
        else:
            if exc is None:
                b.falla("clase %s declara camaras sin fila y no hay lista de camaras" % c['clave'])
                continue
            orbs = []
            union = set()
            for o in exc['camaras']:
                orb = {tuple(g[x] for x in o) for g in stab}
                orbs.append(orb)
                union |= orb
            distintas = all(not (orbs[i] & orbs[j]) for i in range(len(orbs)) for j in range(i + 1, len(orbs)))
            if not distintas:
                b.falla("las camaras excepcionales no son de orbitas distintas")
            if len(exc['camaras']) != c['sin']:
                b.falla("clase %s: sin=%d pero hay %d camaras listadas" % (c['clave'], c['sin'], len(exc['camaras'])))
            if faltan != union:
                b.falla("clase %s: faltan %d ordenes y las orbitas de las camaras suman %d (diferencia simetrica %d)" % (
                    c['clave'], len(faltan), len(union), len(faltan ^ union)))
            sin_cubrir = len(faltan)
            if faltan == union and distintas:
                cob_ok += 1
        # el estabilizador transporta las filas
    tests = 0
    for ci, c in enumerate(clases):
        for _ in range(40):
            fi = rng.randrange(len(c['filas']))
            g = rng.choice(c['stab'])
            sigma, omega = c['filas'][fi]
            tr = transportar_fila(cert['rectas'], cert['idx'], c['host'], sigma, omega, g)
            tests += 1
            if tr is None:
                b.falla("clase %s: la fila %d transportada por %s no es una fila (anfitriones)" % (c['clave'], fi, g))
                continue
            for er in verificar_fila_gp(cert['rectas'], c['patron'], c['host'], tr[0], tr[1]):
                b.falla("clase %s: fila %d transportada por %s: %s" % (c['clave'], fi, g, er))
    cruce = "sin cruce con el .md"
    if md6:
        md = leer_clases_md_g6()
        if md is not None:
            cruce = "cruce con el .md"
            if len(md) != n_clases:
                b.falla("el .md lista %d clases" % len(md))
            for pat, n in md:
                ci = cubierto.get(pat)
                if ci is None:
                    b.falla("clase del .md fuera de los patrones: %s" % sorted(map(sorted, pat)))
                elif len(clases[ci]['filas']) != n:
                    b.falla("clase del .md %s: texto dice %d filas, certificado %d" % (sorted(map(sorted, pat)), n, len(clases[ci]['filas'])))
            if len({cubierto.get(p) for p, _ in md}) != n_clases:
                b.falla("las clases del .md no son clases distintas")
    return b, ("patrones %d, clases %d (orbitas %s), |estabilizador| %s, clases con cobertura completa de %d ordenes %d/%d "
               "(ordenes sin cubrir %d), transportes %d; %s" % (
                   len(todos), len(clases), sorted(orbitas), stabs, nord, cob_ok, len(clases), sin_cubrir, tests, cruce))


# ---------------------------------------------------------------------------
# Instancias con pila real (k = 6 y 7)
# ---------------------------------------------------------------------------

def formas_cono(rectas, host, sigma, omega, k):
    """Formas lineales enteras (sobre los pesos de los puntos 0..k-1) cuyo signo >= 0 define el cono (F)."""
    idxom = {h: i for i, h in enumerate(omega)}
    posl = {rectas[li]: idxom[host[li]] for li in range(len(rectas))}
    formas = set()
    for s in range(k - 1):
        for j in range(len(omega) + 1):
            c = [0] * k
            for t in range(s + 1, k):
                if posl[tuple(sorted((sigma[s], sigma[t])))] < j:
                    c[sigma[t]] += 1
            for t in range(s + 2, k):
                if posl[tuple(sorted((sigma[s + 1], sigma[t])))] < j:
                    c[sigma[t]] -= 1
            e = [-x for x in c]
            e[sigma[s + 1]] += 1
            for f in (c, e):
                if any(f):
                    formas.add(tuple(f))
    return sorted(formas)


def en_cono(formas, w):
    return all(sum(c * x for c, x in zip(f, w)) >= 0 for f in formas)


def preparar_extra(cert, sub):
    """Prepara las camaras excepcionales: formas de cada pareja y orbitas."""
    k = cert['k']
    ci = [i for i, c in enumerate(cert['clases']) if c['sin'] > 0][0]
    c = cert['clases'][ci]
    cams = {}
    for clave, parejas in sub['camaras'].items():
        o = clave_a_orden(clave)
        lista = []
        for sigma, omega in parejas:
            lista.append((tuple(sigma), tuple(omega), formas_cono(cert['rectas'], sub['anfitrion'], tuple(sigma), tuple(omega), k)))
        cams[o] = lista
    orb = {}
    for o in cams:
        for g in c['stab']:
            orb.setdefault(tuple(g[x] for x in o), (o, g))
    return {'ci': ci, 'cams': cams, 'orbita': orb, 'host': sub['anfitrion']}


def instancia_gp(rng, cert, extra, chico=False, tope=44, forzar=None):
    """Arma una instancia real. forzar = (indice de clase, orden estricto de los puntos del representante)."""
    k = cert['k']
    rectas = cert['rectas']
    idx_recta = cert['idx']
    clases = cert['clases']
    if forzar is None:
        ci = rng.randrange(len(clases))
    else:
        ci = forzar[0]
    c = clases[ci]
    pi = list(range(k))
    rng.shuffle(pi)                       # punto del representante -> punto real
    pinv = [0] * k
    for x, y in enumerate(pi):
        pinv[y] = x
    patron_real = imagen_patron(c['patron'], pi)
    for intento in range(400):
        p_fant = 0.2 if not chico else min(0.9, 0.2 + 0.01 * intento)
        geom, libres = geometria_desde_patron(rng, k, patron_real, p_fant, 2)
        if not geom.valida():
            raise ValueError("geometria invalida")
        if chico:
            vals = sorted((rng.randint(1, 3) for _ in range(k)), reverse=True)
            a = {x: rng.choice((1, 1, 1, 2)) for x in geom.L}
        else:
            vals = sorted(pesos_R(rng, k), reverse=True)
            a = dict(pesos_L(rng, geom.L))
        if forzar is None:
            orden_real = list(range(k))
            rng.shuffle(orden_real)
        else:
            orden_real = [pi[x] for x in forzar[1]]
        for pos_, p in enumerate(orden_real):
            a[p] = vals[pos_]
        if chico and sum(a[p] for p in geom.puntos) > tope:
            continue
        break
    else:
        raise ValueError("no se pudo armar una instancia chica")
    orden_rep = tuple(pinv[x] for x in orden_real)
    ref = c['cob'].get(orden_rep)
    exc = False
    if ref is not None:
        fi, g = ref
        sigma, omega = c['filas'][fi]
        host = c['host']
    else:
        if extra is None or ci != extra['ci'] or orden_rep not in extra['orbita']:
            raise ValueError("orden sin fila y fuera de las orbitas excepcionales")
        o, g = extra['orbita'][orden_rep]
        w = [0] * k
        wp = [a[pi[x]] for x in range(k)]          # pesos en el etiquetado del representante
        for x in range(k):
            w[x] = wp[g[x]]                         # w'[g(x)] = w[x]
        sel = None
        for sigma, omega, formas in extra['cams'][o]:
            if en_cono(formas, w):
                sel = (sigma, omega)
                break
        if sel is None:
            raise ValueError("ninguna pareja de g7_sub contiene al peso %s en la camara %s" % (w, o))
        sigma, omega = sel
        host = extra['host']
        exc = True
    tr = transportar_fila(rectas, idx_recta, host, sigma, omega, g)
    if tr is None:
        raise ValueError("transporte invalido")
    sig_rep, om_rep = tr
    sigma_real = [pi[x] for x in sig_rep]
    gr = grupos_host(host)
    om = []
    for h in om_rep:
        ps = {geom.pos(pi[rectas[li][0]], pi[rectas[li][1]]) for li in gr[h]}
        if len(ps) != 1:
            raise ValueError("anfitrion sin posicion unica")
        om.append(next(iter(ps)))
    om = insertar_libres(rng, om, libres)
    return geom, a, sigma_real, om, ci, exc


def bloque_gp_c(rng, cert, extra, n, n_exc):
    b = Bloque('gp_c')
    k = cert['k']
    nclases = len(cert['clases'])
    cuenta = 0
    empates = 0
    fant = 0
    exc_n = 0
    por_clase = Counter()
    plan = [None] * n
    if extra is not None:
        plan += [('exc', i) for i in range(n_exc)]
    for p in plan:
        try:
            if p is None:
                geom, a, sigma, om, ci, exc = instancia_gp(rng, cert, extra)
            else:
                o = rng.choice(sorted(extra['cams']))
                g0 = rng.choice(cert['clases'][extra['ci']]['stab'])
                orden = tuple(g0[x] for x in o)
                geom, a, sigma, om, ci, exc = instancia_gp(rng, cert, extra, forzar=(extra['ci'], orden))
        except Exception as e:
            b.falla("excepcion al armar la instancia: %r" % (e,))
            continue
        cuenta += 1
        por_clase[ci] += 1
        if exc:
            exc_n += 1
        ws = [a[p] for p in sigma]
        if len(set(a[p] for p in range(k))) < k:
            empates += 1
        if any(isinstance(x, tuple) for x in om):
            fant += 1
        okF, det = chequear_F(geom, sigma, om, a)
        okL4, _ = pila(geom, sigma, om, a)
        if not okF:
            b.falla("clase %d: (F) falla sigma=%s pesos=%s detalle=%s" % (ci, sigma, ws, det))
        if not okL4:
            b.falla("clase %d: Lema 4 falla sigma=%s pesos=%s" % (ci, sigma, ws))
    if len(por_clase) != nclases:
        b.falla("no se tocaron todas las clases")
    return b, "instancias %d (con empates %d, con fantasmas %d, en camaras excepcionales %d, minimo por clase %d)" % (
        cuenta, empates, fant, exc_n, min(por_clase.values()) if por_clase else 0)


def bloque_gp_d(rng, cert, extra, n, n_exc, tope):
    b = Bloque('gp_d')
    cuenta = 0
    exc_n = 0
    mx = 0
    plan = [None] * n + ([('exc', i) for i in range(n_exc)] if extra is not None else [])
    for p in plan:
        try:
            if p is None:
                geom, a, sigma, om, ci, exc = instancia_gp(rng, cert, extra, chico=True, tope=tope)
            else:
                o = rng.choice(sorted(extra['cams']))
                g0 = rng.choice(cert['clases'][extra['ci']]['stab'])
                orden = tuple(g0[x] for x in o)
                geom, a, sigma, om, ci, exc = instancia_gp(rng, cert, extra, chico=True, tope=tope,
                                                           forzar=(extra['ci'], orden))
        except Exception as e:
            b.falla("excepcion al armar la instancia chica: %r" % (e,))
            continue
        cuenta += 1
        exc_n += 1 if exc else 0
        mx = max(mx, sum(a[x] for x in geom.puntos))
        verificar_ideal(b, rng, geom, a, sigma, om, "k=%d[clase %d%s]" % (cert['k'], ci, ' exc' if exc else ''))
    if cuenta < n + n_exc:
        b.falla("menos ideales que los pedidos")
    return b, "ideales %d (de camaras excepcionales %d, a(N) maximo %d)" % (cuenta, exc_n, mx)


# ---------------------------------------------------------------------------
# Bloque 7c: camaras excepcionales (z3 y metodo exacto propio)
# ---------------------------------------------------------------------------

def restricciones_camara(o):
    """a[o_0] >= a[o_1] >= ... >= a[o_{k-1}], mas positividad (aparte)."""
    k = len(o)
    res = []
    for i in range(k - 1):
        c = [0] * k
        c[o[i]] = 1
        c[o[i + 1]] = -1
        res.append(tuple(c))
    return res


def bloque_7c_z3(extra, k):
    b = Bloque('7c1')
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        import z3
    res = []
    for o, parejas in sorted(extra['cams'].items(), reverse=True):
        t = time.time()
        s = z3.Solver()
        a = [z3.Real('a%d' % i) for i in range(k)]
        for x in a:
            s.add(x > 0)
        for c in restricciones_camara(o):
            s.add(z3.Sum([c[i] * a[i] for i in range(k) if c[i]]) >= 0)
        for sigma, omega, formas in parejas:
            s.add(z3.Or([z3.Sum([f[i] * a[i] for i in range(k) if f[i]]) < 0 for f in formas]))
        r = s.check()
        res.append("%s:%s(%d conos, %.1f s)" % (''.join(map(str, o)), r, len(parejas), time.time() - t))
        if str(r) != 'unsat':
            b.falla("camara %s: z3 responde %s, se esperaba unsat" % (o, r))
    return b, "z3 " + "; ".join(res)


def lp_factible(restr, nv):
    """Factibilidad exacta de {restr}, variables >= 0. restr: (coef, '<=' o '>=', rhs). Simplex de fase I con Bland."""
    A, sen, rhs = [], [], []
    for c, s, r in restr:
        if r < 0:
            c = [-x for x in c]
            r = -r
            s = '>=' if s == '<=' else '<='
        A.append([Fraction(x) for x in c])
        sen.append(s)
        rhs.append(Fraction(r))
    m = len(A)
    na = sum(1 for s in sen if s == '>=')
    if na == 0:
        return True
    ncols = nv + m + na
    T = []
    base = []
    ai = 0
    for i in range(m):
        fila = A[i] + [Fraction(0)] * (m + na) + [rhs[i]]
        if sen[i] == '<=':
            fila[nv + i] = Fraction(1)
            base.append(nv + i)
        else:
            fila[nv + i] = Fraction(-1)
            fila[nv + m + ai] = Fraction(1)
            base.append(nv + m + ai)
            ai += 1
        T.append(fila)
    costo = [Fraction(0)] * nv + [Fraction(0)] * m + [Fraction(1)] * na
    # costos reducidos y valor objetivo
    red = [costo[j] for j in range(ncols)]
    val = Fraction(0)
    for i in range(m):
        if base[i] >= nv + m:
            for j in range(ncols):
                red[j] -= T[i][j]
            val += T[i][ncols]
    while True:
        ent = -1
        for j in range(ncols):
            if red[j] < 0:
                ent = j
                break
        if ent < 0:
            break
        sal = -1
        mejor = None
        for i in range(m):
            if T[i][ent] > 0:
                q = T[i][ncols] / T[i][ent]
                if mejor is None or q < mejor or (q == mejor and base[i] < base[sal]):
                    mejor = q
                    sal = i
        if sal < 0:
            break  # no acotado: imposible en fase I
        p = T[sal][ent]
        T[sal] = [x / p for x in T[sal]]
        for i in range(m):
            if i != sal and T[i][ent] != 0:
                f = T[i][ent]
                T[i] = [x - f * y for x, y in zip(T[i], T[sal])]
        f = red[ent]
        red = [x - f * y for x, y in zip(red, T[sal][:ncols])]
        val += f * T[sal][ncols]
        base[sal] = ent
    return val == 0


def restr_forma(f, sentido):
    """Forma f sobre a = 1 + y (y >= 0), homogenea. sentido: 'ge0' o 'lt0' (escalado a f <= -1)."""
    s = sum(f)
    if sentido == 'ge0':
        return (list(f), '>=', -s)
    return (list(f), '<=', -1 - s)


def cubierto_exacto(o, parejas, k, t_max):
    """Decide si la camara queda dentro de la union de los conos. Ramifica sobre las formas violadas."""
    base = [restr_forma(c, 'ge0') for c in restricciones_camara(o)]
    conos = []
    for sigma, omega, formas in parejas:
        utiles = []
        vistos = set()
        for f in formas:
            g = 0
            for x in f:
                g = math.gcd(g, abs(x))
            f2 = tuple(x // g for x in f)
            if f2 in vistos:
                continue
            vistos.add(f2)
            # descartar formas que no pueden violarse dentro de la camara
            if lp_factible(base + [restr_forma(f2, 'lt0')], k):
                utiles.append(f2)
        conos.append(utiles)
    conos.sort(key=len)
    nodos = [0]
    t0 = time.time()
    if any(len(c) == 0 for c in conos):
        return 'un cono contiene toda la camara', 0

    def rec(region, i):
        if time.time() - t0 > t_max:
            raise TimeoutError()
        if i == len(conos):
            return False        # punto fuera de todos los conos
        previas = []
        for f in conos[i]:
            r2 = region + previas + [restr_forma(f, 'lt0')]
            nodos[0] += 1
            if lp_factible(r2, k):
                if not rec(r2, i + 1):
                    return False
            previas = previas + [restr_forma(f, 'ge0')]
        return True

    ok = rec(base, 0)
    return ok, nodos[0]


def bloque_7c_exacto(extra, k, t_max=150):
    b = Bloque('7c2')
    res = []
    for o, parejas in sorted(extra['cams'].items(), reverse=True):
        t = time.time()
        try:
            ok, nodos = cubierto_exacto(o, parejas, k, t_max)
        except TimeoutError:
            b.falla("camara %s: tiempo agotado (%d s)" % (o, t_max))
            res.append("%s:TIEMPO" % ''.join(map(str, o)))
            continue
        res.append("%s:%s(%d LP, %.1f s)" % (''.join(map(str, o)), 'cubierta' if ok is True else ok, nodos, time.time() - t))
        if ok is not True and ok != 'un cono contiene toda la camara':
            b.falla("camara %s: el metodo exacto halla un peso fuera de los conos" % (o,))
    return b, "exacto " + "; ".join(res)


def bloque_7c_muestreo(rng, extra, k):
    """Control cruzado: pesos enteros al azar en cada camara caen en algun cono."""
    b = Bloque('7c3')
    n = 0
    for o, parejas in extra['cams'].items():
        for _ in range(3000):
            vals = sorted((rng.choice((1, 2, 3, 5, 8, 13, 100, rng.randint(1, 60))) for _ in range(k)), reverse=True)
            w = [0] * k
            for i, p in enumerate(o):
                w[p] = vals[i]
            n += 1
            if not any(en_cono(f, w) for _, _, f in parejas):
                b.falla("peso %s de la camara %s fuera de todos los conos" % (w, o))
    return b, "pesos muestreados %d dentro de los conos" % n


# ---------------------------------------------------------------------------
# Principal
# ---------------------------------------------------------------------------

def main():
    t0 = time.time()
    tablas, datos = cargar_tablas()
    bloques = []

    def correr(nombre, f, *args):
        t = time.time()
        b, desc = f(*args)
        print("[%s] Bloque %s: %s. fallas %d (%.1f s)" % (
            'OK' if b.fallas == 0 else 'FALLA', nombre, desc, b.fallas, time.time() - t))
        for e in b.ejemplos:
            print("    CONTRAEJEMPLO: " + e)
        sys.stdout.flush()
        bloques.append(b)

    correr('1 (Lema de cobertura)', bloque1, random.Random(SEMILLA + 1))
    correr('2 (Lema de fichas)', bloque2, random.Random(SEMILLA + 2))
    correr('3 (Teorema T)', bloque3, random.Random(SEMILLA + 3))
    correr('4a (filas, Lema de camara)', bloque4a, tablas)
    correr('4b (cobertura de reglas)', bloque4b, random.Random(SEMILLA + 4), tablas)
    correr('4c (cruce md y json)', bloque4c, datos)
    correr('5a (instancias, pila real, Lema 4)', bloque5a, random.Random(SEMILLA + 5), tablas)
    correr('5b (ideales 3D explicitos)', bloque5b, random.Random(SEMILLA + 6), tablas)
    c6 = cargar_cert('tabla_gp6.json')
    t = time.time()
    preparar_cert(c6)
    print("(preparacion k=6: %.1f s)" % (time.time() - t))
    correr('6a (G6, filas del certificado, Lema de camara)', bloque_gp_a, c6, 1336, 0)
    correr('6b (G6, patrones, estabilizadores, cobertura)', bloque_gp_b, random.Random(SEMILLA + 7), c6, 1336, 10, None, True)
    correr('6c (G6, instancias numericas, Lema 4)', bloque_gp_c, random.Random(SEMILLA + 8), c6, None, 1200, 0)
    correr('6d (G6, ideales 3D explicitos)', bloque_gp_d, random.Random(SEMILLA + 9), c6, None, 24, 0, 40)
    c7 = cargar_cert('tabla_gp7.json.gz')
    with open(os.path.join(AQUI, 'g7_sub.json'), encoding='utf-8') as fh:
        sub = json.load(fh)
    t = time.time()
    preparar_cert(c7)
    print("(preparacion k=7: %.1f s)" % (time.time() - t))
    extra = preparar_extra(c7, sub)
    exc = {'camaras': sorted(extra['cams'])}
    if extra['host'] != c7['clases'][extra['ci']]['host']:
        print("AVISO: los anfitriones de g7_sub.json difieren de los de la clase excepcional")
    correr('7a (G7, filas del certificado, Lema de camara)', bloque_gp_a, c7, 16482, 4)
    correr('7b (G7, patrones, estabilizadores, cobertura)', bloque_gp_b, random.Random(SEMILLA + 10), c7, 16486, 15, exc, False)
    tamanos = sorted(len(v) for v in sub['camaras'].values())
    print("(camaras excepcionales: %d, parejas por camara %s)" % (len(sub['camaras']), tamanos))
    correr('7c1 (G7, camaras excepcionales, z3)', bloque_7c_z3, extra, 7)
    correr('7c2 (G7, camaras excepcionales, metodo exacto propio)', bloque_7c_exacto, extra, 7)
    correr('7c3 (G7, camaras excepcionales, muestreo)', bloque_7c_muestreo, random.Random(SEMILLA + 11), extra, 7)
    correr('7d (G7, instancias numericas, Lema 4)', bloque_gp_c, random.Random(SEMILLA + 12), c7, extra, 700, 200)
    correr('7e (G7, ideales 3D explicitos)', bloque_gp_d, random.Random(SEMILLA + 13), c7, extra, 20, 6, 44)
    total = sum(b.fallas for b in bloques)
    print("TOTAL fallas %d (%.1f s)" % (total, time.time() - t0))
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
