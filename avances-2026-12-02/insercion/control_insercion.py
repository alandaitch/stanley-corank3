#!/usr/bin/env python3
"""Control independiente de las tablas de filas y de la insercion.

Solo biblioteca estandar. Implementado desde las definiciones del encargo.
No importa ningun otro programa del repositorio. Lee solo filas_*.json.
"""
import itertools
import json
import os
import random
import sys
import time

DIR = os.path.dirname(os.path.abspath(__file__))
NOMBRES = ["una", "paralelogramo", "paralelogramomas1", "n5", "n6a", "n6b",
           "triple", "n7", "d8"]
NEG = ["paralelogramo", "d8"]
N_INST = 300
N_RAND = 200
SEMILLA = 20261203


# ----------------------------------------------------------------------
# Posiciones
# ----------------------------------------------------------------------
def tabla_pos(k, fusiones):
    """dict (x,y) con x<y -> id de posicion. Valida los grupos de fusion."""
    pos = {}
    problemas = []
    usadas = set()
    for gi, grupo in enumerate(fusiones):
        vistos = set()
        for x, y in grupo:
            if x == y or not (0 <= x < k and 0 <= y < k):
                problemas.append("recta invalida %r" % ([x, y],))
            if x in vistos or y in vistos:
                problemas.append("grupo %d no disjunto" % gi)
            vistos.add(x)
            vistos.add(y)
            key = (min(x, y), max(x, y))
            if key in usadas:
                problemas.append("recta %r en dos grupos" % (key,))
            usadas.add(key)
            pos[key] = ("g", gi)
    for x in range(k):
        for y in range(x + 1, k):
            if (x, y) not in pos:
                pos[(x, y)] = ("l", x, y)
    return pos, problemas


def pid(pos, x, y):
    return pos[(x, y) if x < y else (y, x)]


# ----------------------------------------------------------------------
# Condiciones exactas en la camara
# ----------------------------------------------------------------------
def forma_ok(c):
    """c: lista de coeficientes indexada por indice de sigma (0 = r_1).
    Devuelve None si vale en toda la camara, o el j (1-based) fallido
    ('r1' si c_1 != 0)."""
    if c[0] != 0:
        return "r1"
    acc = 0
    for j in range(1, len(c)):
        acc += c[j]
        if acc < 0:
            return j + 1  # prefijo hasta r_{j+1} (1-based)
    return None


def coef_tabla(sigma, posf, omega_ids):
    """Para cada s (1-based, 1..n-1) lista C[s][i] de vectores de coeficientes
    de D_s(P_i), P_i = primeros i de omega. Vectores indexados 0..n-1 por
    indice de sigma. Devuelve dict s -> lista de tuplas."""
    n = len(sigma)
    N = len(omega_ids)
    res = {}
    for s in range(1, n):
        # indices 0-based: r_s = sigma[s-1], r_{s+1} = sigma[s]
        por_pos = {}
        for t in range(s, n):  # t 0-based, ficha r_{t+1} con t+1 > s
            p = posf(sigma[s - 1], sigma[t])
            por_pos.setdefault(p, []).append((t, +1))
        for t in range(s + 1, n):  # t+1 > s+1
            p = posf(sigma[s], sigma[t])
            por_pos.setdefault(p, []).append((t, -1))
        c = [0] * n
        lista = [tuple(c)]
        for p in omega_ids:
            for t, sg in por_pos.get(p, ()):
                c[t] += sg
            lista.append(tuple(c))
        res[s] = lista
    return res


def chequeo_exacto(sigma, posf, omega_ids, con_na=True):
    """Devuelve (viol_F, viol_NA): listas de dicts con el caso."""
    n = len(sigma)
    N = len(omega_ids)
    C = coef_tabla(sigma, posf, omega_ids)
    idx = {p: i for i, p in enumerate(omega_ids)}
    vF, vNA = [], []
    for s in range(1, n):
        for i in range(N + 1):
            c = C[s][i]
            f = forma_ok(list(c))
            if f is not None:
                vF.append(dict(s=s, P=i, cond="D>=0", forma=list(c), j=f))
            u = [-x for x in c]
            u[s] += 1  # a(r_{s+1}) esta en indice s (0-based)
            f = forma_ok(u)
            if f is not None:
                vF.append(dict(s=s, P=i, cond="D<=a(r_s+1)", forma=u, j=f))
        if con_na:
            for t in range(s + 1, n):  # t 0-based: ficha r_{t+1}, t+1>s+1
                i = idx[posf(sigma[s - 1], sigma[t])]
                c = C[s][i]  # posiciones estrictamente anteriores
                u = [-x for x in c]
                u[s] += 1
                u[t] -= 1
                f = forma_ok(u)
                if f is not None:
                    vNA.append(dict(s=s, t=t + 1, S=i, cond="NA",
                                    forma=u, j=f))
    return vF, vNA


