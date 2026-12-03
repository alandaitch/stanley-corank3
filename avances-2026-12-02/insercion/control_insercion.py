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
def afirmacion1(nombre, sufijo, log, con_na_exigido):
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


def afirmacion2(nombre, sufijo, log, tabla):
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
    return inst, fallas, sin_cob, ejemplos


# ----------------------------------------------------------------------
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
    out.close()


if __name__ == "__main__":
    main()
