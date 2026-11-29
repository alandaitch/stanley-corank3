"""Buscador propio de pilas tropicales (general/RESULTADO.md, sección 3.1).

Escrito desde las definiciones. No usa construir.py ni tropical.cpp.
Geometría: m puntos, rectas grandes (tuplas de 3 o más puntos). Palabra: lista de puntos.
Estado: conjunto T de caras (monomios de grado d = n - 3).
Paso: firma monótona sigma en T; cada cara t sube a t + e_sigma(t).
Si el elemento es un punto nuevo, se agregan h_{d+1}(N+e) - |T| caras nuevas sobre la recta tropical.
El paso vale si la clausura por divisores tiene la función de Hilbert H_{N+e}.
Búsqueda completa: retroceso sobre firmas y caras nuevas, memoria de estados fallidos.
"""
import itertools
import time


# ------------------------------------------------------------ vector h propio

def _mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def _div_x_menos_1(p):
    """Cociente exacto de p(x) entre (x - 1). p en orden creciente de grado."""
    n = len(p) - 1
    q = [0] * n
    acc = 0
    for k in range(n, 0, -1):
        acc = p[k] + acc
        q[k - 1] = acc
    assert p[0] + acc == 0, "division no exacta"
    return q


class Geometria:
    def __init__(self, m, rectas):
        self.m = m
        self.rectas = [tuple(sorted(L)) for L in rectas]
        self.recta_de = {}
        for L in self.rectas:
            for x, y in itertools.combinations(L, 2):
                self.recta_de[(x, y)] = self.recta_de[(y, x)] = frozenset(L)
        self._h = {}

    def colineal(self, S):
        S = sorted(S)
        if len(S) <= 2:
            return True
        L = self.recta_de.get((S[0], S[1]))
        if L is None:
            return False
        return all(x in L for x in S)

    def h(self, cuenta):
        """h-vector de la matroide de corrango 3 cuya dual tiene cuenta[p] copias de p.

        T_N(1,x) = (x-1)^(-3) * suma sobre soportes S no colineales de prod (x^a_p - 1).
        h_i es el coeficiente de x^(d-i), con d = n - 3.
        """
        clave = tuple(cuenta)
        if clave in self._h:
            return self._h[clave]
        pts = [p for p in range(self.m) if cuenta[p] > 0]
        n = sum(cuenta)
        tot = [0] * (n + 1)
        for k in range(3, len(pts) + 1):
            for S in itertools.combinations(pts, k):
                if self.colineal(S):
                    continue
                pol = [1]
                for p in S:
                    f = [0] * (cuenta[p] + 1)
                    f[0] = -1
                    f[cuenta[p]] = 1
                    pol = _mul(pol, f)
                for i, c in enumerate(pol):
                    tot[i] += c
        for _ in range(3):
            tot = _div_x_menos_1(tot)
        d = n - 3
        tot = tot + [0] * (d + 1 - len(tot))
        hv = [tot[d - i] for i in range(d + 1)]
        while len(hv) > 1 and hv[-1] == 0:
            hv.pop()
        self._h[clave] = hv
        return hv


# ------------------------------------------------------------ ideales

def hilbert(T):
    """Función de Hilbert de la clausura por divisores de T."""
    vistos = set()
    pila = list(T)
    while pila:
        m = pila.pop()
        if m in vistos:
            continue
        vistos.add(m)
        for k in range(3):
            if m[k]:
                q = list(m)
                q[k] -= 1
                pila.append(tuple(q))
    if not vistos:
        return [], vistos
    D = max(sum(m) for m in vistos)
    c = [0] * (D + 1)
    for m in vistos:
        c[sum(m)] += 1
    return c, vistos


def conteo(T):
    """Función de Hilbert de la clausura de T por columnas: zmax(x, y) y un arreglo de diferencias."""
    if not T:
        return []
    D = max(t[0] + t[1] + t[2] for t in T)
    dif = [0] * (D + 2)
    X = max(t[0] for t in T)
    for x in range(X + 1):
        Ts = [t for t in T if t[0] >= x]
        Y = max(t[1] for t in Ts)
        for y in range(Y + 1):
            zm = max((t[2] for t in Ts if t[1] >= y), default=-1)
            if zm >= 0:
                dif[x + y] += 1
                dif[x + y + zm + 1] -= 1
    c = []
    acc = 0
    for k in range(D + 1):
        acc += dif[k]
        c.append(acc)
    return c


def domina(tp, t, i):
    """tp_i >= t_i y tp_j <= t_j para j distinto de i."""
    return tp[i] >= t[i] and all(tp[j] <= t[j] for j in range(3) if j != i)