# ----------------------------------------------------------------------
# Evaluacion numerica directa con pesos concretos
# ----------------------------------------------------------------------
def numerico(sigma, posf, omega_ids, a, con_na=True):
    """a: dict punto -> peso. Devuelve (violF, violNA) como listas de tuplas."""
    n = len(sigma)
    N = len(omega_ids)
    idx = {p: i for i, p in enumerate(omega_ids)}
    vF, vNA = [], []
    for s in range(1, n):
        add = [0] * (N + 2)
        for t in range(s, n):
            add[idx[posf(sigma[s - 1], sigma[t])] + 1] += a[sigma[t]]
        for t in range(s + 1, n):
            add[idx[posf(sigma[s], sigma[t])] + 1] -= a[sigma[t]]
        D = [0] * (N + 1)
        acc = 0
        for i in range(N + 1):
            acc += add[i]
            D[i] = acc  # D[i]: posiciones con indice < i
        tope = a[sigma[s]]
        for i in range(N + 1):
            if D[i] < 0 or D[i] > tope:
                vF.append((s, i, D[i], tope))
        if con_na:
            for t in range(s + 1, n):
                i = idx[posf(sigma[s - 1], sigma[t])]
                if D[i] + a[sigma[t]] > tope:
                    vNA.append((s, t + 1, i, D[i] + a[sigma[t]], tope))
    return vF, vNA


def vector_camara(sigma, rng):
    n = len(sigma)
    modo = rng.randrange(4)
    if modo == 0:
        vals = [rng.randint(0, 3) for _ in range(n - 1)]
    elif modo == 1:
        vals = [rng.randint(0, 50) for _ in range(n - 1)]
    elif modo == 2:
        vals = [2 ** rng.randint(0, 8) if rng.random() < 0.8 else 0
                for _ in range(n - 1)]
    else:
        vals = [rng.randint(0, 10 ** 4) for _ in range(n - 1)]
    vals.sort(reverse=True)
    a = {sigma[0]: rng.randint(-30, 30)}
    for i, v in enumerate(vals):
        a[sigma[i + 1]] = v
    return a


def rayos_camara(sigma):
    n = len(sigma)
    out = []
    for sg in (1, -1):
        a = {x: 0 for x in sigma}
        a[sigma[0]] = sg
        out.append(a)
    for j in range(2, n + 1):  # 1 en r_2..r_j
        a = {x: 0 for x in sigma}
        for i in range(1, j):
            a[sigma[i]] = 1
        out.append(a)
    return out


# ----------------------------------------------------------------------
# Grupo G, orbitas
# ----------------------------------------------------------------------
def grupo_G(k, fusiones):
    grupos = frozenset(
        frozenset(frozenset(r) for r in g) for g in fusiones)
    G = []
    for g in itertools.permutations(range(k)):
        im = frozenset(
            frozenset(frozenset(g[x] for x in r) for r in grp)
            for grp in grupos)
        if im == grupos:
            G.append(g)
    return G


def aplicar(g, o):
    return tuple(g[x] for x in o)


def cobertura(k, G, ordenes):
    T = set(tuple(o) for o in ordenes)
    visto = {}
    norb = 0
    for o in itertools.permutations(range(k)):
        if o in visto:
            continue
        orb = set(aplicar(g, o) for g in G)
        for p in orb:
            visto[p] = norb
        norb += 1
    cubiertas = set(visto[t] for t in T if t in visto)
    sin_cubrir = None
    if len(cubiertas) < norb:
        for o, r in visto.items():
            if r not in cubiertas:
                sin_cubrir = o
                break
    return norb, len(cubiertas), sin_cubrir, len(T)


