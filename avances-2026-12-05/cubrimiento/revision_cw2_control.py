"""revision_cw2_control: control por cómputo del Teorema CW″ y del Lema R1.

Código propio del revisor (Claude Opus 5.5). Ningún humano lo revisó.
Uso: python3 revision_cw2_control.py SEMILLA SEGUNDOS
"""
import json
import random
import sys
import time
from collections import Counter
from itertools import permutations

import revision_cw2_lib as V
from revision_cw2_lib import AG

MASA_MAX = 70


def pesos(rng, R, L):
    while True:
        a = {r: rng.randint(1, 4) for r in R}
        for p in L:
            a[p] = rng.choice([1, 1, 2, 3, 4, 5, 6])
        if sum(a.values()) <= MASA_MAX:
            return a


def ordenes_que_cumplen(rng, a, rs, pred, tope=720):
    ps = list(permutations(rs))
    rng.shuffle(ps)
    return [list(p) for p in ps[:tope] if pred(list(p))]


def armar_cadena(rng, a, geo, R, lista, pred_interior):
    """Elige órdenes de rayos de adentro hacia afuera. None si no hay."""
    orden = {}
    if not lista:
        return orden
    rs = V.rayos(geo, lista[-1], R)
    ok = ordenes_que_cumplen(rng, a, rs, pred_interior)
    if not ok:
        return None
    orden[lista[-1]] = rng.choice(ok)
    for t in range(len(lista) - 2, -1, -1):
        u, v = lista[t], lista[t + 1]
        rs = V.rayos(geo, u, R)
        ok = ordenes_que_cumplen(rng, a, rs, lambda o: V.c1(a, o, orden[v], v))
        if not ok:
            return None
        orden[u] = rng.choice(ok)
    return orden


def agregar_libre(geo, R, L, a, peso, nombre):
    """N+ = N ∪ {f}, f libre en L."""
    big = [l for l in geo.lines if len(l) >= 3 or (len(l) == 2 and l <= set(L))]
    Lset = frozenset(L)
    big = [l for l in big if l != Lset and not l <= Lset] + [Lset | {nombre}]
    g2 = V.Geo(geo.points + [nombre], big)
    a2 = dict(a)
    a2[nombre] = peso
    return g2, L + [nombre], a2


