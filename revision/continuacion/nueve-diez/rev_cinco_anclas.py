"""Revisión propia de la afirmación 2 (diez clases con una recta de cinco o más).

Parte 1: local/cinco_anclas_prolongables.cert.gz (recta A de cinco, cinco anclas efectivas).
  completitud contra geometrias_10.txt, estructura, cobertura de 30.240 órdenes, ideales de muestra.
Parte 2: local/recta_nueve_prolongable.cert.gz con un punto genérico f (hasta cuatro anclas).
  cobertura de 3.024 órdenes con las condiciones laterales e ideales de muestra con diez clases.
Uso: python3 rev_cinco_anclas.py [muestras]
"""
import random
import sys
import time
from itertools import permutations
from pathlib import Path

import numpy as np

from certificados import leer, rectas_de, validar_estructura, Conos
from nucleo import completar, h_por_definicion, construir_pila, verificar_ideal, paso_transversal

AQUI = Path(__file__).parent
BASE = AQUI.parents[2] / "continuacion-ponderada" / "local"


def leer_geometrias(n):
    return [[tuple(int(c) for c in t) for t in s.split()] for s in open(AQUI / f"geometrias_{n}.txt")]


def canon_anclas(lineas, m=5):
    """Exteriores 0..m-1 fijos; anclas (bits >= m) renombradas por primera aparición."""
    nA = None
    blo = []
    resto = []
    for l in lineas:
        e = l & ((1 << m) - 1)
        if bin(e).count("1") >= 2:
            blo.append((e, l >> m))
        else:
            resto.append(l)
    blo.sort(key=lambda t: (-bin(t[0]).count("1"), t[0]))
    etiqueta = {}
    out = []
    for e, an in blo:
        if an:
            if an not in etiqueta:
                etiqueta[an] = 1 << len(etiqueta)
            out.append(e | (etiqueta[an] << m))
        else:
            out.append(e)
    return tuple(sorted(out)), len(etiqueta)


def masks_rows(rec, n):
    sem = [e for e in range(n) if rec["semilla"] >> e & 1]
    filas = []
    for q, cortes, usados in rec["datos"]:
        gr = []
        acc = 0
        for c in cortes + [usados]:
            gr.append(frozenset(e for e in range(n) if (c ^ acc) >> e & 1))
            acc = c
        filas.append((q, gr))
    return sem, filas


def wmask(m, w):
    return sum(w[e] for e in range(len(w)) if m >> e & 1)


def ventanas_laterales(rec, cortes_lat):
    """Para cada fila: (último corte c, conjunto previo S, cortes laterales)."""
    out = []
    for q, cortes, usados in rec["datos"]:
        out.append((cortes[-1], usados, cortes_lat))
    return out