# ----------------------------------------------------------------------
# Afirmacion 1
# ----------------------------------------------------------------------
def afirmacion1(nombre, sufijo, log, con_na_exigido, muestra=None, cob=True):
    path = os.path.join(DIR, "filas_%s_%s.json" % (nombre, sufijo))
    d = json.load(open(path))
    k = d["k"]
    fus = d["fusiones"]
    filas = d["filas"]
    pos, probs = tabla_pos(k, fus)
    posf = lambda x, y: pid(pos, x, y)
    todas = sorted(set(pos.values()), key=repr)
    r = dict(nombre=nombre, sufijo=sufijo, k=k, fusiones=fus, filas=len(filas),
             sin=d["sin"], probs_fus=probs, falla_F=0, falla_NA=0,
             falla_forma=0, falla_omega=0, discrepancias=0, ej=[],
             ordenes=[f["orden"] for f in filas], viol_F_filas=[],
             viol_NA_filas=[])
    rng = random.Random(SEMILLA + sum(map(ord, nombre)))
    for fi, f in enumerate(filas):
        orden, sigma = f["orden"], f["sigma"]
        # forma
        ok_forma = (sorted(orden) == list(range(k)) and
                    sorted(sigma) == list(range(k)) and
                    sigma[1:] == [x for x in orden if x != sigma[0]])
        if not ok_forma:
            r["falla_forma"] += 1
            r["ej"].append("fila %d: forma de sigma/orden incorrecta: "
                           "orden=%r sigma=%r" % (fi, orden, sigma))
        # omega
        ids = []
        bad = False
        for rec in f["omega"]:
            x, y = rec
            if x == y or not (0 <= x < k and 0 <= y < k):
                bad = True
                break
            ids.append(posf(x, y))
        if bad or len(ids) != len(set(ids)) or set(ids) != set(todas):
            r["falla_omega"] += 1
            r["ej"].append("fila %d: omega no lista cada posicion una vez "
                           "(len=%d, distintas=%d, esperadas=%d)"
                           % (fi, len(ids), len(set(ids)), len(todas)))
            continue
        if not ok_forma:
            continue
        vF, vNA = chequeo_exacto(sigma, posf, ids)
        if vF:
            r["falla_F"] += 1
            r["viol_F_filas"].append(fi)
            if len(r["ej"]) < 12:
                v = vF[0]
                r["ej"].append("fila %d viola F: sigma=%r s=%d P=%d(%s) "
                               "%s forma=%r (prefijo falla en j=%s)"
                               % (fi, sigma, v["s"], v["P"],
                                  "primeros %d de omega" % v["P"], v["cond"],
                                  v["forma"], v["j"]))
        if vNA:
            r["falla_NA"] += 1
            r["viol_NA_filas"].append(fi)
            if len(r["ej"]) < 12 and con_na_exigido:
                v = vNA[0]
                r["ej"].append("fila %d viola NA: sigma=%r s=%d t=%d "
                               "forma=%r (j=%s)" % (fi, sigma, v["s"],
                                                    v["t"], v["forma"], v["j"]))
        if muestra is not None and fi not in muestra:
            continue
        # control cruzado numerico
        vecs = rayos_camara(sigma) + [vector_camara(sigma, rng)
                                      for _ in range(N_RAND)]
        nf = nna = 0
        for a in vecs:
            nvF, nvNA = numerico(sigma, posf, ids, a)
            nf += bool(nvF)
            nna += bool(nvNA)
        if bool(vF) != bool(nf) or bool(vNA) != bool(nna):
            r["discrepancias"] += 1
            r["ej"].append("DISCREPANCIA exacto/numerico fila %d: exactoF=%s "
                           "numF=%d exactoNA=%s numNA=%d"
                           % (fi, bool(vF), nf, bool(vNA), nna))
    if not cob:
        return r
    # cobertura
    G = grupo_G(k, fus)
    norb, ncub, sc, nd = cobertura(k, G, r["ordenes"])
    r.update(G=len(G), orbitas=norb, cubiertas=ncub, sin_cubrir=sc,
             ordenes_distintos=nd)
    r["G_lista"] = G
    return r


# ----------------------------------------------------------------------
# Afirmacion 2
# ----------------------------------------------------------------------
def inv(g):
    h = [0] * len(g)
    for i, x in enumerate(g):
        h[x] = i
    return tuple(h)


def construir_fila_nucleo(r1, orden_nuc, G, tabla_por_orden):
    """Devuelve (sigma, omega_lineas) del nucleo para el orden dado o None."""
    o = tuple(orden_nuc)
    if o in tabla_por_orden:
        f = tabla_por_orden[o]
        return list(f["sigma"]), [tuple(x) for x in f["omega"]], None
    for g in G:
        go = aplicar(g, o)
        if go in tabla_por_orden:
            f = tabla_por_orden[go]
            gi = inv(g)
            sigma = [gi[x] for x in f["sigma"]]
            om = [(gi[x], gi[y]) for x, y in f["omega"]]
            return sigma, om, g
    return None


def insertar(sigma, omega, e, peso, posf):
    """Inserta el punto privado e. omega: lista de ids de posicion."""
    n = len(sigma)
    # j: mayor indice (1-based) tal que r_i, 2<=i<=j van antes que e
    def antes(x):  # x va antes que e en peso decreciente, desempate indice menor
        return (-peso[x], x) < (-peso[e], e)
    j = 1
    while j < n and antes(sigma[j]):  # sigma[j] es r_{j+1}
        j += 1
    nuevo_sigma = sigma[:j] + [e] + sigma[j:]
    bloque = [posf(e, sigma[i]) for i in range(j)]
    antes_de = {}
    for t in range(j, n):  # fichas r_{t+1}, t+1 > j
        antes_de[posf(sigma[j - 1], sigma[t])] = posf(e, sigma[t])
    nuevo = list(bloque)
    for p in omega:
        if p in antes_de:
            nuevo.append(antes_de[p])
        nuevo.append(p)
    return nuevo_sigma, nuevo