def main():
    semilla, segs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(semilla)
    t0 = time.time()
    est = Counter()
    fallas = []
    tipos = list(V.TIPOS)
    while time.time() - t0 < segs:
        tipo = rng.choice(tipos)
        geo, R, L, info = V.geometria(tipo, rng)
        a = pesos(rng, R, L)
        colineal = bool(V.TIPOS[tipo][1])
        # Z, X con N'' conservando al menos 2 puntos de L
        nmax = len(L) - 2
        if nmax < 1:
            # agregar libres para poder pelar
            pass
        cand = list(L)
        rng.shuffle(cand)
        nz = rng.randint(0, min(2, nmax)) if nmax >= 0 else 0
        nx = rng.randint(0, min(2, nmax - nz)) if nmax - nz >= 0 else 0
        Z, X = cand[:nz], cand[nz:nz + nx]
        Npp = [p for p in geo.points if p not in Z and p not in X]
        gpp = geo.sub(Npp)
        sigma = list(R)
        rng.shuffle(sigma)
        pila = V.buscar_pila(gpp, a, sigma, rng, presupuesto=4000)
        if pila is None:
            est["sin_pila"] += 1
            continue
        est["pilas"] += 1
        # control de la pila sola (1 eje) en N''
        apila = {p: a[p] for p in Npp}
        ok1, m1 = AG.check_1axis(gpp, apila, pila)
        if not ok1:
            fallas.append(("pila_1eje", info, m1))
            continue
        C, f, u = V.datos_pila(a, pila)
        # ---- positivos: órdenes que cumplen
        oz = V.armar_cadena if False else None
        oz = armar_cadena(rng, a, geo, R, Z, lambda o: V.c_ventana(a, o, C, u))
        ox = armar_cadena(rng, a, geo, R, X, lambda o: V.c_ventana(a, o, C, f))
        if oz is not None and ox is not None:
            et = V.etapas_cert(geo, R, L, Z, X, oz, ox, pila)
            conds = V.condiciones(a, Z, X, oz, ox, C, f, u)
            assert all(v for _, v in conds)
            ok, msg = AG.full_check_3axis(geo, a, et)
            est["pos"] += 1
            if colineal:
                est["pos_colineal"] += 1
            if Z and X:
                est["pos_ZyX"] += 1
                if colineal:
                    est["pos_ZyX_colineal"] += 1
            est["pos_tipo_" + tipo] += 1
            if Z or X:
                est["pos_no_trivial"] += 1
                if colineal:
                    est["pos_no_trivial_colineal"] += 1
                if any(len(c) >= 3 for w in list(oz.values()) + list(ox.values()) for c in w):
                    est["pos_rayo_de_3_o_mas"] += 1
            est["masa_max"] = max(est["masa_max"], sum(a.values()))
            if not ok:
                fallas.append(("positivo", info, a, Z, X, msg))
            else:
                est["pos_ok"] += 1
                # ---- R1 sobre D: uno y dos libres nuevos
                g, LL, aa, ZZ, ozz = geo, L, a, list(Z), dict(oz)
                for paso in range(2):
                    nom = "g%d" % paso
                    g, LL, aa = agregar_libre(g, R, LL, aa, rng.randint(1, 7), nom)
                    rs = V.rayos(g, nom, R)
                    assert all(len(c) == 1 for c in rs)
                    if ZZ:
                        orden = []
                        for c in ozz[ZZ[0]]:
                            pts = sorted(c)
                            rng.shuffle(pts)
                            orden += [frozenset([p]) for p in pts]
                    else:
                        orden = [frozenset([r]) for r, _ in pila]
                    ZZ = [nom] + ZZ
                    ozz[nom] = orden
                    if sum(aa.values()) > MASA_MAX + 20:
                        break
                    et2 = V.etapas_cert(g, R, LL, ZZ, X, ozz, ox, pila)
                    ok2, msg2 = AG.full_check_3axis(g, aa, et2)
                    est["R1_D_%d" % (paso + 1)] += 1
                    if not ok2:
                        fallas.append(("R1_D", info, aa, ZZ, X, msg2))
        # ---- R1 sobre P1: pila de N'' con libres nuevos en la primera clase
        g, LL, aa, pl = gpp, [p for p in L if p in Npp], apila, pila
        for paso in range(2):
            nom = "g%d" % paso
            g, LL, aa = agregar_libre(g, R, LL, aa, rng.randint(1, 7), nom)
            pl = [(r, [frozenset([nom])] + list(pi)) for r, pi in pl]
            okp, msgp = AG.check_1axis(g, aa, pl)
            est["R1_P1_%d" % (paso + 1)] += 1
            if not okp:
                fallas.append(("R1_P1", info, aa, msgp))
            elif sum(aa.values()) <= MASA_MAX + 20:
                okf, msgf = AG.full_check_1axis(g, aa, pl)
                est["R1_P1_ideal_%d" % (paso + 1)] += 1
                if not okf:
                    fallas.append(("R1_P1_ideal", info, aa, msgf))
        # ---- negativos: órdenes al azar con exactamente una condición falsa
        for _ in range(3):
            ozr = {w: rng.sample(V.rayos(geo, w, R), len(V.rayos(geo, w, R))) for w in Z}
            oxr = {w: rng.sample(V.rayos(geo, w, R), len(V.rayos(geo, w, R))) for w in X}
            conds = V.condiciones(a, Z, X, ozr, oxr, C, f, u)
            malas = [n for n, v in conds if not v]
            if len(malas) != 1:
                if not malas and conds:
                    est["azar_todas_valen"] += 1
                    et = V.etapas_cert(geo, R, L, Z, X, ozr, oxr, pila)
                    ok, msg = AG.full_check_3axis(geo, a, et)
                    if not ok:
                        fallas.append(("azar_positivo", info, a, Z, X, msg))
                continue
            dist = None
            if malas[0] == "C2":
                dist = V.dist_ventana(a, oxr[X[-1]], C, f)
            elif malas[0] == "C3":
                dist = V.dist_ventana(a, ozr[Z[-1]], C, u)
            et = V.etapas_cert(geo, R, L, Z, X, ozr, oxr, pila)
            ok, msg = AG.full_check_3axis(geo, a, et)
            est["neg_" + malas[0][:2]] += 1
            if dist == 1:
                est["neg_dist1"] += 1
            if colineal:
                est["neg_colineal"] += 1
            if ok:
                fallas.append(("negativo_pasa", info, a, Z, X, malas))
            else:
                est["neg_rechazado"] += 1
    out = {"semilla": semilla, "segundos": round(time.time() - t0, 1), "est": dict(sorted(est.items())),
           "fallas": [str(x) for x in fallas[:10]], "nfallas": len(fallas)}
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
