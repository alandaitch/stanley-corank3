"""Control independiente de PARES_SATURADOS_POR_DOBLES.md. Ningún humano revisó este texto.

Implementa la construcción de la nota siguiendo solo su texto.
No usa los lemas como atajo. Verifica todo sobre ejemplos concretos.

Pasos por ejemplo:
 1. Genera un matroide simple de rango tres con pesos y pares saturados por dobles.
 2. Elige la partición del §4 y comprueba el test finito del §6.
 3. Construye las palabras de los §3 y §4, con reservas activas exactas.
 4. Verifica la inclusión de escaleras, el ideal G y la serie.
 5. Aplica variantes incorrectas. El verificador debe detectarlas.

Uso: python3 -B control_pares_saturados.py
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt
from pathlib import Path
from random import Random
import sys
import time

RAIZ = Path(__file__).resolve().parent
SALIDA = RAIZ / 'control_pares_saturados.log'
SEMILLA = 20261214
BARRIDO = 220

LINEAS = []
FALLOS = []


def decir(*partes):
    texto = ' '.join(str(p) for p in partes)
    print(texto)
    LINEAS.append(texto)


class Hallazgo(Exception):
    """Un control falló. Se informa y se sigue con el próximo ejemplo."""


def exigir(condicion, mensaje):
    if not condicion:
        raise Hallazgo(mensaje)


# ---------------------------------------------------------------------------
# Polinomios y serie del matroide
# ---------------------------------------------------------------------------

def multiplicar(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                res[i + j] += a * b
    return res


def dividir_1_menos_t(c):
    """Divide por (1-t). Exige resto cero. Devuelve las sumas parciales sin la última."""
    suma, pref = 0, []
    for x in c:
        suma += x
        pref.append(suma)
    exigir(pref[-1] == 0, 'el numerador no es divisible por (1-t)^3')
    return pref[:-1]


def serie_mobius(w, ternas):
    """H(t)(1-t)^3 = suma de mu(F,1) t^(n-|F|) sobre los planos F."""
    n = sum(w)
    nu = len(w)
    en_terna = set()
    for t in ternas:
        en_terna.update(combinations(t, 2))
    por_punto = Counter()
    coef = [0] * (n + 1)
    lineas = 0
    for t in ternas:
        coef[n - sum(w[p] for p in t)] += -1
        lineas += 1
        for p in t:
            por_punto[p] += 1
    sueltas = Counter()
    for p, q in combinations(range(nu), 2):
        if (p, q) not in en_terna:
            coef[n - w[p] - w[q]] += -1
            lineas += 1
            sueltas[p] += 1
            sueltas[q] += 1
    suma_mu = 1 - lineas
    for p in range(nu):
        mu = por_punto[p] + sueltas[p] - 1
        coef[n - w[p]] += mu
        suma_mu += mu
    coef[0] += 1
    coef[n] += -suma_mu
    c = coef
    for _ in range(3):
        c = dividir_1_menos_t(c)
    exigir(len(c) == n - 2, 'el cociente no tiene grado n-3')
    return c


def serie_fuerza_bruta(w, ternas):
    """H(t) = suma sobre conjuntos generadores A de (1-t)^(|A|-3) t^(n-|A|)."""
    nu = len(w)
    n = sum(w)
    elem = [p for p in range(nu) for _ in range(w[p])]
    ternas_s = {frozenset(t) for t in ternas}
    cuenta = Counter()
    for mascara in range(1 << n):
        puntos = frozenset(elem[i] for i in range(n) if mascara >> i & 1)
        tam = bin(mascara).count('1')
        if len(puntos) < 3 or (len(puntos) == 3 and puntos in ternas_s):
            continue
        cuenta[tam] += 1
    total = [0] * (n - 2)
    for s, c in cuenta.items():
        pol = [1]
        for _ in range(s - 3):
            pol = multiplicar(pol, [1, -1])
        for d, v in enumerate(pol):
            total[d + n - s] += c * v
    return total


def autoprueba_mobius():
    casos = [((1, 2, 1, 2, 1), [(0, 1, 2)]),
             ((2, 1, 1, 2, 1, 1), [(0, 1, 2), (0, 3, 4)]),
             ((1, 1, 1, 1), []),
             ((2, 2, 1, 1, 1), [(0, 1, 2), (2, 3, 4)])]
    for w, ternas in casos:
        a = serie_mobius(w, ternas)
        b = serie_fuerza_bruta(w, ternas)
        exigir(a == b, f'la fórmula de Möbius no coincide con la fuerza bruta en {w}')
    decir('autoprueba: la fórmula de Möbius coincide con la suma sobre generadores en',
          len(casos), 'matroides chicos')


# ---------------------------------------------------------------------------
# Matroides de ejemplo
# ---------------------------------------------------------------------------

def factorizacion(m):
    """1-factorización de K_m (m par): m-1 emparejamientos perfectos disjuntos."""
    n1 = m - 1
    factores = []
    for k in range(n1):
        f = [(k, n1)]
        for d in range(1, m // 2):
            f.append(((k + d) % n1, (k - d) % n1))
        factores.append(f)
    return factores


class Matroide:
    def __init__(self, nombre, beta, m, sat):
        self.nombre = nombre
        self.beta = tuple(beta)
        self.m = tuple(m)
        self.sat = {A: tuple(sorted(v)) for A, v in sat.items() if v}
        self.r = len(beta)
        self.cls = []
        self.w = []
        self.ids = {}
        for c in range(1, self.r + 1):
            ini = len(self.cls)
            self.ids[c] = list(range(ini, ini + m[c - 1]))
            self.cls += [c] * m[c - 1]
            self.w += [beta[c - 1]] * m[c - 1]
        self.ternas = []
        self.usados = set()
        self.reducidas = 0

    def agregar(self, t, etiqueta):
        t = tuple(sorted(t))
        pares = list(combinations(t, 2))
        exigir(len(set(t)) == 3 and not any(p in self.usados for p in pares),
               'dos ternas comparten un par')
        self.usados.update(pares)
        self.ternas.append((t, etiqueta))

    def quitar(self, t):
        self.ternas = [(u, e) for u, e in self.ternas if u != t]
        for p in combinations(t, 2):
            self.usados.discard(p)
        self.reducidas += 1

    def tipo_clase(self, t):
        return '.'.join(str(c) for c in sorted((self.cls[p] for p in t), reverse=True))


def prohibida(M, t, pares_sat):
    for p, q in combinations(t, 2):
        cp, cq = M.cls[p], M.cls[q]
        if cp < cq:
            cp, cq = cq, cp
        if (cp, cq) in pares_sat:
            return True
    return False


def intentar(M, azar, A, tipo, pares_sat):
    for _ in range(40):
        if tipo == 'AAA':
            if len(M.ids[A]) < 3:
                return False
            pts = azar.sample(M.ids[A], 3)
        elif tipo == 'AAi':
            i = azar.randint(1, A - 1)
            pts = azar.sample(M.ids[A], 2) + [azar.choice(M.ids[i])]
        else:
            i = azar.randint(1, A - 1)
            h = azar.randint(i, A - 1)
            if i == h:
                pts = [azar.choice(M.ids[A])] + azar.sample(M.ids[i], 2)
            else:
                pts = [azar.choice(M.ids[A]), azar.choice(M.ids[i]), azar.choice(M.ids[h])]
        t = tuple(sorted(pts))
        if any(p in M.usados for p in combinations(t, 2)) or prohibida(M, t, pares_sat):
            continue
        M.agregar(t, 'extra')
        return True
    return False


def generar(nombre, beta, m, sat, azar, dens):
    M = Matroide(nombre, beta, m, sat)
    off = Counter()
    for A in range(2, M.r + 1):
        for i in M.sat.get(A, ()):
            exigir(m[i - 1] % 2 == 0, f'la clase {i} saturada debe tener tamaño par')
            exigir(off[i] + m[A - 1] <= m[i - 1] - 1, f'faltan factores en la clase {i}')
            fs = factorizacion(m[i - 1])
            for u, p in enumerate(M.ids[A]):
                for x, y in fs[off[i] + u]:
                    M.agregar((p, M.ids[i][x], M.ids[i][y]), 'sat')
            off[i] += m[A - 1]
    pares_sat = {(A, i) for A in M.sat for i in M.sat[A]}
    for _ in range(azar.randint(1, dens + 1)):
        intentar(M, azar, 1, 'AAA', pares_sat)
    for A in range(2, M.r + 1):
        for tipo, tope in (('AAA', dens), ('AAi', dens), ('Aih', dens + 1)):
            for _ in range(azar.randint(0, tope)):
                intentar(M, azar, A, tipo, pares_sat)
    # Control de la geometría: cada par saturado cumple la definición.
    for A, i in pares_sat:
        for p in M.ids[A]:
            for u in M.ids[i]:
                ts = [t for t, _ in M.ternas if p in t and u in t]
                exigir(len(ts) == 1 and sorted(M.cls[x] for x in ts[0]) == [i, i, A],
                       f'el par ({A},{i}) no está saturado por dobles')
        for t, _ in M.ternas:
            cs = [M.cls[p] for p in t]
            if A in cs and i in cs:
                exigir(sorted(cs) == [i, i, A], f'terna ajena en el par saturado ({A},{i})')
    return M


# ---------------------------------------------------------------------------
# Demandas, test finito y partición (§4 y §6)
# ---------------------------------------------------------------------------

def demandas(M, A):
    F, P, Z = 0, Counter(), Counter()
    sat = set(M.sat.get(A, ()))
    for t, etiqueta in M.ternas:
        cs = sorted(M.cls[p] for p in t)
        if cs[2] != A or etiqueta == 'sat':
            continue
        if cs[1] == A:
            if cs[0] == A:
                F += 1
            else:
                exigir(cs[0] not in sat, 'terna AAi con i saturada')
                P[cs[0]] += 1
        else:
            exigir(cs[0] not in sat and cs[1] not in sat, 'terna Aih con clase saturada')
            Z[(cs[0], cs[1])] += 1
    return F, P, Z


def techo(x, y):
    return -(-x // y)


def evaluar(a, iota, ps, F, P, Z, m, I, incluye_separador=1):
    exigir(a == iota + sum(p + 1 for p in ps) + 1, 'la partición no suma a')
    K = len(ps)
    if K == 0:
        vacio = F == 0 and not any(P.values()) and not any(Z.values())
        return vacio, None
    s, v = [], iota + incluye_separador
    for p in ps:
        s.append(v)
        v += p + 1
    L = sum(ps)
    T = sum(p * sj for p, sj in zip(ps, s))
    f = [techo(F * sj, T) for sj in s]
    q = [{i: techo(P.get(i, 0) * sj, T) for i in I} for sj in s]
    z = {(i, h): techo(Z.get((i, h), 0), L) for i in I for h in I if i <= h}

    def zz(i, h):
        return z[(min(i, h), max(i, h))]
    ok = True
    for j in range(K):
        if 2 * f[j] + sum(q[j].values()) > s[j]:
            ok = False
        for i in I:
            if q[j][i] + 2 * zz(i, i) + sum(zz(i, h) for h in I if h != i) > m[i - 1]:
                ok = False
    return ok, dict(s=s, L=L, T=T, f=f, q=q, z=z)


def composiciones(total, partes, minimo):
    if partes == 1:
        if total >= minimo:
            yield [total]
        return
    for primero in range(minimo, total - minimo * (partes - 1) + 1):
        for resto in composiciones(total - primero, partes - 1, minimo):
            yield [primero] + resto


def candidatas(a):
    """Particiones por orden de preferencia. Primero las del teorema."""
    vistas = set()
    iota0 = isqrt(a - 1) + 1 if a > 1 else 1
    resto = a - 1 - iota0
    for K in range(resto // 2, 0, -1):
        base, extra = divmod(resto, K)
        tams = [base + 1] * extra + [base] * (K - extra)
        for orden in (tams, tams[::-1]):
            clave = (iota0, tuple(t - 1 for t in orden))
            if clave not in vistas:
                vistas.add(clave)
                yield iota0, [t - 1 for t in orden], 'teorema'
    for iota in range(1, a):
        resto = a - 1 - iota
        for K in range(1, resto // 2 + 1):
            for comp in composiciones(resto, K, 2):
                clave = (iota, tuple(c - 1 for c in comp))
                if clave not in vistas:
                    vistas.add(clave)
                    yield iota, [c - 1 for c in comp], 'busqueda'
    yield a - 1, [], 'sin tramos'


def elegir_particion(M, A):
    a = M.m[A - 1]
    F, P, Z = demandas(M, A)
    sat = set(M.sat.get(A, ()))
    I = [i for i in range(1, A) if i not in sat]
    for iota, ps, tipo in candidatas(a):
        ok, datos = evaluar(a, iota, ps, F, P, Z, M.m, I)
        if ok:
            return dict(iota=iota, ps=ps, tipo=tipo, datos=datos, F=F, P=P, Z=Z, I=I)
    return None


def planes_para(M, azar):
    while True:
        planes, malo = {}, None
        for A in range(2, M.r + 1):
            pl = elegir_particion(M, A)
            if pl is None:
                malo = A
                break
            planes[A] = pl
        if malo is None:
            return planes
        cand = [t for t, e in M.ternas
                if e == 'extra' and max(M.cls[p] for p in t) == malo]
        exigir(cand, f'el test finito falla en la clase {malo} sin ternas por quitar')
        M.quitar(azar.choice(cand))


# ---------------------------------------------------------------------------
# Palabras (§3 y §4)
# ---------------------------------------------------------------------------

def armar(plano, pares):
    """Convierte una lista de letras en bloques. Cada pareja debe ser contigua."""
    pos = {x: i for i, x in enumerate(plano)}
    socio = {}
    for u, v in pares:
        exigir(abs(pos[u] - pos[v]) == 1, 'pareja fusionada no contigua')
        exigir(u not in socio and v not in socio, 'parejas fusionadas no disjuntas')
        socio[u], socio[v] = v, u
    bloques, i = [], 0
    while i < len(plano):
        x = plano[i]
        if x in socio:
            exigir(plano[i + 1] == socio[x], 'pareja mal alineada')
            bloques.append((x, socio[x]))
            i += 2
        else:
            bloques.append((x,))
            i += 1
    return bloques


def entrada_salida(sat, r):
    """Ingreso e_A(i) y salida de cada i en Sat(A), según el §1 de la nota."""
    ent, sal = {}, {}
    for A in range(2, r + 1):
        for i in sat.get(A, ()):
            C = A
            while C > 2 and i in sat.get(C - 1, ()):
                C -= 1
            ent[(A, i)] = C
            X = A + 1
            while X <= r and i in sat.get(X, ()):
                X += 1
            sal[(A, i)] = X
    return ent, sal


def caso_hip2(sat, ent, A):
    """Caso (a), (b) o (c) de la hipótesis 2 para A>=3. None si no vale ninguno."""
    SB, SA = set(sat.get(A - 1, ())), set(sat.get(A, ()))
    if SB <= SA:
        return 'a'
    if not (SB & SA):
        return 'b'
    if SA <= SB and all(ent[(A - 1, i)] <= ent[(A - 1, j)] for i in SA for j in SB - SA):
        return 'c'
    return None


def hipotesis2_vale(sat, r):
    ent, _ = entrada_salida(sat, r)
    return all(caso_hip2(sat, ent, A) is not None for A in range(3, r + 1))


def orden_bloque(sat, r, A, modo='nota'):
    """Clases de Sat(A) desde el extremo: ingreso creciente, a igual ingreso salida más tardía.
    Empate total (mismo ingreso y misma salida): clase menor primero."""
    ent, sal = entrada_salida(sat, r)
    SA = list(sat.get(A, ()))
    if modo == 'nota':
        return sorted(SA, key=lambda i: (ent[(A, i)], -sal[(A, i)], i))
    if modo == 'empate':      # variante incorrecta: la salida más temprana va primero
        return sorted(SA, key=lambda i: (ent[(A, i)], sal[(A, i)], i))
    if modo == 'total':       # variante incorrecta: todo el orden invertido
        return sorted(SA, key=lambda i: (ent[(A, i)], -sal[(A, i)], i))[::-1]
    raise ValueError(modo)


def analisis(M, tolerar=False):
    r = M.r
    sat = {A: set(M.sat.get(A, ())) for A in range(1, r + 1)}
    ent, sal = entrada_salida(sat, r)
    caso = {}
    for A in range(3, r + 1):
        caso[A] = caso_hip2(sat, ent, A)
        exigir(caso[A] is not None or tolerar, f'la hipótesis 2 falla en A={A}')
    lado = {1: 'L'}
    for A in range(2, r + 1):
        if not sat[A] or not sat[A - 1]:
            lado[A] = 'L'
        elif caso.get(A) == 'b':
            lado[A] = 'R' if lado[A - 1] == 'L' else 'L'
        else:
            lado[A] = lado[A - 1]
    return sat, lado, caso


def construir_palabras(M, planes, azar, modo_orden='nota', tolerar=False):
    r, w = M.r, M.w
    nu = len(w)
    sat, lado, caso = analisis(M, tolerar)
    incumplidas = []
    palabras = [None] * nu
    info = [None] * nu
    estruct = {}

    # Primera clase: pila real en orden aleatorio.
    plano = []
    for k in M.ids[1]:
        alin = [(t[0], t[1]) for t, _ in M.ternas
                if all(M.cls[p] == 1 for p in t) and t[2] == k]
        usadas = {x for pr in alin for x in pr}
        unidades = [list(pr) for pr in alin] + [[x] for x in range(k) if x not in usadas]
        azar.shuffle(unidades)
        for u in unidades:
            if len(u) == 2 and azar.randrange(2):
                u.reverse()
        plano = [x for u in unidades for x in u]
        palabras[k] = armar(plano, alin)
        info[k] = dict(clase=1, rol='primera')
    act_prev = plano

    for A in range(2, r + 1):
        ids = M.ids[A]
        base, a = ids[0], len(ids)
        SA = sorted(sat[A])
        ori = lado[A] if SA else 'L'
        pl = planes[A]
        iota, ps = pl['iota'], pl['ps']
        B, lam = A - 1, base - 1

        # Palabra del primer punto: orden del punto final de B más la última letra de B.
        e = list(act_prev) if ori == 'L' else list(act_prev[::-1])
        if B in sat[A]:
            idx = sorted(e.index(x) for x in M.ids[B] if x != lam)
            exigir(idx[-1] - idx[0] + 1 == len(idx), 'la corrida de B no es contigua')
            # Un extremo de la corrida de B. En A=2 la nota pide la letra al final.
            pos = idx[-1] + 1 if (B == 1 or azar.randrange(2)) else idx[0]
            e.insert(pos, lam)
        else:
            e.append(lam)
        nb = sum(M.m[i - 1] for i in SA)
        esperado = orden_bloque(sat, r, A, modo_orden)
        bloque = e[:nb]
        letras_b = {x for i in SA for x in M.ids[i]}
        orden_clases = [M.cls[x] for k, x in enumerate(bloque) if k == 0 or M.cls[bloque[k - 1]] != M.cls[x]]
        if set(bloque) != letras_b or orden_clases != esperado:
            exigir(tolerar, f'la forma del §3 no se cumple en A={A}: bloque en el extremo'
                            f' {orden_clases}, esperado {esperado}')
            incumplidas.append(A)
            bloque = [x for x in e if x in letras_b]
            orden_clases = [M.cls[x] for k, x in enumerate(bloque) if k == 0 or M.cls[bloque[k - 1]] != M.cls[x]]
        pares_b = [(bloque[2 * t], bloque[2 * t + 1]) for t in range(nb // 2)]
        exigir(all(M.cls[x] == M.cls[y] for x, y in pares_b), 'pareja del bloque mezcla clases')
        Bset = set(bloque)

        def pal(el, extra=()):
            plano_ = el if ori == 'L' else el[::-1]
            return armar(plano_, pares_b + list(extra))

        # Tramos y reservas.
        tramos, us = [], iota
        for p in ps:
            tramos.append((us, p))
            us += p + 1
        exigir(us == a - 1, 'el punto final no cae en su lugar')
        I = pl['I']
        d = pl['datos']
        F, P, Z = pl['F'], pl['P'], pl['Z']
        masters, reservas = [], []
        for j, (us_j, p) in enumerate(tramos):
            libres1 = [x for x in range(base + us_j + 1) if x not in Bset]
            poolA = [x for x in libres1 if M.cls[x] == A]
            exigir(len(poolA) == d['s'][j], 's_j no coincide con las letras de A presentes')
            azar.shuffle(poolA)
            pool = {i: [x for x in libres1 if M.cls[x] == i] for i in I}
            for i in I:
                azar.shuffle(pool[i])

            def tomar(lista):
                exigir(lista, 'faltan letras para las reservas')
                return lista.pop()
            res = []
            for _ in range(d['f'][j]):
                res.append((('AA',), (tomar(poolA), tomar(poolA))))
            for i in I:
                for _ in range(d['q'][j][i]):
                    res.append((('Ai', i), (tomar(poolA), tomar(pool[i]))))
            for i in I:
                for _ in range(d['z'][(i, i)]):
                    res.append((('ih', i, i), (tomar(pool[i]), tomar(pool[i]))))
            for i in I:
                for h in I:
                    if i < h:
                        for _ in range(d['z'][(i, h)]):
                            res.append((('ih', i, h), (tomar(pool[i]), tomar(pool[h]))))
            usadas = {x for _, par in res for x in par}
            unidades = [list(par) for _, par in res] + [[x] for x in libres1 if x not in usadas]
            azar.shuffle(unidades)
            for u in unidades:
                if len(u) == 2 and azar.randrange(2):
                    u.reverse()
            masters.append([x for u in unidades for x in u])
            reservas.append(res)

        # Activaciones: exactamente F, P_i, Z_ih en total.
        huecos = defaultdict(list)
        for j, (us_j, p) in enumerate(tramos):
            for clave, par in reservas[j]:
                for f in range(1, p + 1):
                    huecos[clave].append((j, f, par))
        pedido = {('AA',): F}
        pedido.update({('Ai', i): c for i, c in P.items()})
        pedido.update({('ih', i, h): c for (i, h), c in Z.items()})
        activas = defaultdict(list)
        activadas = Counter()
        for clave, cant in pedido.items():
            if cant:
                exigir(len(huecos[clave]) >= cant, f'pocas reservas para {clave}')
                for j, f, par in azar.sample(huecos[clave], cant):
                    activas[(j, f)].append(par)
                    activadas[clave] += 1
        exigir(all(activadas[c] == n_ for c, n_ in pedido.items()), 'activaciones inexactas')

        # Palabras de los puntos de A.
        cur = list(e)
        palabras[base] = pal(cur)
        info[base] = dict(clase=A, rol='primero')
        for u in range(1, iota):
            cur = cur + [base + u - 1]
            palabras[base + u] = pal(cur)
            info[base + u] = dict(clase=A, rol='inicial')
        for j, (us_j, p) in enumerate(tramos):
            master = masters[j]
            sepl = base + us_j
            e_sep = bloque + [x for x in master if x != sepl]
            palabras[sepl] = pal(e_sep)
            info[sepl] = dict(clase=A, rol='separador', tramo=j)
            for f in range(1, p + 1):
                ef = bloque + master + [sepl + g for g in range(1, f)]
                palabras[sepl + f] = pal(ef, activas.get((j, f), []))
                info[sepl + f] = dict(clase=A, rol='piso', tramo=j)

        # Punto final: parte libre suelta, corridas para la clase siguiente.
        C = A + 1 if A < r else None
        SC = sat[C] if C else set()
        nuevas = [i for i in orden_bloque(sat, r, C, modo_orden) if i not in SA] if SC else []
        presentes = lambda i: ids[:-1] if i == A else M.ids[i]
        corridas = []
        for i in nuevas:
            corr = list(presentes(i))
            azar.shuffle(corr)
            corridas.append(corr)
        en_corr = {x for c in corridas for x in c}
        libres = [x for x in range(base + a - 1) if x not in Bset and x not in en_corr]
        azar.shuffle(libres)
        plano_corr = [x for c in corridas for x in c]
        plano_corr_inv = [x for c in corridas[::-1] for x in c]
        if not SC:
            eB = bloque + libres
        elif not SA:
            eB = plano_corr + libres
        elif caso.get(C) == 'b':
            eB = bloque + libres + plano_corr_inv
        else:
            eB = bloque + plano_corr + libres
        palabras[base + a - 1] = pal(eB)
        info[base + a - 1] = dict(clase=A, rol='final')
        act_prev = eB if ori == 'L' else eB[::-1]
        estruct[A] = dict(ori=ori, SA=SA, bloque=bloque, pares_b=pares_b, tramos=tramos,
                          orden_clases=orden_clases)

    for k in range(nu):
        letras = [x for b in palabras[k] for x in b]
        exigir(sorted(letras) == list(range(k)), f'la palabra {k} no ordena sus letras')
    estruct['incumplidas'] = incumplidas
    estruct['caso'] = caso
    return palabras, info, estruct, lado


# ---------------------------------------------------------------------------
# Escaleras, inclusión e ideal (§2)
# ---------------------------------------------------------------------------

def masa(b, w):
    return sum(w[x] for x in b)


def cortes(palabra, w):
    acc = [0]
    for b in palabra:
        acc.append(acc[-1] + masa(b, w))
    return acc


def alturas(palabra, w, D):
    """Altura de la columna z en E_k: D_k - P_k(z)."""
    h = []
    corte = 0
    for b in palabra:
        corte += masa(b, w)
        h.extend([D - corte] * masa(b, w))
    return h


def criterio_lema1(prev, actual, w, peso):
    """Ningún corte de W_{k-1} cae en (s, s+c-peso) para cada bloque de W_k."""
    cp = set(cortes(prev, w))
    s = 0
    for b in actual:
        c = masa(b, w)
        for q in range(s + 1, s + c - peso):
            if q in cp:
                return False
        s += c
    return True


def probar_transicion(palabras, w, D, k):
    """Devuelve (inclusión directa, criterio del Lema 1) para E_{k-1} dentro de E_k."""
    hp = alturas(palabras[k - 1], w, D[k - 1])
    hk = alturas(palabras[k], w, D[k])
    directa = all(hp[z] <= hk[z] for z in range(D[k - 1]))
    crit = criterio_lema1(palabras[k - 1], palabras[k], w, w[k - 1])
    return directa, crit


def sumas(w):
    D = [0]
    for x in w:
        D.append(D[-1] + x)
    return D


def revisar_ideal(G, grado_max):
    maximales = 0
    for (x, y, z) in G:
        if x and (x - 1, y, z) not in G:
            return 'cierre por divisores', 0
        if y and (x, y - 1, z) not in G:
            return 'cierre por divisores', 0
        if z and (x, y, z - 1) not in G:
            return 'cierre por divisores', 0
        if (x + 1, y, z) not in G and (x, y + 1, z) not in G and (x, y, z + 1) not in G:
            maximales += 1
            if x + y + z != grado_max:
                return f'maximal de grado {x + y + z} y no {grado_max}', 0
    return None, maximales


def construir_G(palabras, w, pasos):
    D = sumas(w)
    G = set()
    for k in range(len(w)):
        h = alturas(palabras[k], w, D[k])
        losa = {(x, y, z) for z in range(D[k]) for y in range(h[z]) for x in range(w[k])}
        wk = w[k]
        G = losa | {(x + wk, y, z) for (x, y, z) in G}
        if pasos and G:
            mal, _ = revisar_ideal(G, D[k + 1] - 3)
            exigir(mal is None, f'Proposición 1 falla en el paso {k}: {mal}')
            proy = {(z, y) for (_, y, z) in G}
            esc = {(z, y) for z in range(D[k]) for y in range(h[z])}
            exigir(proy == esc, f'la proyección de G_{k} no es E_{k}')
    return G


def tipos_fusion(palabras, w):
    cuenta = Counter()
    for k, pal_ in enumerate(palabras):
        for b in pal_:
            if len(b) == 2:
                cuenta[tuple(sorted((w[k], w[b[0]], w[b[1]])))] += 1
    return cuenta


def tipos_fusion_clase(palabras, M):
    cuenta = Counter()
    for k, pal_ in enumerate(palabras):
        for b in pal_:
            if len(b) == 2:
                cuenta[tuple(sorted((M.cls[k], M.cls[b[0]], M.cls[b[1]])))] += 1
    return cuenta


# ---------------------------------------------------------------------------
# Variantes incorrectas
# ---------------------------------------------------------------------------

def aplanar(palabra):
    return [x for b in palabra for x in b]


def variante(M, palabras, info, estruct, k, tipo):
    """Cambia la palabra k. Devuelve la palabra nueva o None si no aplica."""
    A = info[k]['clase']
    st = estruct[A]
    nb = len(st['bloque'])
    if nb == 0:
        return None
    plano = aplanar(palabras[k])
    pares = [b for b in palabras[k] if len(b) == 2]
    n_ = len(plano)
    izq = st['ori'] == 'L'
    if tipo == 'extremo':
        nuevo = plano[nb:] + plano[:nb] if izq else plano[n_ - nb:] + plano[:n_ - nb]
        return armar(nuevo, pares)
    if tipo == 'reorden':
        blq = plano[:nb] if izq else plano[n_ - nb:]
        trozos, ult = [], None
        for x in blq:
            if M.cls[x] != ult:
                trozos.append([])
                ult = M.cls[x]
            trozos[-1].append(x)
        if len(trozos) < 2 or len({M.w[t[0]] for t in trozos}) < 2:
            return None
        nuevo_blq = [x for t in trozos[::-1] for x in t]
        nuevo = nuevo_blq + plano[nb:] if izq else plano[:n_ - nb] + nuevo_blq
        nuevos_pares = [(nuevo_blq[2 * t], nuevo_blq[2 * t + 1]) for t in range(nb // 2)]
        return armar(nuevo, nuevos_pares)
    return None


def prueba_negativa(M, palabras, info, estruct, w, D, resumen, verbose=True):
    """Aplica cada variante en un separador y mira la inclusión."""
    seps = [k for k in range(len(w)) if info[k]['rol'] == 'separador']
    for tipo in ('extremo', 'reorden'):
        detectada = aplicable = False
        coincide = True
        for k in seps:
            nueva = variante(M, palabras, info, estruct, k, tipo)
            if nueva is None:
                continue
            aplicable = True
            copia = list(palabras)
            copia[k] = nueva
            for kk in (k, k + 1):
                if kk >= len(w):
                    continue
                d_, c_ = probar_transicion(copia, w, D, kk)
                coincide &= (d_ == c_)
                if not d_ or not c_:
                    detectada = True
            if detectada:
                break
        resumen[tipo]['aplicable'] += aplicable
        resumen[tipo]['detectada'] += detectada
        exigir(coincide, f'en la variante {tipo} la inclusión directa y el criterio difieren')
        if verbose:
            decir(f'   variante {tipo}:',
                  'violación detectada' if detectada else
                  ('aplicable pero sin violación (pesos livianos o sin cortes en la zona)'
                   if aplicable else 'no aplicable'))


# ---------------------------------------------------------------------------
# Ejemplo completo
# ---------------------------------------------------------------------------

def fmt_sat(M):
    return '{' + ', '.join(f'{A}:{list(v)}' for A, v in sorted(M.sat.items())) + '}' if M.sat else 'sin pares'


def procesar(M, azar, totales, resumen, verbose=True):
    dec = decir if verbose else (lambda *a: None)
    w = M.w
    n = sum(w)
    nu = len(w)
    planes = planes_para(M, azar)
    palabras, info, estruct, lado = construir_palabras(M, planes, azar)
    D = sumas(w)

    cuenta_tipos = Counter(M.tipo_clase(t) for t, _ in M.ternas)
    cuenta_sat = Counter(M.tipo_clase(t) for t, e in M.ternas if e == 'sat')
    dec(f'== {M.nombre}')
    dec(f'   pesos={M.beta} tamaños={M.m} n={n} puntos={nu} ternas={len(M.ternas)}'
          f' (quitadas por el test: {M.reducidas})')
    dec(f'   Sat={fmt_sat(M)} lados={ {A: (lado[A] if M.sat.get(A) else "-") for A in range(2, M.r + 1)} }'
          ' hipótesis 2: vale')
    dec(f'   casos de la hipótesis 2: { {A: c for A, c in sorted(estruct["caso"].items())} }')
    dec('   ternas por tipo (clases):',
          ', '.join(f'{k}:{v}' + (f'[sat {cuenta_sat[k]}]' if cuenta_sat[k] else '')
                    for k, v in sorted(cuenta_tipos.items())))
    for A in range(2, M.r + 1):
        pl = planes[A]
        F, P, Z = pl['F'], dict(pl['P']), {k: v for k, v in pl['Z'].items()}
        dec(f'   A={A}: iota={pl["iota"]} p={pl["ps"]} ({pl["tipo"]}) F={F} P={P} Z={Z}'
              f' bloque={estruct[A]["orden_clases"] if estruct[A]["SA"] else "-"}')

    # Lectura alternativa de s_j (sin la letra del separador): solo informativa.
    for A in range(2, M.r + 1):
        pl = planes[A]
        ok_est, _ = evaluar(M.m[A - 1], pl['iota'], pl['ps'], pl['F'], pl['P'], pl['Z'], M.m, pl['I'], 0)
        if pl['ps'] and not ok_est:
            totales['lectura_estricta_falla'] += 1
        totales['planes'] += 1

    # Tipos de fusiones contra tipos de ternas.
    tf = tipos_fusion(palabras, w)
    tt = Counter(tuple(sorted(w[p] for p in t)) for t, _ in M.ternas)
    exigir(tf == tt, f'los tipos de fusiones (pesos) no coinciden con los de las ternas: {tf} / {tt}')
    tfc = tipos_fusion_clase(palabras, M)
    ttc = Counter(tuple(sorted(M.cls[p] for p in t)) for t, _ in M.ternas)
    exigir(tfc == ttc, 'los tipos de fusiones por clase no coinciden con los de las ternas')
    dec(f'   fusiones totales={sum(tf.values())} = ternas={len(M.ternas)}; tipos por peso y por clase coinciden')

    # Inclusiones.
    ntrans = 0
    for k in range(1, nu):
        directa, crit = probar_transicion(palabras, w, D, k)
        exigir(directa == crit, f'transición {k}: inclusión directa y criterio del Lema 1 difieren')
        exigir(directa, f'transición {k} ({info[k]}): falla la inclusión E_(k-1) en E_k')
        ntrans += 1
    dec(f'   inclusiones E_(k-1) en E_k: {ntrans} transiciones, todas valen y coinciden con el Lema 1')
    totales['transiciones'] += ntrans

    # Ideal completo.
    G = construir_G(palabras, w, pasos=True)
    exigir(len(G) > 0, 'G es vacío')
    mal, maximales = revisar_ideal(G, n - 3)
    exigir(mal is None, f'ideal final: {mal}')
    hist = Counter(x + y + z for x, y, z in G)
    h_g = [hist.get(d, 0) for d in range(n - 2)]
    exigir(max(hist) == n - 3, 'el grado máximo de G no es n-3')
    h_m = serie_mobius(w, [t for t, _ in M.ternas])
    exigir(h_g == h_m, f'el histograma de G difiere del vector h:\n    G={h_g}\n    h={h_m}')
    dec(f'   ideal G: {len(G)} monomios, {maximales} maximales de grado n-3={n - 3},'
          f' histograma = vector h (Möbius)')
    totales['ideales'] += 1
    totales['monomios'] += len(G)
    totales['ternas'] += len(M.ternas)

    prueba_negativa(M, palabras, info, estruct, w, D, resumen, verbose)
    return dict(lado=lado, planes=planes, n=n, nu=nu, ternas=len(M.ternas), monomios=len(G))


# ---------------------------------------------------------------------------
# Catálogo de ejemplos
# ---------------------------------------------------------------------------

EJEMPLOS = [
    # nombre, pesos, tamaños, Sat, densidad de ternas al azar
    ('E01 sin pares saturados (2,3,5)', (2, 3, 5), (7, 6, 6), {}, 2),
    ('E02 un par (2,1), pesos (3,4,5)', (3, 4, 5), (10, 6, 6), {2: [1]}, 2),
    ('E03 un par (3,1), pesos (2,3,5)', (2, 3, 5), (10, 6, 6), {3: [1]}, 2),
    ('E04 un par (3,2), pesos (3,4,5)', (3, 4, 5), (6, 6, 5), {3: [2]}, 2),
    ('E05 Sat(3)={1,2}, pesos (2,3,5)', (2, 3, 5), (8, 6, 5), {3: [1, 2]}, 2),
    ('E06 Sat(3)={1,2}, pesos (3,4,5) pesadas', (3, 4, 5), (8, 6, 5), {3: [1, 2]}, 3),
    ('E07 Sat(3)={1,2}, empates (2,2,3)', (2, 2, 3), (8, 6, 5), {3: [1, 2]}, 2),
    ('E08 crecimiento Sat(2)={1}, Sat(3)={1}, pesos (3,4,5)', (3, 4, 5), (12, 5, 6), {2: [1], 3: [1]}, 2),
    ('E09 crecimiento Sat(2)={1}, Sat(3)={1,2}, pesos (2,3,5)', (2, 3, 5), (12, 6, 5), {2: [1], 3: [1, 2]}, 2),
    ('E10 crecimiento Sat(2)={1}, Sat(3)={1,2}, pesos (3,4,5)', (3, 4, 5), (12, 6, 5), {2: [1], 3: [1, 2]}, 3),
    ('E11 renovación Sat(2)={1}, Sat(3)={2}, pesos (3,4,5)', (3, 4, 5), (8, 6, 5), {2: [1], 3: [2]}, 2),
    ('E12 renovación, pesos iguales (3,3,3)', (3, 3, 3), (8, 6, 5), {2: [1], 3: [2]}, 2),
    ('E13 renovación, pesos (2,3,5)', (2, 3, 5), (8, 6, 5), {2: [1], 3: [2]}, 3),
    ('E14 r=4 dos cambios de lado, pesos (2,2,3,3)', (2, 2, 3, 3), (10, 8, 6, 5), {2: [1], 3: [2], 4: [3]}, 2),
    ('E15 r=4 dos cambios de lado, pesos (2,3,4,5)', (2, 3, 4, 5), (10, 8, 6, 5), {2: [1], 3: [2], 4: [3]}, 2),
    ('E16 r=4 dos cambios de lado, pesos iguales (3,3,3,3)', (3, 3, 3, 3), (10, 8, 6, 5), {2: [1], 3: [2], 4: [3]}, 2),
    ('E17 r=4 Sat(3)=vacío en medio, Sat(4)={1,3}, pesos (2,2,3,3)', (2, 2, 3, 3), (12, 6, 6, 5),
     {2: [1], 4: [1, 3]}, 2),
    ('E18 r=4 Sat(3)=vacío en medio, Sat(4)={2}, pesos (3,3,4,5)', (3, 3, 4, 5), (8, 6, 6, 5),
     {2: [1], 4: [2]}, 2),
    ('E19 r=4 crecimiento Sat(2)=Sat(3)=Sat(4)={1}, pesos (2,3,3,5)', (2, 3, 3, 5), (14, 4, 4, 5),
     {2: [1], 3: [1], 4: [1]}, 1),
    ('E20 r=4 Sat(3)={1,2}, Sat(4)={1,2,3}, pesos (1,2,3,3)', (1, 2, 3, 3), (12, 12, 6, 5),
     {3: [1, 2], 4: [1, 2, 3]}, 2),
    ('E21 r=4 Sat(2)={1}, Sat(3)=vacío, Sat(4)={1,2}, pesos (2,3,4,5)', (2, 3, 4, 5), (12, 6, 6, 5),
     {2: [1], 4: [1, 2]}, 2),
    ('E22 r=4 sin pares saturados, pesos (2,3,3,5)', (2, 3, 3, 5), (7, 6, 6, 6), {}, 3),
    ('E23 r=3 par (2,1), ternas densas, pesos (2,2,5)', (2, 2, 5), (10, 9, 9), {2: [1]}, 4),
]




# ---------------------------------------------------------------------------
# Lemas con palabras aleatorias (comprobación aparte de la nota)
# ---------------------------------------------------------------------------

def palabra_aleatoria(azar, letras, prob):
    orden = list(letras)
    azar.shuffle(orden)
    bloques, i = [], 0
    while i < len(orden):
        if i + 1 < len(orden) and azar.random() < prob:
            bloques.append((orden[i], orden[i + 1]))
            i += 2
        else:
            bloques.append((orden[i],))
            i += 1
    return bloques


def incluye(prev, actual, w, D_prev, D_act):
    hp = alturas(prev, w, D_prev)
    ha = alturas(actual, w, D_act)
    return all(hp[z] <= ha[z] for z in range(D_prev))


def lemas_aleatorios(azar, intentos=4000):
    """Lema 1 (equivalencia), Lema 2 y Lema 3 sobre palabras al azar."""
    cuenta = Counter()
    for _ in range(intentos):
        k = azar.randint(3, 7)
        tope = azar.randint(2, 5)
        w = [azar.randint(1, tope) for _ in range(k)]
        w[k - 1] = tope  # la última letra es la de mayor peso (hipótesis de los Lemas 2 y 3)
        w = [min(x, tope) for x in w]
        D_prev, D_act = sum(w[:k - 1]), sum(w)
        prev = palabra_aleatoria(azar, range(k - 1), azar.choice((0.2, 0.5, 0.8)))
        # Lema 1: palabra cualquiera.
        act = palabra_aleatoria(azar, range(k), azar.choice((0.2, 0.5, 0.8)))
        d = incluye(prev, act, w, D_prev, D_act)
        c = criterio_lema1(prev, act, w, w[k - 1])
        exigir(d == c, f'Lema 1 falla: pesos={w} prev={prev} act={act}')
        cuenta['lema1'] += 1
        cuenta['lema1_viola'] += not d
        # Lema 2: se conserva el orden de las letras viejas y se inserta la nueva.
        viejo = [x for b in prev for x in b]
        pos = azar.randint(0, k - 1)
        orden = viejo[:pos] + [k - 1] + viejo[pos:]
        pares = []
        i = 0
        while i + 1 < len(orden):
            if azar.random() < 0.5:
                pares.append((orden[i], orden[i + 1]))
                i += 2
            else:
                i += 1
        act2 = armar(orden, pares)
        exigir(incluye(prev, act2, w, D_prev, D_act), f'Lema 2 falla: pesos={w} prev={prev} act={act2}')
        cuenta['lema2'] += 1
        cuenta['lema2_pesadas'] += any(len(b) == 2 and masa(b, w) > w[k - 1] + 1 for b in act2)
        # Lema 3: parejas livianas o con anfitrión.
        cp = cortes(prev, w)
        inicios = [(cp[i], cp[i + 1]) for i in range(len(prev))]
        s_ = 0
        bueno = True
        for b in act:
            c_ = masa(b, w)
            if len(b) == 2 and c_ > w[k - 1] + 1:
                if not any(u <= s_ and s_ + c_ - w[k - 1] <= v for u, v in inicios):
                    bueno = False
                    break
            s_ += c_
        if bueno:
            exigir(d, f'Lema 3 falla: pesos={w} prev={prev} act={act}')
            cuenta['lema3'] += 1
            cuenta['lema3_pesadas'] += any(len(b) == 2 and masa(b, w) > w[k - 1] + 1 for b in act)
    return cuenta


def prueba_escala_grande():
    """Test finito del §6 con la partición del teorema y demandas extremas permitidas por (1)."""
    decir('test finito (§6) a escala grande, partición del teorema (iota = raíz de a por arriba, K > 2/delta):')
    for delta in (0.2, 0.3, 0.5):
        K = int(2 / delta) + 1
        pasa = {}
        grilla = (20, 40, 80, 160, 320, 640, 1280, 2560, 5120)
        for a in grilla:
            mm = [a, a, a, a]
            I = [1, 2, 3]
            iota = isqrt(a - 1) + 1
            resto = a - 1 - iota
            base, extra = divmod(resto, K)
            ps = [t - 1 for t in [base + 1] * extra + [base] * (K - extra)]
            lim1 = (1 - delta) * a * a / 2
            fam = {
                'F': (int(lim1 // 2), {}, {}),
                'P uno': (0, {1: int((1 - delta) * a * a / 2)}, {}),
                'P todos': (0, {i: int(min((1 - delta) * a * a / 2, lim1 / 3)) for i in I}, {}),
                'Z diagonal': (0, {}, {(i, i): int((1 - delta) * a * a / 2) for i in I}),
                'Z cruzada': (0, {}, {(1, 2): int((1 - delta) * a * a)}),
                'mezcla': (int(lim1 // 8), {i: int((1 - delta) * a * a / 8) for i in I},
                           {(i, i): int((1 - delta) * a * a / 8) for i in I}),
            }
            todas = True
            for nombre, (F, P, Z) in fam.items():
                U = {i: 2 * Z.get((i, i), 0) + sum(v for (x, y), v in Z.items() if x != y and i in (x, y))
                     for i in I}
                exigir(2 * F + sum(P.values()) <= (1 - delta) * a * a / 2 + 1e-9 and
                       all(U[i] + 2 * P.get(i, 0) <= (1 - delta) * a * a + 1e-9 for i in I),
                       f'la familia {nombre} no cumple (1)')
                ok, _ = evaluar(a, iota, ps, F, Counter(P), Counter(Z), mm, I)
                todas &= ok
            pasa[a] = todas
        minimo = None
        for a in grilla[::-1]:
            if not pasa[a]:
                break
            minimo = a
        decir(f'   delta={delta} K={K}: el test pasa en las seis familias extremas desde a={minimo}'
              f' hasta {grilla[-1]} (grilla {grilla[0]}..{grilla[-1]})')
        exigir(minimo is not None, 'el test no pasa a escala grande')


# ---------------------------------------------------------------------------
# Barrido aleatorio
# ---------------------------------------------------------------------------

def patron_aleatorio(azar, r):
    """Elige Sat al azar. Acepta solo patrones dentro de la hipótesis 2 (casos a, b, c)."""
    for _ in range(100000):
        sat = {1: set()}
        for A in range(2, r + 1):
            previo = sat[A - 1]
            if previo and azar.random() < 0.5:
                sat[A] = {i for i in previo if azar.random() < 0.6}      # favorece (a) y (c)
                if azar.random() < 0.4:
                    sat[A] |= {A - 1} if azar.random() < 0.7 else set()
            else:
                sat[A] = {i for i in range(1, A) if azar.random() < 0.45}
        if any(sat.values()) and hipotesis2_vale(sat, r):
            return {A: sorted(v) for A, v in sat.items() if v}
    raise Hallazgo('no se halló un patrón')


def casos_presentes(sat, r):
    """Casos no triviales: ambos Sat no vacíos."""
    res = Counter()
    for A in range(3, r + 1):
        SB, SA = set(sat.get(A - 1, ())), set(sat.get(A, ()))
        if SA and SB:
            res['a' if SB <= SA else ('b' if not (SB & SA) else 'c')] += 1
    return res


def tamanios(azar, r, sat):
    m = [0] * r
    for A in range(r, 0, -1):
        por = [B for B in range(A + 1, r + 1) if A in sat.get(B, ())]
        necesita = 1 + sum(m[B - 1] for B in por)
        mA = max(azar.randint(4, 8), necesita)
        if por and mA % 2:
            mA += 1
        m[A - 1] = mA
    return tuple(m)


def ejemplo_aleatorio(azar):
    for _ in range(200):
        r = azar.choice((3, 3, 4, 4, 5))
        sat = patron_aleatorio(azar, r)
        m = tamanios(azar, r, sat)
        tope = 6 if r == 5 else 8
        beta = tuple(sorted(azar.randint(1, tope) for _ in range(r)))
        if sum(a * b for a, b in zip(m, beta)) <= 105:
            return beta, m, sat, azar.randint(0, 4)
    return None


def pesada(M):
    """Hay una pareja de un bloque con masa mayor que el peso del pivote más uno."""
    return any(2 * M.beta[i - 1] > M.beta[A - 1] + 1 for A, v in M.sat.items() for i in v)


def barrido(cantidad, totales):
    patrones, tipos = Counter(), Counter()
    falla = []
    ok = 0
    for t in range(cantidad):
        azar = Random(SEMILLA * 1000 + t)
        ej = ejemplo_aleatorio(azar)
        if ej is None:
            continue
        beta, m, sat, dens = ej
        nombre = f'B{t:03d} pesos={beta} tamaños={m} Sat={sat}'
        try:
            M = generar(nombre, beta, m, sat, azar, dens)
            res = procesar(M, azar, totales, {'extremo': Counter(), 'reorden': Counter()},
                           verbose=False)
            ok += 1
            patrones[fmt_sat(M)] += 1
            tipos['r=%d' % M.r] += 1
            tipos['con empates'] += len(set(beta)) < len(beta)
            tipos['pesos todos distintos'] += len(set(beta)) == len(beta)
            tipos['pareja pesada'] += pesada(M)
            tipos['cambio de lado'] += any(M.sat.get(A) and M.sat.get(A - 1) and
                                           res['lado'][A] != res['lado'][A - 1] for A in range(3, M.r + 1))
            tipos['Sat vacío entre dos no vacíos'] += any(
                not M.sat.get(A) and M.sat.get(A - 1) and M.sat.get(A + 1) for A in range(3, M.r))
            tipos['ternas quitadas por el test'] += M.reducidas > 0
            for caso_, c_ in casos_presentes(M.sat, M.r).items():
                tipos['ejemplos con caso (%s) no trivial' % caso_] += 1
                tipos['apariciones del caso (%s)' % caso_] += c_
        except Hallazgo as exc:
            falla.append((nombre, str(exc)))
    return ok, falla, patrones, tipos



# ---------------------------------------------------------------------------
# Pruebas negativas del orden de bloques y de la hipótesis 2
# ---------------------------------------------------------------------------

EJEMPLOS_C = [
    # nombre, pesos, tamaños, Sat, densidad
    ('C1 (c) Sat(2)={1}, Sat(3)={1,2}, Sat(4)={1}, pesos (1,2,2,3)', (1, 2, 2, 3), (16, 6, 4, 4),
     {2: [1], 3: [1, 2], 4: [1]}, 2),
    ('C2 (c) igual, pesos (2,3,3,4)', (2, 3, 3, 4), (16, 6, 4, 4),
     {2: [1], 3: [1, 2], 4: [1]}, 2),
    ('C3 (c) ingreso simultáneo Sat(3)={1,2}, Sat(4)={1}, pesos (2,3,3,4)', (2, 3, 3, 4), (10, 6, 4, 4),
     {3: [1, 2], 4: [1]}, 2),
    ('C4 (c) espejo Sat(3)={1,2}, Sat(4)={2}, pesos (1,2,3,4)', (1, 2, 3, 4), (10, 10, 4, 4),
     {3: [1, 2], 4: [2]}, 2),
    ('C5 (c) lado derecho r=5 Sat(2)={1},Sat(3)={2},Sat(4)={2,3},Sat(5)={2}, pesos (1,2,2,3,3)',
     (1, 2, 2, 3, 3), (18, 16, 6, 4, 4), {2: [1], 3: [2], 4: [2, 3], 5: [2]}, 2),
    ('C6 (c) seguido de (a), r=5 Sat(5)={1}, pesos (1,2,2,3,3)', (1, 2, 2, 3, 3), (20, 6, 4, 4, 4),
     {2: [1], 3: [1, 2], 4: [1], 5: [1]}, 2),
    ('C7 (c) seguido de (b), r=5 Sat(3)={1,2}, Sat(4)={1}, Sat(5)={2}, pesos (1,2,2,3,3)',
     (1, 2, 2, 3, 3), (10, 10, 4, 4, 4), {3: [1, 2], 4: [1], 5: [2]}, 2),
    ('C8 (c) salen dos clases, r=5 Sat(4)={1,2,3}, Sat(5)={1}, pesos (1,2,2,3,3)', (1, 2, 2, 3, 3),
     (10, 6, 6, 4, 4), {4: [1, 2, 3], 5: [1]}, 2),
    ('C9 (c) salen dos clases, pesos pesados (3,4,4,5,5)', (3, 4, 4, 5, 5), (10, 6, 6, 4, 4),
     {4: [1, 2, 3], 5: [1]}, 2),
    ('C10 (c) ingreso simultáneo, pesos iguales (3,3,3,3)', (3, 3, 3, 3), (10, 6, 4, 4),
     {3: [1, 2], 4: [1]}, 2),
    ('C11 (c) espejo, pesos iguales (2,2,2,2)', (2, 2, 2, 2), (10, 10, 4, 4), {3: [1, 2], 4: [2]}, 2),
    ('C12 (c) seguido de (b), r=5 pesos iguales (2,2,2,2,2)', (2, 2, 2, 2, 2), (10, 10, 4, 4, 4),
     {3: [1, 2], 4: [1], 5: [2]}, 2),
    ('C13 (c) salen dos clases, r=5 pesos iguales (2,2,2,2,2)', (2, 2, 2, 2, 2), (10, 6, 6, 4, 4),
     {4: [1, 2, 3], 5: [1]}, 2),
    ('C14 (c) ingreso distinto, pesos iguales (2,2,2,2)', (2, 2, 2, 2), (16, 6, 4, 4),
     {2: [1], 3: [1, 2], 4: [1]}, 2),
    ('C15 (c) lado derecho r=5, pesos iguales (2,2,2,2,2)', (2, 2, 2, 2, 2), (18, 16, 6, 4, 4),
     {2: [1], 3: [2], 4: [2, 3], 5: [2]}, 2),
    ('C16 (c) espejo, sale la clase liviana, pesos (1,3,3,3)', (1, 3, 3, 3), (10, 10, 4, 4),
     {3: [1, 2], 4: [2]}, 2),
    ('C17 (c) seguido de (b), r=5, sale la clase liviana, pesos (1,3,3,3,3)', (1, 3, 3, 3, 3),
     (10, 10, 4, 4, 4), {3: [1, 2], 4: [2], 5: [1]}, 2),
    ('C18 (c) salen dos clases livianas, r=5, pesos (1,2,3,3,3)', (1, 2, 3, 3, 3),
     (10, 6, 10, 4, 4), {4: [1, 2, 3], 5: [3]}, 2),
]


def prueba_rechazo(azar):
    sat = {1: set(), 2: {1}, 3: {1, 2}, 4: {2}}
    ent, sal = entrada_salida(sat, 4)
    decir(f'   patrón Sat(2)={{1}}, Sat(3)={{1,2}}, Sat(4)={{2}}: ingresos {dict(ent)}')
    exigir(not hipotesis2_vale(sat, 4), 'el patrón que viola la hipótesis 2 se aceptó')
    decir('   hipótesis 2: rechazado (caso a falla, caso b falla, caso c falla: e_3(2)=3 > e_3(1)=2)')
    rechazados = 0
    for _ in range(2000):
        t = patron_aleatorio(azar, 4)
        rechazados += not hipotesis2_vale({1: set(), **{A: set(v) for A, v in t.items()}}, 4)
    exigir(rechazados == 0, 'el generador del barrido produjo un patrón fuera de la hipótesis 2')
    decir('   generador del barrido: 2000 patrones al azar, todos dentro de la hipótesis 2')
    M = Matroide('violacion', (1, 2, 2, 3), (16, 10, 4, 4), {2: [1], 3: [1, 2], 4: [2]})
    try:
        analisis(M)
        exigir(False, 'analisis no rechazó el patrón')
    except Hallazgo as exc:
        decir(f'   la construcción lo rechaza: {exc}')


def construir_tolerante(M, planes, modo, semilla):
    """Construye con el orden de bloques incorrecto, sin exigir la forma del §3."""
    w = M.w
    D = sumas(w)
    try:
        palabras, info, estruct, lado = construir_palabras(M, planes, Random(semilla), modo, tolerar=True)
    except Hallazgo as exc:
        return dict(imposible=str(exc))
    viol, desacuerdo = [], 0
    for k in range(1, len(w)):
        d_, c_ = probar_transicion(palabras, w, D, k)
        desacuerdo += d_ != c_
        if not d_:
            viol.append(k)
    return dict(incumplidas=estruct['incumplidas'], viol=viol, desacuerdo=desacuerdo, info=info)


def prueba_orden_bloques(azar):
    tot = Counter()
    for nombre, beta, m, sat, dens in EJEMPLOS_C:
        M = generar(nombre, beta, m, sat, azar, dens)
        planes = planes_para(M, azar)
        # Control: el orden de la nota cumple la forma del §3 y la inclusión.
        base_ = construir_tolerante(M, planes, 'nota', 5)
        exigir('imposible' not in base_ and not base_['incumplidas'] and not base_['viol'],
               f'{nombre}: el orden de la nota falla {base_}')
        decir(f'== {nombre}  [pesada={pesada(M)}]')
        for modo in ('empate', 'total'):
            r_ = construir_tolerante(M, planes, modo, 5)
            if 'imposible' in r_:
                decir(f'   orden {modo}: no se puede construir ({r_["imposible"]})')
                tot[modo + '_imposible'] += 1
                continue
            exigir(r_['desacuerdo'] == 0, 'inclusión directa y criterio difieren en la prueba de orden')
            roles = Counter(r_['info'][k]['rol'] for k in r_['viol'])
            decir(f'   orden {modo}: forma del §3 incumplida en clases {r_["incumplidas"]};'
                  f' transiciones con violación de inclusión: {len(r_["viol"])} {dict(roles)}')
            tot[modo + '_forma'] += bool(r_['incumplidas'])
            tot[modo + '_viola'] += bool(r_['viol'])
            tot[modo + '_cambia'] += bool(r_['incumplidas'] or r_['viol'])
    return tot


def main():
    t0 = time.time()
    decir('Control de PARES_SATURADOS_POR_DOBLES.md')
    autoprueba_mobius()
    azar = Random(SEMILLA)
    totales = Counter()
    resumen = {'extremo': Counter(), 'reorden': Counter()}
    patrones = []
    decir('')
    decir('== Lemas 1, 2 y 3 con palabras aleatorias')
    try:
        c = lemas_aleatorios(Random(SEMILLA + 7))
        decir(f'Lema 1 (equivalencia con la inclusión directa): {c["lema1"]} pares de palabras,'
              f' {c["lema1_viola"]} con violación, siempre coinciden')
        decir(f'Lema 2: {c["lema2"]} casos, {c["lema2_pesadas"]} con alguna pareja pesada, la inclusión siempre vale')
        decir(f'Lema 3: {c["lema3"]} casos admisibles, {c["lema3_pesadas"]} con alguna pareja pesada,'
              ' la inclusión siempre vale')
        prueba_escala_grande()
    except Hallazgo as exc:
        FALLOS.append(('lemas', str(exc)))
        decir(f'   FALLO: {exc}')
    decir('')
    decir('== Ejemplos fijos')
    for nombre, beta, m, sat, dens in EJEMPLOS + EJEMPLOS_C:
        t1 = time.time()
        try:
            M = generar(nombre, beta, m, sat, azar, dens)
            procesar(M, azar, totales, resumen)
            totales['ejemplos_ok'] += 1
            patrones.append(fmt_sat(M))
        except Hallazgo as exc:
            FALLOS.append((nombre, str(exc)))
            decir(f'   FALLO en {nombre}: {exc}')
        decir(f'   tiempo {time.time() - t1:.1f} s')
    fijos = dict(ideales=totales['ideales'], monomios=totales['monomios'],
                 ternas=totales['ternas'], transiciones=totales['transiciones'])
    decir('')
    decir('== Hipótesis 2: rechazo de un patrón fuera de los casos (a), (b), (c)')
    try:
        prueba_rechazo(Random(SEMILLA + 11))
    except Hallazgo as exc:
        FALLOS.append(('rechazo', str(exc)))
        decir(f'   FALLO: {exc}')
    decir('')
    decir('== Prueba negativa del orden de bloques en patrones (c)')
    try:
        tn = prueba_orden_bloques(Random(SEMILLA + 13))
        decir(f'resumen sobre {len(EJEMPLOS_C)} ejemplos (c): orden "empate" cambia la forma o la inclusión en'
              f' {tn["empate_cambia"]} (forma {tn["empate_forma"]}, violación {tn["empate_viola"]});'
              f' orden "total" en {tn["total_cambia"]} (forma {tn["total_forma"]}, violación {tn["total_viola"]})')
        if not (tn['empate_viola'] >= 1 or tn['total_viola'] >= 1):
            decir('   AVISO: ninguna variante de orden produjo violación de inclusión; solo cambia la forma del §3')
        exigir(tn['empate_cambia'] + tn['total_cambia'] >= 2, 'la prueba de orden no detectó nada')
    except Hallazgo as exc:
        FALLOS.append(('orden de bloques', str(exc)))
        decir(f'   FALLO: {exc}')
    decir('')
    decir('== Barrido aleatorio (semillas fijas)')
    tot_b = Counter()
    ok, falla, pats, tipos = barrido(BARRIDO, tot_b)
    decir(f'{ok} ejemplos ok de {BARRIDO}, fallos {len(falla)};'
          f' ideales {tot_b["ideales"]}, monomios {tot_b["monomios"]}')
    decir('   cobertura:', ', '.join(f'{k}={v}' for k, v in sorted(tipos.items())))
    decir('   patrones Sat distintos:', len(pats))
    for pat, c in sorted(pats.items()):
        decir(f'     {pat}: {c}')
    for nombre, msg in falla:
        FALLOS.append((nombre, msg))
        decir(f'   FALLO {nombre}: {msg}')
    for clave in ('ideales', 'monomios', 'transiciones', 'ternas'):
        totales[clave] += tot_b[clave]
    totales['barrido_ok'] += ok
    decir('')
    decir('== Totales')
    decir(f'ejemplos fijos ok: {totales["ejemplos_ok"]} de {len(EJEMPLOS) + len(EJEMPLOS_C)}')
    decir(f'ejemplos del barrido ok: {totales["barrido_ok"]}')
    decir(f'ideales verificados: {totales["ideales"]} (fijos {fijos["ideales"]})')
    decir(f'monomios verificados: {totales["monomios"]} (fijos {fijos["monomios"]})')
    decir(f'ternas: {totales["ternas"]}; transiciones de inclusión: {totales["transiciones"]}')
    decir(f'planes de clase: {totales["planes"]}; con lectura estricta de s_j (sin la letra del separador)'
          f' el test falla en {totales["lectura_estricta_falla"]}')
    for tipo, c in resumen.items():
        decir(f'variante {tipo} (ejemplos fijos): aplicable en {c["aplicable"]},'
              f' violación detectada en {c["detectada"]}')
        if c['detectada'] < 2:
            FALLOS.append((f'variante {tipo}', 'detectada en menos de dos ejemplos'))
            decir(f'   FALLO: la variante {tipo} se detectó en menos de dos ejemplos')
    decir('patrones de Sat de los ejemplos fijos:', '; '.join(patrones))
    decir(f'tiempo total {time.time() - t0:.1f} s')
    decir('RESULTADO:', 'todo pasa' if not FALLOS else f'{len(FALLOS)} fallos')
    SALIDA.write_text('\n'.join(LINEAS) + '\n', encoding='utf-8')
    return 1 if FALLOS else 0


if __name__ == '__main__':
    sys.exit(main())