def gen_pesos(k0, m, fam, rng):
    n = k0 + m
    if fam == 0:  # chicos con muchos empates
        w = [rng.randint(1, 3) for _ in range(n)]
    elif fam == 1:  # grandes
        w = [rng.randint(1, 10 ** 6) for _ in range(n)]
    elif fam == 2:  # potencias de 2
        w = [2 ** rng.randint(0, 12) for _ in range(n)]
    elif fam == 3:  # privados mas pesados que el nucleo
        w = [rng.randint(1, 5) for _ in range(k0)] + \
            [rng.randint(6, 10 ** 3) for _ in range(m)]
    elif fam == 4:  # privados mas livianos
        w = [rng.randint(5, 50) for _ in range(k0)] + \
            [rng.randint(1, 4) for _ in range(m)]
    elif fam == 5:  # todos iguales
        v = rng.randint(1, 9)
        w = [v] * n
    elif fam == 6:  # privados potencias de 2 muy grandes
        w = [2 ** rng.randint(0, 4) for _ in range(k0)] + \
            [2 ** rng.randint(5, 20) for _ in range(m)]
    else:  # mezcla con empates entre nucleo y privados
        w = [rng.choice([1, 2, 4, 8, 16, 100]) for _ in range(n)]
    return w


def afirmacion2(nombre, sufijo, log, tabla, extra=None):
    path = os.path.join(DIR, "filas_%s_%s.json" % (nombre, sufijo))
    d = json.load(open(path))
    k0 = d["k"]
    fus = d["fusiones"]
    pos, _ = tabla_pos(k0, fus)
    G = grupo_G(k0, fus)
    por_orden = {}
    for f in d["filas"]:
        por_orden.setdefault(tuple(f["orden"]), f)
    rng = random.Random(SEMILLA * 7 + sum(map(ord, nombre + sufijo)))
    inst = fallas = sin_cob = 0
    sin_set = set(tuple(o) for o in d.get("sin", []))
    omitidas = 0
    ejemplos = []
    pos_totales_ok = True
    for it in range(N_INST):
        m = rng.randint(0, 5) if it >= 12 else it % 6  # cubre m=0..5 seguro
        fam = it % 8
        w = gen_pesos(k0, m, fam, rng)
        peso = {x: w[x] for x in range(k0 + m)}
        orden_nuc = sorted(range(k0), key=lambda x: (-peso[x], x))
        res = construir_fila_nucleo(None, orden_nuc, G, por_orden)
        inst += 1
        if res is None and sin_set and any(
                aplicar(g, tuple(orden_nuc)) in sin_set for g in G):
            omitidas += 1  # orden de "sin": no hay fila que insertar
            inst -= 1
            continue
        if res is None:
            sin_cob += 1
            fallas += 1
            if len(ejemplos) < 6:
                ejemplos.append("it=%d: orden del nucleo %r sin g en G que lo "
                                "lleve a la tabla (pesos=%r)"
                                % (it, orden_nuc, w))
            continue
        sigma, om_lineas, g = res

        def posf(x, y):
            if x < k0 and y < k0:
                return pid(pos, x, y)
            return ("l", min(x, y), max(x, y))
        omega = [posf(x, y) for x, y in om_lineas]
        privados = list(range(k0, k0 + m))
        rng.shuffle(privados)
        for e in privados:
            sigma, omega = insertar(sigma, omega, e, peso, posf)
        n = k0 + m
        # sanidad estructural
        todas = set()
        for x in range(n):
            for y in range(x + 1, n):
                todas.add(posf(x, y))
        estruct = (sorted(sigma) == list(range(n)) and
                   len(omega) == len(set(omega)) and set(omega) == todas)
        vF, _ = numerico(sigma, posf, omega, peso, con_na=False)
        if (not estruct) or vF:
            fallas += 1
            if len(ejemplos) < 6:
                ejemplos.append(
                    "it=%d k0=%d m=%d pesos=%r g=%r orden_nuc=%r "
                    "orden_privados=%r estructura_ok=%s sigma_final=%r "
                    "primera_violacion(s,i,D,tope)=%r"
                    % (it, k0, m, w, g, orden_nuc, privados, estruct, sigma,
                       vF[0] if vF else None))
    if extra is not None:
        extra["omitidas"] = omitidas
    return inst, fallas, sin_cob, ejemplos


# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# Seccion nueva: archivos m23 / m33, cobertura con "sin", busqueda exhaustiva
# ----------------------------------------------------------------------
def cobertura_sin(k, G, ordenes, sin):
    """Orbitas de G sobre las k! permutaciones. Compara con filas y sin."""
    visto = {}
    norb = 0
    for o in itertools.permutations(range(k)):
        if o in visto:
            continue
        for g in G:
            visto[aplicar(g, o)] = norb
        norb += 1
    of = [visto[tuple(o)] for o in ordenes]
    os_ = [visto[tuple(o)] for o in sin]
    sf, ss = set(of), set(os_)
    ambos_literal = len(set(map(tuple, ordenes)) & set(map(tuple, sin)))
    cubiertas = sf | ss
    return dict(orbitas=norb, en_filas=len(sf), en_sin=len(ss),
                sin_cubrir=norb - len(cubiertas),
                rep_filas=len(of) - len(sf), rep_sin=len(os_) - len(ss),
                orbita_en_ambos=len(sf & ss), orden_en_ambos=ambos_literal)


class Busqueda:
    """Programacion dinamica sobre subconjuntos de posiciones para un sigma."""

    def __init__(self, k, fus, sigma):
        self.k = k
        self.sigma = list(sigma)
        pos, _ = tabla_pos(k, fus)
        self.posf = lambda x, y: pid(pos, x, y)
        ids = sorted(set(pos.values()), key=repr)
        self.ids = ids
        self.N = len(ids)
        bit = {p: i for i, p in enumerate(ids)}
        self.bit = bit
        n = k
        cont = [[[] for _ in range(self.N)] for _ in range(n)]  # [s][x]
        for s in range(1, n):
            for t in range(s, n):
                cont[s][bit[self.posf(sigma[s - 1], sigma[t])]].append((t, +1))
            for t in range(s + 1, n):
                cont[s][bit[self.posf(sigma[s], sigma[t])]].append((t, -1))
        self.cambia = [[(s, cont[s][x]) for s in range(1, n) if cont[s][x]]
                       for x in range(self.N)]
        self.anclas = [[] for _ in range(self.N)]
        for s in range(1, n):
            for t in range(s + 1, n):
                self.anclas[bit[self.posf(sigma[s - 1], sigma[t])]].append((s, t))

    @staticmethod
    def ok_s(c, s):
        acc = 0
        for j in range(1, len(c)):
            acc += c[j]
            if acc < 0:
                return False
        if c[0] != 0:
            return False
        acc = 0
        for j in range(1, len(c)):
            acc += (1 if j == s else 0) - c[j]
            if acc < 0:
                return False
        return (1 if s == 0 else 0) - c[0] == 0

    def correr(self):
        n = self.k
        N = self.N
        cero = tuple(tuple([0] * n) for _ in range(n - 1))
        cur = {0: cero}
        curNA = {0}
        parF = {}
        parNA = {}
        maxNA = 0
        tot_F = tot_NA = 1
        for paso in range(N):
            nxt = {}
            bad = set()
            nxtNA = set()
            for mask, vecs in cur.items():
                isna = mask in curNA
                for x in range(N):
                    if (mask >> x) & 1:
                        continue
                    child = mask | (1 << x)
                    if child in bad:
                        continue
                    if child not in nxt:
                        out = list(vecs)
                        good = True
                        for s, ch in self.cambia[x]:
                            v = list(out[s - 1])
                            for t, sg in ch:
                                v[t] += sg
                            if not self.ok_s(v, s):
                                good = False
                                break
                            out[s - 1] = tuple(v)
                        if not good:
                            bad.add(child)
                            continue
                        nxt[child] = tuple(out)
                        parF[child] = (mask, x)
                    if isna and child not in nxtNA:
                        okna = True
                        for s, t in self.anclas[x]:
                            u = [-q for q in vecs[s - 1]]
                            u[s] += 1
                            u[t] -= 1
                            if forma_ok(u) is not None:
                                okna = False
                                break
                        if okna:
                            nxtNA.add(child)
                            parNA[child] = (mask, x)
            cur, curNA = nxt, nxtNA
            tot_F += len(cur)
            tot_NA += len(curNA)
            if curNA:
                maxNA = paso + 1
            if not cur:
                break
        full = (1 << N) - 1
        res = dict(existeF=(full in cur), existeNA=(full in curNA),
                   maxNA=maxNA, estados_F=tot_F, estados_NA=tot_NA,
                   N=N, verif=None)
        for clave, par, ok in (("F", parF, res["existeF"]),
                               ("NA", parNA, res["existeNA"])):
            if not ok:
                continue
            m = full
            camino = []
            while m:
                pm, x = par[m]
                camino.append(x)
                m = pm
            camino.reverse()
            om = [self.ids[x] for x in camino]
            vF, vNA = chequeo_exacto(self.sigma, self.posf, om)
            if clave == "F":
                res["verifF"] = (not vF)
            else:
                res["verifNA"] = (not vF and not vNA)
            res["omega_" + clave] = om
        return res

    def tabla_acepta(self, omega_ids):
        """Camina el omega de la tabla por la misma maquinaria de la DP."""
        n = self.k
        vecs = tuple(tuple([0] * n) for _ in range(n - 1))
        for p in omega_ids:
            x = self.bit[p]
            for s, t in self.anclas[x]:
                u = [-q for q in vecs[s - 1]]
                u[s] += 1
                u[t] -= 1
                if forma_ok(u) is not None:
                    return False
            out = list(vecs)
            for s, ch in self.cambia[x]:
                v = list(out[s - 1])
                for t, sg in ch:
                    v[t] += sg
                if not self.ok_s(v, s):
                    return False
                out[s - 1] = tuple(v)
            vecs = tuple(out)
        return True