def parte1(muestras, rng):
    t0 = time.time()
    geos = leer(BASE / "cinco_anclas_prolongables.cert.gz")
    print("PARTE 1: representantes", len(geos))
    suyo = {}
    for g in geos:
        k, na = canon_anclas([l for l in g["largas"] if l != 992])
        assert na == 5 and k not in suyo
        suyo[k] = g
    # completitud
    mio = set()
    inst = []
    for largas in leer_geometrias(10):
        for Al in [l for l in largas if len(l) == 5]:
            ext = [p for p in range(10) if p not in Al]
            anclas = {p for p in Al if any(p in l and len(set(l) & set(ext)) >= 2 for l in largas)}
            if len(anclas) != 5:
                continue
            inst.append((largas, Al))
            for perm in permutations(ext):
                et = {p: i for i, p in enumerate(perm)}
                for j, p in enumerate(Al):
                    et[p] = 5 + j
                ls = [sum(1 << et[p] for p in l) for l in largas if tuple(l) != tuple(Al)]
                mio.add(canon_anclas(ls)[0])
    print("  mis representantes", len(mio), "coinciden", mio == set(suyo), "instancias (geometría, A)", len(inst))
    # estructura y cobertura
    conos = Conos(10, 5)
    print("  órdenes", len(conos.ords), "tiempo", round(time.time() - t0, 1), flush=True)
    tipos = {}
    falt_estrictos = falt_diez = 0
    for gi, g in enumerate(geos):
        rs = rectas_de(g["largas"], 10)
        g["rs"] = rs
        cub_estr = np.zeros(len(conos.ords), dtype=bool)
        cub_diez = np.zeros(len(conos.ords), dtype=bool)
        for rec in g["pilas"]:
            tipos[rec["tipo"]] = tipos.get(rec["tipo"], 0) + 1
            if rec["tipo"] == "X":
                q = rec["lateral"][0]
                assert 5 <= q < 10
                n_rs = [l & ~(1 << q) for l in rs if bin(l & ~(1 << q)).count("1") >= 2]
                n_rs = list(set(n_rs))
                datos, usados, vent = validar_estructura(rec, n_rs, 10)
                assert usados == 1023 ^ (1 << q)
                # grupos de la contracción en q sobre las otras nueve
                gs = {l & ~(1 << q) for l in rs if l >> q & 1}
                acc = 0
                for d in rec["lateral"][1:] + [usados]:
                    assert d & acc == acc and (d ^ acc) in gs
                    gs.discard(d ^ acc)
                    acc = d
                assert not gs
                lat = rec["lateral"][1:]
            else:
                datos, usados, vent = validar_estructura(rec, rs, 10)
                assert usados == 1023
                lat = None
                if rec["tipo"] == "S":
                    assert rec["semilla"] == 992
                if rec["tipo"] == "T":
                    assert rec["semilla"] == 992 or datos[-1][0] >= 5
                if rec["tipo"] == "P":
                    lat = rec["lateral"]
                    at = {992, 1, 2, 4, 8, 16}
                    acc = 0
                    for d in lat:
                        assert d & acc == acc and (d ^ acc) in at
                        at.discard(d ^ acc)
                        acc = d
                    assert at == {1023 ^ acc}
            rec["datos"] = datos
            plano = conos.ventanas_ok(vent)
            if lat is not None:
                lv = ventanas_laterales(rec, lat)
                lateral_ok = conos.ventanas_ok(lv)
                estricto = plano & lateral_ok
            else:
                estricto = plano
            diez = estricto if rec["tipo"] == "X" else plano
            rec["ok"] = diez
            cub_estr |= estricto
            cub_diez |= diez
        if not cub_estr.all():
            falt_estrictos += 1
        if not cub_diez.all():
            falt_diez += 1
            print("  CONOS SIN CUBRIR (diez clases)", g["idx"], int((~cub_diez).sum()))
        if len(conos.cache) > 20000:
            conos.cache.clear()
            conos.prefc.clear()
        if gi % 1000 == 0:
            print("   ", gi, round(time.time() - t0, 1), flush=True)
    print("  registros", tipos, "geometrías sin cobertura estricta", falt_estrictos, "sin cobertura para diez", falt_diez)
    # muestras
    indice = {}
    for g in geos:
        indice[frozenset(l for l in g["largas"])] = g
    malos = 0
    usados_t = {}
    for it in range(muestras):
        largas, Al = rng.choice(inst)
        m = it % 4
        if m == 0:
            w = [rng.randint(1, 12) for _ in range(10)]
        elif m == 1:
            w = [rng.choice([1, 2, 50]) for _ in range(10)]
        elif m == 2:
            w = [rng.randint(1, 3) for _ in range(10)]
        else:
            w = [rng.choice([1, 30, 31, 60]) for _ in range(10)]
        ext = [p for p in range(10) if p not in Al]
        rng.shuffle(ext)
        ext.sort(key=lambda p: -w[p])
        g = None
        for pi in permutations(range(5)):
            et = {p: i for i, p in enumerate(ext)}
            for j, p in enumerate(Al):
                et[p] = 5 + pi[j]
            key = frozenset(sum(1 << et[p] for p in l) for l in largas if len(l) >= 3)
            if key in indice:
                g = indice[key]
                break
        assert g is not None
        wr = [0] * 10
        for p, e in et.items():
            wr[e] = w[p]
        # orden total compatible
        resto = list(range(5, 10))
        rng.shuffle(resto)
        orden = tuple(sorted(range(10), key=lambda e: (-wr[e], e if e < 5 else 5 + resto.index(e))))
        k = conos.ords.index(orden)
        rec = next(r for r in g["pilas"] if r["ok"][k])
        usados_t[rec["tipo"]] = usados_t.get(rec["tipo"], 0) + 1
        sem, filas = masks_rows(rec, 10)
        rs_full = completar(10, [[e for e in range(10) if l >> e & 1] for l in g["largas"]])
        h = h_por_definicion(10, rs_full, wr)
        if rec["tipo"] == "X":
            q = rec["lateral"][0]
            a = construir_pila(wr, sem, filas)
            W9 = sum(wr) - wr[q]
            a = paso_transversal(a, wr[q], [wmask(d, wr) for d in rec["lateral"][1:]], W9)
        else:
            a = construir_pila(wr, sem, filas)
        ok, mot = verificar_ideal(a, h)
        if not ok:
            malos += 1
            print("  IDEAL INCORRECTO", g["idx"], rec["tipo"], wr, mot)
    print("  muestras", muestras, "tipos usados", usados_t, "incorrectos", malos, "tiempo", round(time.time() - t0, 1))