def firmas_monotonas(T):
    """Genera todas las firmas monótonas sigma: T -> {0,1,2} (ejes x, y, z)."""
    T = list(T)
    n = len(T)
    # forz[k][i]: caras que quedan forzadas a i si la cara k recibe i
    forz = [[[q for q in range(n) if q != k and domina(T[q], T[k], i)] for i in range(3)]
            for k in range(n)]
    sig = [None] * n

    def asignar(k, i, cambios):
        if sig[k] is not None:
            return sig[k] == i
        sig[k] = i
        cambios.append(k)
        for q in forz[k][i]:
            if not asignar(q, i, cambios):
                return False
        return True

    def rec(k):
        while k < n and sig[k] is not None:
            k += 1
        if k == n:
            yield {T[q]: sig[q] for q in range(n)}
            return
        for i in range(3):
            cambios = []
            if asignar(k, i, cambios):
                yield from rec(k + 1)
            for q in cambios:
                sig[q] = None
    yield from rec(0)


def es_monotona(T, sig):
    for t in T:
        i = sig[t]
        for u in T:
            if u != t and sig[u] != i and domina(u, t, i):
                return False
    return True


def firmas_ordenadas(T, pref=None):
    """Primero la firma heredada del paso anterior (si es monótona), después las constantes, después el resto."""
    T = list(T)
    vistas = set()
    prim = []
    if pref is not None:
        # caras sin firma heredada (caras nuevas del paso anterior) toman cada eje
        faltan = [t for t in T if t not in pref]
        for i in range(3):
            sig = {t: pref.get(t, i) for t in T}
            prim.append(sig)
            if not faltan:
                break
    prim += [{t: i for t in T} for i in range(3)]
    for sig in prim:
        k = tuple(sig[t] for t in T)
        if k not in vistas and es_monotona(T, sig):
            vistas.add(k)
            yield sig
    for sig in firmas_monotonas(T):
        k = tuple(sig[t] for t in T)
        if k not in vistas:
            vistas.add(k)
            yield sig


def firmas_podadas(T, meta, pref=None, reloj=None):
    """Firmas monótonas con poda: la clausura parcial de las caras subidas no supera meta en ningún grado.

    Genera (sig, subidas, clausura, conteo). Es completa: la clausura crece con cada cara asignada.
    """
    T = list(T)
    n = len(T)
    forz = [[[q for q in range(n) if q != k and domina(T[q], T[k], i)] for i in range(3)]
            for k in range(n)]
    sig = [None] * n
    cl = set()
    cnt = [0] * len(meta)
    movidas = set()
    pila_cl = []

    def asignar(k, i, cambios):
        if sig[k] is not None:
            return sig[k] == i
        u = tuple(T[k][j] + (j == i) for j in range(3))
        if u in movidas:
            return False
        sig[k] = i
        movidas.add(u)
        cambios.append((k, u, len(pila_cl)))
        for mm in _divisores_fuera(u, cl):
            cl.add(mm)
            pila_cl.append(mm)
            s_ = sum(mm)
            cnt[s_] += 1
            if cnt[s_] > meta[s_]:
                return False
        for q in forz[k][i]:
            if not asignar(q, i, cambios):
                return False
        return True

    def deshacer(cambios):
        for k, u, marca in reversed(cambios):
            while len(pila_cl) > marca:
                mm = pila_cl.pop()
                cl.discard(mm)
                cnt[sum(mm)] -= 1
            sig[k] = None
            movidas.discard(u)

    def rec(k):
        if reloj is not None:
            reloj()
        while k < n and sig[k] is not None:
            k += 1
        if k == n:
            d = {T[q]: sig[q] for q in range(n)}
            yield d, frozenset(movidas), frozenset(cl), list(cnt)
            return
        ejes = [0, 1, 2]
        if pref is not None and T[k] in pref:
            ejes.remove(pref[T[k]])
            ejes.insert(0, pref[T[k]])
        for i in ejes:
            cambios = []
            if asignar(k, i, cambios):
                yield from rec(k + 1)
            deshacer(cambios)
    yield from rec(0)


def candidatos_nuevos(T, sig, d1):
    """Monomios de grado d1 sobre la recta tropical de sig."""
    out = []
    for x in range(d1 + 1):
        for y in range(d1 + 1 - x):
            tp = (x, y, d1 - x - y)
            ok = True
            for t in T:
                i = sig[t]
                q = list(tp)
                q[i] -= 1
                if q[i] >= 0 and domina(tuple(q), t, i):
                    ok = False
                    break
            if ok:
                out.append(tp)
    return out


# ------------------------------------------------------------ búsqueda