PEDIDOS = ["m23_000011", "m23_001001", "m23_001010", "m23_001011",
           "m23_001110", "m23_011011", "m23_011101", "m33_000011011",
           "m33_000011101", "m33_001001110", "m33_001010101",
           "m33_001011110", "m33_001110110", "m33_011101110"]


def seccion_nueva(log):
    t0 = time.process_time()
    log("")
    log("=" * 70)
    log("SECCION NUEVA: archivos m23 / m33")
    log("=" * 70)
    todos = sorted(f[len("filas_"):-len("_na.json")]
                   for f in os.listdir(DIR)
                   if (f.startswith("filas_m23_") or
                       f.startswith("filas_m33_")) and f.endswith("_na.json"))
    nombres = [n for n in todos if n in PEDIDOS]
    extras = [n for n in todos if n not in PEDIDOS]
    faltan = [n for n in PEDIDOS if n not in todos]
    log("archivos pedidos: %d (faltan: %r)" % (len(nombres), faltan))
    log("archivos NO listados en el encargo, procesados aparte: %r" % extras)
    tF = tNA = tfilas = tfallas = tinst = tfi = 0
    datos = {}
    tot_extra = [0, 0, 0, 0]  # filas, fallas_tabla, inst, fallas_ins
    for nombre in nombres + extras:
        ped = nombre in PEDIDOS
        d = json.load(open(os.path.join(DIR, "filas_%s_na.json" % nombre)))
        datos[nombre] = d
        k = d["k"]
        rs = random.Random(SEMILLA + 99 + sum(map(ord, nombre)))
        muestra = set(rs.sample(range(len(d["filas"])),
                                min(300, len(d["filas"]))))
        r = afirmacion1(nombre, "na", log, True, muestra=muestra, cob=False)
        G = grupo_G(k, d["fusiones"])
        cv = cobertura_sin(k, G, r["ordenes"], d["sin"])
        extra = {}
        inst, fallas, sin_cob, ej2 = afirmacion2(nombre, "na", log, None,
                                                 extra)
        sin_ok = all(sorted(o) == list(range(k)) for o in d["sin"])
        malos_cob = (cv["sin_cubrir"] + cv["rep_filas"] + cv["rep_sin"] +
                     cv["orbita_en_ambos"] + cv["orden_en_ambos"] +
                     (0 if sin_ok else 1))
        ft = (r["falla_F"] + r["falla_NA"] + r["falla_forma"] +
              r["falla_omega"] + len(r["probs_fus"]) + r["discrepancias"] +
              malos_cob)
        if ped:
            tfilas += r["filas"]
            tfallas += ft
            tinst += inst
            tfi += fallas
            tF += r["falla_F"]
            tNA += r["falla_NA"]
        else:
            for i_, v_ in enumerate((r["filas"], ft, inst, fallas)):
                tot_extra[i_] += v_
        log("[%s]%s k=%d |G|=%d filas=%d sin=%d fusiones_validas=%s"
            % (nombre, "" if ped else " (NO PEDIDO)", k, len(G), r["filas"], len(d["sin"]),
               not r["probs_fus"]))
        log("   fallan_F=%d fallan_NA=%d falla_forma_sigma=%d falla_omega=%d "
            "discrepancias_en_muestra(%d filas)=%d"
            % (r["falla_F"], r["falla_NA"], r["falla_forma"],
               r["falla_omega"], len(muestra), r["discrepancias"]))
        log("   cobertura: orbitas_totales=%d en_filas=%d en_sin=%d "
            "sin_cubrir=%d | filas_repetidas_en_orbita=%d "
            "sin_repetidas_en_orbita=%d orbitas_en_ambos=%d "
            "ordenes_literales_en_ambos=%d"
            % (cv["orbitas"], cv["en_filas"], cv["en_sin"], cv["sin_cubrir"],
               cv["rep_filas"], cv["rep_sin"], cv["orbita_en_ambos"],
               cv["orden_en_ambos"]))
        log("   insercion: instancias=%d fallas=%d (sin cobertura=%d, "
            "omitidas por orden en sin=%d)"
            % (inst, fallas, sin_cob, extra.get("omitidas", 0)))
        for e in r["ej"][:6]:
            log("   !! " + e)
        for e in ej2:
            log("   !! INS " + e)
    log("")
    log("--- Parte 2: busqueda exhaustiva sobre los ordenes de \"sin\" ---")
    log("(por orden y por r_1: existe fila solo-F / existe fila insertable)")
    sin_files = [n for n in nombres if datos[n]["sin"]]
    log("archivos pedidos con sin no vacio: %r" % sin_files)
    confirma = True
    resumen_F = []
    for nombre in sin_files:
        d = datos[nombre]
        k = d["k"]
        log("[%s] k=%d" % (nombre, k))
        for o in d["sin"]:
            fila = []
            for r1 in range(k):
                sigma = [r1] + [y for y in o if y != r1]
                res = Busqueda(k, d["fusiones"], sigma).correr()
                if res["existeNA"]:
                    confirma = False
                if res["existeF"]:
                    resumen_F.append((nombre, o, r1))
                extra = ""
                if res["existeF"] and not res["verifF"]:
                    extra += " VERIF_F_FALLA"
                if res["existeNA"] and not res["verifNA"]:
                    extra += " VERIF_NA_FALLA"
                fila.append("r1=%d: F=%s NA=%s (max |S| NA=%d/%d)%s"
                            % (r1, "si" if res["existeF"] else "no",
                               "si" if res["existeNA"] else "no",
                               res["maxNA"], res["N"], extra))
            log("   orden %r" % (o,))
            for l in fila:
                log("      " + l)
    log("RESULTADO parte 2: %s" % (
        "se confirma: ningun orden de sin tiene fila insertable con ningun r_1"
        if confirma else
        "NO SE CONFIRMA: hay filas insertables para ordenes de sin"))
    log("ordenes/r_1 con fila que cumple solo (F): %d" % len(resumen_F))
    for x in resumen_F:
        log("   %s orden=%r r1=%d" % x)
    log("")
    log("--- Parte 2b: lo mismo para archivos NO pedidos con sin no vacio "
        "(no entran en los totales) ---")
    conf_x = True
    for nombre in [n for n in extras if datos[n]["sin"]]:
        d = datos[nombre]
        k = d["k"]
        log("[%s] (NO PEDIDO) k=%d" % (nombre, k))
        for o in d["sin"]:
            cel = []
            for r1 in range(k):
                sigma = [r1] + [y for y in o if y != r1]
                res = Busqueda(k, d["fusiones"], sigma).correr()
                if res["existeNA"]:
                    conf_x = False
                cel.append("r1=%d F=%s NA=%s" % (r1, "si" if res["existeF"]
                           else "no", "si" if res["existeNA"] else "no"))
            log("   orden %r: %s" % (o, "; ".join(cel)))
    log("RESULTADO parte 2b: %s" % ("sin fila insertable en ninguno" if conf_x
                                    else "HAY filas insertables"))
    log("")
    log("--- Control de la busqueda: 20 ordenes tomados de \"filas\" ---")
    rc = random.Random(SEMILLA + 5)
    elegidos = []
    reparto = {sin_files[0]: 7, sin_files[1]: 7, sin_files[2]: 6} \
        if len(sin_files) == 3 else {n: 20 // len(sin_files)
                                     for n in sin_files}
    for nombre in sin_files:
        filas = datos[nombre]["filas"]
        for i in rc.sample(range(len(filas)), reparto[nombre]):
            elegidos.append((nombre, i))
    control_ok = True
    for nombre, i in elegidos:
        d = datos[nombre]
        k = d["k"]
        f = d["filas"][i]
        o = f["orden"]
        pos, _ = tabla_pos(k, d["fusiones"])
        om_ids = [pid(pos, x, y) for x, y in f["omega"]]
        r1t = f["sigma"][0]
        feas = []
        feasF = []
        acepta = None
        for r1 in range(k):
            sigma = [r1] + [y for y in o if y != r1]
            b = Busqueda(k, d["fusiones"], sigma)
            res = b.correr()
            if res["existeNA"]:
                feas.append(r1)
                if not res["verifNA"]:
                    control_ok = False
            if res["existeF"]:
                feasF.append(r1)
            if r1 == r1t:
                acepta = b.tabla_acepta(om_ids)
        ok = (r1t in feas) and acepta
        if not ok:
            control_ok = False
        log("   %s fila %d orden=%r r1_tabla=%d: r1 con fila insertable=%r "
            "r1 con solo-F=%r, DP acepta omega de tabla=%s -> %s"
            % (nombre, i, o, r1t, feas, feasF, acepta,
               "OK" if ok else "FALLA"))
    log("RESULTADO control: %s" % ("la busqueda encuentra fila insertable "
                                   "para el r_1 de la tabla en los 20 ordenes"
                                   if control_ok else
                                   "FALLA EL CONTROL DE LA BUSQUEDA"))
    log("")
    log("tiempo CPU seccion nueva: %.1f s" % (time.process_time() - t0))
    log("EXTRA (no pedidos): filas %d fallas_tabla %d instancias_insercion %d "
        "fallas_insercion %d" % tuple(tot_extra))
    log("TOTAL2 archivos %d filas %d fallas_F %d fallas_NA %d "
        "fallas_tabla %d instancias_insercion %d fallas_insercion %d "
        "parte2_confirma %s control_ok %s"
        % (len(nombres), tfilas, tF, tNA, tfallas, tinst, tfi, confirma,
           control_ok))