def parte2(muestras, rng):
    t0 = time.time()
    geos = leer(BASE / "recta_nueve_prolongable.cert.gz")
    print("PARTE 2: representantes", len(geos))
    conos = Conos(9, 5)
    sin = 0
    for g in geos:
        rs = rectas_de(g["largas"], 9)
        g["rs"] = rs
        cub = np.zeros(len(conos.ords), dtype=bool)
        for rec in g["pilas"]:
            datos, usados, vent = validar_estructura(rec, rs, 9)
            assert usados == 511
            rec["datos"] = datos
            ok = conos.ventanas_ok(vent)
            if rec["tipo"] == "S":
                assert rec["semilla"] == 480
            elif rec["tipo"] == "T":
                assert rec["semilla"] == 480 or datos[-1][0] >= 5
            else:
                assert rec["tipo"] == "P"
                lat = rec["lateral"]
                at = {480, 1, 2, 4, 8, 16}
                acc = 0
                for d in lat:
                    assert d & acc == acc and (d ^ acc) in at
                    at.discard(d ^ acc)
                    acc = d
                assert at == {511 ^ acc}
                ok = ok & conos.ventanas_ok([(c, S, lat) for c, S, _ in ventanas_laterales(rec, lat)])
            rec["ok"] = ok
            cub |= ok
        if not cub.all():
            sin += 1
            print("  CONOS SIN CUBRIR", g["cat"], g["idx"], int((~cub).sum()))
    print("  geometrías sin cobertura", sin, "tiempo", round(time.time() - t0, 1), flush=True)
    # muestras con diez clases: núcleo + f (índice 9) sobre A
    indice = {frozenset(g["largas"]): g for g in geos}
    inst = []
    for largas in leer_geometrias(10):
        for Al in [l for l in largas if len(l) == 5]:
            ext = [p for p in range(10) if p not in Al]
            anclas = [p for p in Al if any(p in l and len(set(l) & set(ext)) >= 2 for l in largas)]
            if len(anclas) <= 4:
                inst.append((largas, Al, anclas))
    print("  instancias (geometría, A) con hasta cuatro anclas", len(inst))
    malos = 0
    tipos = {}
    for it in range(muestras):
        largas, Al, anclas = rng.choice(inst)
        w = [rng.randint(1, 12) for _ in range(10)] if it % 2 == 0 else [rng.choice([1, 2, 45]) for _ in range(10)]
        otros = [p for p in Al if p not in anclas]
        rng.shuffle(otros)
        A0 = anclas + otros[: 4 - len(anclas)]
        f = [p for p in Al if p not in A0][0]
        ext = [p for p in range(10) if p not in Al]
        rng.shuffle(ext)
        ext.sort(key=lambda p: -w[p])
        g = None
        for pi in permutations(range(4)):
            et = {p: i for i, p in enumerate(ext)}
            for j, p in enumerate(A0):
                et[p] = 5 + pi[j]
            key = frozenset(sum(1 << et[p] for p in l if p != f) for l in largas
                            if len([p for p in l if p != f]) >= 3)
            if key in indice:
                g = indice[key]
                break
        assert g is not None, "sin representante"
        et[f] = 9
        wr = [0] * 10
        for p, e in et.items():
            wr[e] = w[p]
        resto = list(range(5, 9))
        rng.shuffle(resto)
        orden = tuple(sorted(range(9), key=lambda e: (-wr[e], e if e < 5 else 5 + resto.index(e))))
        k = conos.ords.index(orden)
        rec = next(r for r in g["pilas"] if r["ok"][k])
        tipos[rec["tipo"]] = tipos.get(rec["tipo"], 0) + 1
        sem, filas = masks_rows(rec, 9)
        if rec["semilla"] == 480 and rec["tipo"] in "ST":
            tipos["semilla A0"] = tipos.get("semilla A0", 0) + 1
            sem = sem + [9]
            filas = [(q, [frozenset([9])] + gr) for q, gr in filas]
            a = construir_pila(wr, sem, filas)
        elif rec["tipo"] == "T":
            y, gr = filas[-1]
            nuevo = []
            for gset in gr:
                if all(e >= 5 for e in gset):
                    nuevo.append(gset | {y})
                else:
                    nuevo += [frozenset([e]) for e in sorted(gset)]
            filas = filas + [(9, nuevo)]
            a = construir_pila(wr, sem, filas)
        else:
            a = construir_pila(wr, sem, filas)
            W9 = sum(wr) - wr[9]
            a = paso_transversal(a, wr[9], [wmask(d, wr) for d in rec["lateral"]], W9)
        lineas = []
        for l in g["largas"]:
            s = [e for e in range(9) if l >> e & 1]
            if l == 480:
                s = s + [9]
            lineas.append(s)
        rs_full = completar(10, lineas)
        h = h_por_definicion(10, rs_full, wr)
        ok, mot = verificar_ideal(a, h)
        if not ok:
            malos += 1
            print("  IDEAL INCORRECTO", g["cat"], g["idx"], rec["tipo"], wr, mot)
    print("  muestras", muestras, "tipos", tipos, "incorrectos", malos, "tiempo", round(time.time() - t0, 1))


if __name__ == "__main__":
    muestras = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = random.Random(5)
    parte2(muestras, rng)
    parte1(muestras, rng)
