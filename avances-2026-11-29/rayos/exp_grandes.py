"""Experimento 2. Tablero de rayos en espacios grandes, para toda recta final L por p.

Uso: python3 exp_grandes.py familia semilla cantidad [modo]
Familias: planos, subplanos, azar, larga.
Cada perfil se corre una vez. Verifica las cadenas contra las capacidades.
Verifica el ideal contra h si el espacio tiene hasta 26 puntos.
"""
import sys
from collections import Counter
from random import Random

import rayos as R
import grandes as G
from exp_catalogo import hvec_perfil


def perfiles(m, rectas):
    out = {}
    for p in range(m):
        rayos = [L for L in rectas if p in L]
        if len(rayos) < 2:
            continue
        gmax = max(len(L) for L in rayos)
        vistos = set()
        for L in rayos:
            if len(L) in vistos:
                continue
            vistos.add(len(L))
            pf = R.perfil(rectas, p, L)
            out.setdefault(pf, set()).add("maxima" if len(L) == gmax else "menor")
    return out


def correr(nombre, m, rectas, modo, cuenta, vistos, verifica=True):
    for pf, clases in perfiles(m, rectas).items():
        if pf in vistos:
            continue
        vistos.add(pf)
        gL, otros, ext = pf
        est = {}
        res = R.tablero_rayos(gL, otros, ext, modo, est)
        for c in clases:
            cuenta[(c, res is not None)] += 1
        if res is None:
            print("FALLA %s | m=%d gL=%d otros=%s ext=%s | %s | %s" % (
                nombre, m, gL, dict(Counter(otros)), dict(Counter(ext)), sorted(clases), est), flush=True)
            continue
        if verifica and m <= 26:
            chs, js, H = res
            W = gL + sum(otros)
            for a in (1, 3, W + 1):
                pisos = R.pisos_de_cadenas(chs, js, gL, a)
                assert R.ventanas_ok(pisos)
                ok, motivo = R.verificar_ideal(R.ideal_de_pisos(pisos), hvec_perfil(gL, otros, ext, a))
                assert ok, (motivo, pf, a)
                cuenta["ideales"] += 1


if __name__ == "__main__":
    familia, semilla, cantidad = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modo = sys.argv[4] if len(sys.argv) > 4 else "comprimido"
    rng = Random(semilla)
    cuenta = Counter()
    vistos = set()
    if familia == "planos":
        for q in (2, 3, 4, 5, 7, 8, 9, 11, 13):
            if q > cantidad:
                break
            m, rectas = G.plano_proyectivo(q)
            correr("PG(2,%d)" % q, m, rectas, modo, cuenta, vistos)
            for inf in (0, 1, 2, 3, q):
                m2, r2 = G.plano_afin(q, inf)
                if G.no_colineal(m2, r2):
                    correr("AG(2,%d)+%d" % (q, inf), m2, r2, modo, cuenta, vistos)
            m2, r2 = G.restringir(rectas, range(1, m))
            correr("PG(2,%d)-1" % q, m2, r2, modo, cuenta, vistos)
            print("q = %d listo | %s" % (q, dict(cuenta)), flush=True)
    elif familia == "subplanos":
        for it in range(cantidad):
            q = rng.choice((3, 4, 5, 7, 8, 9))
            m, rectas = G.plano_proyectivo(q)
            t = rng.randint(5, min(m, 60))
            m2, r2 = G.restringir(rectas, rng.sample(range(m), t))
            if G.no_colineal(m2, r2):
                correr("sub PG(2,%d) %d" % (q, t), m2, r2, modo, cuenta, vistos)
    elif familia == "azar":
        for it in range(cantidad):
            n = rng.randint(6, 45)
            m2, r2 = G.azar_lineal(rng, n)
            if G.no_colineal(m2, r2):
                correr("azar %d" % n, m2, r2, modo, cuenta, vistos)
    elif familia == "larga":
        for it in range(cantidad):
            Hh = rng.randint(4, 18)
            c = rng.randint(1, 12)
            m2, r2 = G.recta_larga_y_pocos(rng, Hh, c)
            if G.no_colineal(m2, r2):
                correr("larga %d+%d" % (Hh, c), m2, r2, modo, cuenta, vistos)
    elif familia == "azargrande":
        for it in range(cantidad):
            n = rng.randint(46, 90)
            m2, r2 = G.azar_lineal(rng, n, smax=rng.choice((6, 9, 12, 16)))
            if G.no_colineal(m2, r2):
                correr("azar %d" % n, m2, r2, modo, cuenta, vistos, verifica=False)
    elif familia == "redes":
        for it in range(cantidad):
            q = rng.choice((4, 5, 7, 8, 9))
            c = rng.randint(2, q + 1)
            t = rng.choice((None, rng.randint(max(6, q), q * q)))
            m2, r2 = G.red(rng, q, c, t)
            if G.no_colineal(m2, r2):
                correr("red q=%d c=%d" % (q, c), m2, r2, modo, cuenta, vistos)
    print("familia %s semilla %d modo %s | perfiles %d | %s" % (familia, semilla, modo, len(vistos), dict(cuenta)))