class Limite(Exception):
    pass


class Buscador:
    def __init__(self, geo, limite=None, segundos=None):
        self.g = geo
        self.limite = limite
        self.plazo = time.time() + segundos if segundos else None
        self.nodos = 0
        self.fallidos = set()

    def _reloj(self):
        if self.plazo is not None and time.time() > self.plazo:
            raise Limite

    def pasos(self, T, cuenta, p, pref=None):
        """Genera los conjuntos T' válidos al agregar un elemento en p."""
        nuevo = cuenta[p] == 0
        c2 = list(cuenta)
        c2[p] += 1
        meta = self.g.h(c2)
        d1 = sum(c2) - 3
        if len(meta) - 1 != d1:
            return  # el ideal puro no alcanza grado d1: imposible (no debería pasar)
        faltan = meta[d1] - len(T)
        if faltan < 0 or (faltan > 0 and not nuevo):
            return
        vistos = set()
        self.ultima = {}
        for sig, subidas, cl, base in firmas_podadas(T, meta, pref, self._reloj):
            if faltan == 0:
                if base == meta and subidas not in vistos:
                    vistos.add(subidas)
                    self.ultima[subidas] = sig
                    yield subidas
                continue
            cand = [t for t in candidatos_nuevos(T, sig, d1) if t not in subidas]
            if len(cand) < faltan:
                continue
            # retroceso sobre subconjuntos de candidatos con cotas por grado
            elegidos = []

            def rec(i0, cl_act, cnt):
                if len(elegidos) == faltan:
                    if cnt == meta:
                        S = subidas | frozenset(elegidos)
                        if S not in vistos:
                            vistos.add(S)
                            self.ultima[S] = sig
                            yield S
                    return
                for i in range(i0, len(cand) - (faltan - len(elegidos)) + 1):
                    t = cand[i]
                    nuevos = _divisores_fuera(t, cl_act)
                    cnt2 = list(cnt)
                    ok = True
                    for mm in nuevos:
                        s = sum(mm)
                        cnt2[s] += 1
                        if cnt2[s] > meta[s]:
                            ok = False
                            break
                    if not ok:
                        continue
                    elegidos.append(t)
                    yield from rec(i + 1, cl_act | nuevos, cnt2)
                    elegidos.pop()
            yield from rec(0, cl, list(base))

    def resolver(self, palabra, k, T, cuenta, pref=None):
        if k == len(palabra):
            return [T]
        clave = (k, T)
        if clave in self.fallidos:
            return None
        self.nodos += 1
        if self.limite is not None and self.nodos > self.limite:
            raise Limite
        if self.plazo is not None and time.time() > self.plazo:
            raise Limite
        p = palabra[k]
        c2 = list(cuenta)
        c2[p] += 1
        gen = self.pasos(T, cuenta, p, pref)
        for T2 in gen:
            sig = self.ultima.get(T2)
            pref2 = {tuple(t[j] + (j == sig[t]) for j in range(3)): sig[t] for t in T} if sig else None
            r = self.resolver(palabra, k + 1, T2, c2, pref2)
            if r is not None:
                return [T] + r
        self.fallidos.add(clave)
        return None

    def buscar(self, palabra):
        """Devuelve ('si', camino) | ('no', None) | ('limite', None) | ('invalida', None)."""
        if len(set(palabra[:3])) < 3 or self.g.colineal(palabra[:3]):
            return "invalida", None
        cuenta = [0] * self.g.m
        for p in palabra[:3]:
            cuenta[p] += 1
        try:
            r = self.resolver(palabra, 3, frozenset([(0, 0, 0)]), cuenta)
        except Limite:
            return "limite", None
        return ("si", r) if r is not None else ("no", None)


def _divisores_fuera(t, cl):
    """Divisores de t que no están en cl."""
    out = set()
    pila = [t]
    while pila:
        m = pila.pop()
        if m in cl or m in out:
            continue
        out.add(m)
        for k in range(3):
            if m[k]:
                q = list(m)
                q[k] -= 1
                pila.append(tuple(q))
    return frozenset(out)


def verificar_camino(geo, palabra, camino):
    """Control independiente de un camino: tamaños, grado, función de Hilbert de cada etapa."""
    cuenta = [0] * geo.m
    for p in palabra[:3]:
        cuenta[p] += 1
    if camino[0] != frozenset([(0, 0, 0)]):
        return "inicio"
    for k in range(3, len(palabra)):
        cuenta[palabra[k]] += 1
        T = camino[k - 2]
        c, _ = hilbert(T)
        if c != geo.h(cuenta):
            return "hilbert en %d" % k
    return "ok"