def main():
    t0 = time.process_time()
    out = open(os.path.join(DIR, "control_insercion.log"), "w")

    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()

    tot_filas = tot_fallas_tabla = tot_inst = tot_fall_ins = 0
    log("CONTROL INDEPENDIENTE DE INSERCION  semilla=%d" % SEMILLA)
    log("")
    log("=== Afirmacion 1a/1b y 2 sobre tablas _na ===")
    for nombre in NOMBRES:
        r = afirmacion1(nombre, "na", log, True)
        inst, fallas, sin_cob, ej2 = afirmacion2(nombre, "na", log, None)
        fallas_tabla = (r["falla_F"] + r["falla_NA"] + r["falla_forma"] +
                        r["falla_omega"] + len(r["probs_fus"]) +
                        (0 if r["sin"] == [] else 1) +
                        (r["orbitas"] - r["cubiertas"]) + r["discrepancias"])
        tot_filas += r["filas"]
        tot_fallas_tabla += fallas_tabla
        tot_inst += inst
        tot_fall_ins += fallas
        log("[%s] k=%d |G|=%d filas=%d ordenes_distintos=%d sin=%r "
            "fusiones_validas=%s" % (nombre, r["k"], r["G"], r["filas"],
                                     r["ordenes_distintos"], r["sin"],
                                     not r["probs_fus"]))
        log("   fallan_F=%d fallan_NA=%d falla_forma_sigma=%d falla_omega=%d "
            "discrepancias_exacto_vs_numerico=%d"
            % (r["falla_F"], r["falla_NA"], r["falla_forma"],
               r["falla_omega"], r["discrepancias"]))
        log("   cobertura: orbitas_totales=%d cubiertas=%d (k!=%d, |G|*orbitas="
            "%d)%s" % (r["orbitas"], r["cubiertas"],
                       len(list(itertools.permutations(range(r["k"])))) if r["k"] <= 8 else 0,
                       r["G"] * r["orbitas"],
                       "" if r["sin_cubrir"] is None
                       else "  SIN CUBRIR ej: %r" % (r["sin_cubrir"],)))
        log("   insercion: instancias=%d fallas=%d (sin cobertura de orden=%d)"
            % (inst, fallas, sin_cob))
        for e in r["ej"][:8]:
            log("   !! " + e)
        for e in ej2:
            log("   !! INS " + e)
    log("")
    log("=== Afirmacion 1c: tablas _f (solo F pedido) ===")
    for nombre in NEG:
        r = afirmacion1(nombre, "f", log, False)
        inst, fallas, sin_cob, ej2 = afirmacion2(nombre, "f", log, None)
        log("[%s_f] k=%d filas=%d fallan_F=%d fallan_NA=%d falla_forma=%d "
            "falla_omega=%d discrepancias=%d" % (
                nombre, r["k"], r["filas"], r["falla_F"], r["falla_NA"],
                r["falla_forma"], r["falla_omega"], r["discrepancias"]))
        log("   cobertura: orbitas=%d cubiertas=%d" % (r["orbitas"],
                                                      r["cubiertas"]))
        log("   control negativo insercion: instancias=%d fallan=%d "
            "(sin cobertura=%d)" % (inst, fallas, sin_cob))
        if r["viol_NA_filas"]:
            log("   indices de filas que violan NA (primeros 20): %r"
                % (r["viol_NA_filas"][:20],))
        for e in r["ej"][:4]:
            log("   ej: " + e)
        for e in ej2[:2]:
            log("   ej INS: " + e)
    log("")
    log("tiempo CPU: %.1f s" % (time.process_time() - t0))
    log("TOTAL filas %d fallas_tabla %d instancias_insercion %d "
        "fallas_insercion %d" % (tot_filas, tot_fallas_tabla, tot_inst,
                                 tot_fall_ins))
    seccion_nueva(log)
    out.close()


if __name__ == "__main__":
    main()
