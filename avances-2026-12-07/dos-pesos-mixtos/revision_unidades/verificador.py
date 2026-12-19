#!/usr/bin/env python3
"""Verificador propio de UNIDADES.md (revisión independiente).

Modos:
  prueba                         controles internos y cruces con código ya subido
  familias N SEMILLA [NMIN NMAX] espacios de las familias: Lema 4, Teoremas 3 y 6, ideales
  f4 N SEMILLA NMIN NMAX         Lema F₄ en cada punto que cumple su hipótesis
  serie N SEMILLA NMAX           serie de BANDAS frente al conteo directo, con los ideales
  exhaustivo NMIN NMAX           todos los espacios rotulados con NMIN <= n <= NMAX
  negativos N SEMILLA [NMIN NMAX] controles negativos: las hipótesis no sobran

No lee segmentos/unidades.py. Las rutas son relativas a este archivo.
"""
import random
import sys
import time
from collections import Counter
from math import comb
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import nucleo as N          # noqa: E402
import espacios as S        # noqa: E402


def p(*a):
    print(*a, flush=True)


# ----------------------------------------------------------------------------
# Controles por espacio
# ----------------------------------------------------------------------------

def tstar(comps):
    t = 0
    for partes in comps:
        if partes[0] == ("U",):
            t += 1
        else:
            break
    return t


def controla_lema4(esp, rng, estrategia="chicas"):
    """Lema 4 (a) a (d) con el orden de UNIDADES. Devuelve un diccionario de datos."""
    c = N.dprima(esp.K, esp.kappa, esp.ms, rng=rng, estrategia=estrategia)
    N.controla_cadenas(c)
    rep = N.controla_reparto(c)
    labs = N.etiquetas(c)
    Lam = c.libres_final
    area = sum(Lam)
    # (a)
    if area != esp.b - c.W:
        raise N.Falla("Lema 4 (a)")
    # (b)
    cota_b = esp.kappa // 2 + comb(esp.J + 1, 2)
    if c.W > cota_b:
        raise N.Falla("Lema 4 (b)")
    # (c)
    m_c = None
    for s in range(1, esp.kappa + 1):
        lad = N.ladrillos(labs, s)
        ell = (esp.n - s) - sum(lad.values())
        cnt = sum(1 for f in Lam if f >= s)
        if ell < cnt:
            raise N.Falla("Lema 4 (c) en s = %d" % s)
        m = ell - cnt
        m_c = m if m_c is None else min(m_c, m)
    # (d) con el orden de UNIDADES
    comps = N.pisos(esp.n, esp.kappa, labs, orden="unidad_primero", rng=rng)
    ts = tstar(comps)
    maxL = max(Lam) if Lam else 0
    if Lam and ts < min(maxL, esp.kappa):
        raise N.Falla("Lema 4 (d)")
    return {"c": c, "labs": labs, "Lam": Lam, "area": area, "W": c.W,
            "m_b": cota_b - c.W, "m_c": m_c, "maxL": maxL, "tstar": ts,
            "comps": comps, "rep": rep}


def ideal_caso2(esp, comps):
    G = N.gamma([N.tamanos_partes(pp) for pp in comps])
    return N.intercambia_yz(G)


def controla_teorema6(esp, d, u):
    """Las cuentas de la prueba del Teorema 6 para un u del caso 2."""
    n, K, J, kappa, b = esp.n, esp.K, esp.J, esp.kappa, esp.b
    if not (2 <= u <= kappa - 1):
        raise N.Falla("u fuera de [2, κ - 1] en el caso 2")
    if 2 * b < n * u + 2:
        raise N.Falla("b < nu/2 + 1")
    if b < (K - 1) * (J + 1) + 1:
        raise N.Falla("b < (K-1)(J+1) + 1")
    T = kappa // 2 + comb(J + 1, 2) + comb(u, 2)
    if not b > T:
        raise N.Falla("Lema 5 en el caso: b <= T")
    if not d["area"] > comb(u, 2):
        raise N.Falla("área(Λ) <= C(u, 2)")
    if d["maxL"] < u:
        raise N.Falla("Λ sin fila de largo >= u")
    if d["tstar"] < u:
        raise N.Falla("los pisos 1..u no empiezan con unidad")
    return {"m_area": d["area"] - comb(u, 2) - 1, "m_T": b - T - 1,
            "m_fila": d["maxL"] - u, "m_tstar": d["tstar"] - u}


class Stats:
    def __init__(self):
        self.c = Counter()
        self.minimos = {}

    def minimo(self, clave, valor, dato=None):
        if valor is None:
            return
        if clave not in self.minimos or valor < self.minimos[clave][0]:
            self.minimos[clave] = (valor, dato)


def procesa_espacio(esp, rng, st, serie_directa_max=0, f4_por_u=1):
    n = esp.n
    serie = N.serie_formula(n, esp.tamanos)
    if serie_directa_max and n <= serie_directa_max:
        if N.serie_directa(esp) != serie:
            raise N.Falla("serie de BANDAS distinta del conteo directo")
        st.c["serie_directa"] += 1
    s2 = sum(esp.lam2)
    umax = min(s2 // n, n - 2)
    st.c["espacios"] += 1
    st.c["n=%d" % n] += 0
    d = None
    if esp.J >= 1:
        d = controla_lema4(esp, rng)
        st.c["con_cadenas"] += 1
        st.minimo("m_b", d["m_b"], (esp.nombre, n))
        st.minimo("m_c", d["m_c"], (esp.nombre, n))
        if d["rep"]["margen_reserva"] is not None:
            st.minimo("m_reserva", d["rep"]["margen_reserva"], (esp.nombre, n))
        st.c["W>0"] += d["W"] > 0
    # Γ de D′ con el orden de UNIDADES: ideal puro con la serie (Teorema A)
    if d is None:
        c = N.dprima(esp.K, esp.kappa, esp.ms, rng=rng)
        labs = N.etiquetas(c)
        comps = N.pisos(n, esp.kappa, labs, orden="unidad_primero", rng=rng)
    else:
        comps = d["comps"]
    G2 = ideal_caso2(esp, comps)
    N.controla_ideal(G2, n, serie)
    st.c["ideales_gamma"] += 1
    if d is not None and d["Lam"]:
        # control negativo de (d): orden inicial al azar y unidad quitada al azar
        compsz = N.pisos(n, esp.kappa, d["labs"], orden="azar", rng=rng)
        if compsz[0][0] == ("U",) and tstar(compsz) < min(d["maxL"], esp.kappa):
            st.c["orden_azar_rompe_d"] += 1
        Gz = ideal_caso2(esp, compsz)
        N.controla_ideal(Gz, n, serie)
        st.c["ideales_gamma_azar"] += 1
    if umax < 2:
        return
    st.c["espacios_en_rango"] += 1
    cache_f4 = {}
    for u in range(2, umax + 1):
        st.c["pares_espacio_u"] += 1
        if esp.K >= n - u:
            st.c["caso1"] += 1
            puntos = [e for e in range(n) if esp.lam2[e] >= u]
            if not puntos:
                raise N.Falla("ningún punto con λ₂ >= u")
            for e in puntos:
                if esp.colineal_sin(e):
                    st.c["caso1_casi_lapiz"] += 1
                    continue
                if esp.B(e) > n - 1 - u or esp.Kprima(e) < esp.B(e):
                    raise N.Falla("Teorema 3: K'(e) < B(e)")
            elegidos = rng.sample(puntos, min(f4_por_u, len(puntos)))
            hechos = 0
            for e in elegidos:
                if esp.colineal_sin(e):
                    continue
                if e not in cache_f4:
                    G, _ = N.ideal_F4(esp, e, rng=rng)
                    N.controla_ideal(G, n, serie)
                    cache_f4[e] = G
                    st.c["ideales_f4"] += 1
                if not N.unidades_hasta(cache_f4[e], n, u):
                    raise N.Falla("Teorema 3: faltan unidades")
                st.c["caso1_puntos_verificados"] += 1
                hechos += 1
            if hechos == 0:
                raise N.Falla("Teorema 3: ningún ideal construido")
            st.c["pares_verificados"] += 1
        else:
            st.c["caso2"] += 1
            if esp.J == 0:
                st.c["caso2_sin_cadenas"] += 1
                if N.tamanos_partes(comps[0])[:1] != [1]:
                    raise N.Falla("J = 0 y el piso 1 no empieza con unidad")
            else:
                m = controla_teorema6(esp, d, u)
                for k, v in m.items():
                    st.minimo(k, v, (esp.nombre, n, u))
                # §10 de la nota: ℓ_1 frente a u, y el Lema F₄ solo
                lad1 = N.ladrillos(d["labs"], 1)
                st.minimo("l1_menos_u", (n - 1) - sum(lad1.values()) - u, (esp.nombre, n, u))
            puntos = [e for e in range(n) if esp.lam2[e] >= u]
            f4ok = [e for e in puntos
                    if not esp.colineal_sin(e) and esp.Kprima(e) >= esp.B(e)]
            if not f4ok:
                st.c["caso2_sin_F4"] += 1
                if any(esp.B(e) < esp.K for e in puntos):
                    st.c["caso2_sin_F4_con_B<K"] += 1
            if not N.unidades_hasta(G2, n, u):
                raise N.Falla("Teorema 6: faltan unidades")
            st.c["pares_verificados"] += 1


# ----------------------------------------------------------------------------
# Modos
# ----------------------------------------------------------------------------

def modo_prueba():
    rng = random.Random(7)
    # PG(2, q): cada recta tiene q + 1 puntos y cada par está en una sola recta
    for q in [2, 3, 4, 5, 7, 8, 9, 11]:
        pts, rectas = S.pg(q)
        assert len(pts) == q * q + q + 1
        assert all(len(L) == q + 1 for L in rectas)
        esp = N.Espacio(len(pts) - 1, [[x for x in L if x != len(pts) - 1] for L in rectas])
        assert esp.rectas2 == 0 or q == 2
    p("PG(2, q): bien con q en {2, 3, 4, 5, 7, 8, 9, 11}")
    # Fano: piso 1 [2, 2, 1, 1] (TEOREMA_R_SAT_BANDAS, §7)
    fano = N.Espacio(7, [[0, 1, 2], [0, 3, 4], [0, 5, 6], [1, 3, 5], [1, 4, 6], [2, 3, 6], [2, 4, 5]])
    c = N.dprima(fano.K, fano.kappa, fano.ms)
    labs = N.etiquetas(c)
    comps = N.pisos(7, fano.kappa, labs, orden="ladrillos_primero")
    p("Fano: etiquetas", labs, "piso 1", N.tamanos_partes(comps[0]))
    assert sorted(N.tamanos_partes(comps[0])) == [1, 1, 2, 2]
    # cruce con el motor ya subido (caja negra): mismas etiquetas
    raiz = AQUI.parents[2]
    sys.path.insert(0, str(raiz / "revision" / "continuacion" / "teoremaA"))
    sys.path.insert(0, str(AQUI.parent / "revision_bandas"))
    import dprima as caja           # noqa: E402
    import lib_bandas as LB         # noqa: E402
    ncruce = 0
    for t in range(3000):
        fam = S.FAMILIAS[t % len(S.FAMILIAS)]
        n, gr, et = S.genera(fam, rng, 6, 28)
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            continue
        if esp.J < 1:
            continue
        c = N.dprima(esp.K, esp.kappa, esp.ms)
        mine = [[(lv, t_) for (lv, t_, _) in cad] for cad in c.cadenas]
        est, cads = caja.dprima_simple(esp.K, esp.kappa, [m for m in esp.ms])
        suya = [[(lv, t_) for (lv, t_, _) in cad] for cad in cads]
        assert est == "ok" and mine == suya, (n, gr)
        ncruce += 1
    p("D′ propio frente a dprima.dprima_simple: %d corridas iguales" % ncruce)
    # serie: fórmula, conteo directo propio y lib_bandas.h_dual_directo
    nser = 0
    for t in range(400):
        fam = S.FAMILIAS[t % len(S.FAMILIAS)]
        n, gr, et = S.genera(fam, rng, 5, 12)
        if n > 12:
            continue
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            continue
        h1 = N.serie_formula(n, esp.tamanos)
        h2 = N.serie_directa(esp)
        rectas = [set(L) for L in esp.grandes]
        for i in range(n):
            for j in range(i + 1, n):
                if not any(i in L and j in L for L in rectas):
                    rectas.append({i, j})
        h3 = LB.h_dual_directo(list(range(n)), rectas)
        assert h1 == h2 == h3, (n, gr, h1, h2, h3)
        nser += 1
    p("serie: fórmula = conteo propio = lib_bandas en %d espacios" % nser)
    # controles negativos: el verificador detecta ideales malos
    G = N.gamma([[1, 1, 1], [1, 1]])
    assert N.es_ideal(G)
    G2 = set(G)
    G2.discard((0, 0, 0))
    assert not N.es_ideal(G2)
    G3 = set(G) | {(5, 0, 0)}
    assert N.grados_maximales(G3) != {1}
    p("controles negativos: bien")
    # el orden de UNIDADES es necesario para (d): con ladrillos primero falla a veces
    malos = 0
    for t in range(500):
        n, gr, et = S.genera("dos_grandes", rng, 8, 24)
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            continue
        if esp.J < 1:
            continue
        c = N.dprima(esp.K, esp.kappa, esp.ms)
        comps = N.pisos(n, esp.kappa, N.etiquetas(c), orden="ladrillos_primero")
        if comps[0][0] != ("U",):
            malos += 1
    p("con ladrillos primero, el piso 1 no empieza con unidad en %d espacios" % malos)
    p("prueba: bien")


def modo_familias(Ntot, semilla, nmin=6, nmax=30):
    rng = random.Random(semilla)
    st = Stats()
    t0 = time.time()
    descartes = 0
    for t in range(Ntot):
        fam = S.FAMILIAS[t % len(S.FAMILIAS)]
        n, gr, et = S.genera(fam, rng, nmin, nmax)
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            descartes += 1
            continue
        if esp.n < 4:
            continue
        st.c["fam:" + fam] += 1
        procesa_espacio(esp, rng, st, serie_directa_max=15)
        if (t + 1) % 500 == 0:
            p("  %d espacios, %.0f s" % (t + 1, time.time() - t0))
    p("familias N=%d semilla=%d n en [%d, %d]" % (Ntot, semilla, nmin, nmax))
    p("descartes por validación:", descartes)
    for k in sorted(st.c):
        if st.c[k] and not k.startswith("n="):
            p("  %-22s %d" % (k, st.c[k]))
    p("márgenes mínimos (valor, ejemplo):")
    for k in sorted(st.minimos):
        p("  %-10s %s" % (k, st.minimos[k]))
    p("fallas: 0")
    p("tiempo %.0f s" % (time.time() - t0))


def modo_f4(Ntot, semilla, nmin, nmax):
    rng = random.Random(semilla)
    t0 = time.time()
    cnt = Counter()
    for t in range(Ntot):
        fam = S.FAMILIAS[t % len(S.FAMILIAS)]
        n, gr, et = S.genera(fam, rng, nmin, nmax)
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            continue
        cnt["espacios"] += 1
        serie = N.serie_formula(n, esp.tamanos)
        for e in range(n):
            if esp.colineal_sin(e):
                cnt["Q-e colineal"] += 1
                continue
            if esp.Kprima(e) < esp.B(e):
                cnt["sin hipótesis"] += 1
                continue
            G, _ = N.ideal_F4(esp, e, rng=rng)
            N.controla_ideal(G, n, serie)
            u = min(esp.lam2[e], n - 2)
            if not N.unidades_hasta(G, n, u):
                raise N.Falla("Lema F₄: faltan unidades")
            cnt["ideales"] += 1
            cnt["unidades"] += u
    p("f4 N=%d semilla=%d n en [%d, %d]" % (Ntot, semilla, nmin, nmax))
    for k in sorted(cnt):
        p("  %-16s %d" % (k, cnt[k]))
    p("fallas: 0")
    p("tiempo %.0f s" % (time.time() - t0))


def modo_serie(Ntot, semilla, nmax):
    """La serie de cada ideal construido contra el conteo directo de generadores."""
    rng = random.Random(semilla)
    t0 = time.time()
    cnt = Counter()
    for t in range(Ntot):
        fam = S.FAMILIAS[t % len(S.FAMILIAS)]
        n, gr, et = S.genera(fam, rng, 5, nmax)
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            continue
        if esp.n > nmax or esp.n < 4:
            continue
        h = N.serie_directa(esp)
        if h != N.serie_formula(esp.n, esp.tamanos):
            raise N.Falla("fórmula de BANDAS")
        G, _, _ = N.ideal_D(esp, orden="unidad_primero", rng=rng)
        N.controla_ideal(N.intercambia_yz(G), esp.n, h)
        cnt["gamma"] += 1
        for e in range(esp.n):
            if esp.colineal_sin(e) or esp.Kprima(e) < esp.B(e):
                continue
            G, _ = N.ideal_F4(esp, e, rng=rng)
            N.controla_ideal(G, esp.n, h)
            cnt["f4"] += 1
        cnt["espacios"] += 1
    p("serie N=%d semilla=%d n <= %d" % (Ntot, semilla, nmax))
    for k in sorted(cnt):
        p("  %-10s %d" % (k, cnt[k]))
    p("fallas: 0")
    p("tiempo %.0f s" % (time.time() - t0))


def espacios_rotulados(n):
    """Todos los espacios lineales rotulados sobre n puntos, sin la recta total."""
    import itertools
    subs = []
    for r in range(3, n):
        for cmb in itertools.combinations(range(n), r):
            pares = 0
            for a_, b_ in itertools.combinations(cmb, 2):
                pares |= 1 << (a_ * n + b_)
            subs.append((cmb, pares))

    def rec(i, cub, elegidas):
        yield list(elegidas)
        for j in range(i, len(subs)):
            cmb, pr = subs[j]
            if pr & cub == 0:
                elegidas.append(cmb)
                yield from rec(j + 1, cub | pr, elegidas)
                elegidas.pop()
    yield from rec(0, 0, [])


def modo_exhaustivo(nmin, nmax):
    """Todos los espacios rotulados con nmin <= n <= nmax. En el caso 1 construye
    el ideal del Lema F₄ en todo punto con λ₂ >= u."""
    rng = random.Random(0)
    t0 = time.time()
    st = Stats()
    for n in range(nmin, nmax + 1):
        k = 0
        for gr in espacios_rotulados(n):
            esp = N.Espacio(n, gr, "rotulado")
            k += 1
            procesa_espacio(esp, rng, st, serie_directa_max=nmax, f4_por_u=n)
        p("  n = %d: %d espacios rotulados, %.0f s" % (n, k, time.time() - t0))
    p("exhaustivo n en [%d, %d]" % (nmin, nmax))
    for k in sorted(st.c):
        if st.c[k] and not k.startswith("n="):
            p("  %-22s %d" % (k, st.c[k]))
    p("márgenes mínimos (valor, ejemplo):")
    for k in sorted(st.minimos):
        p("  %-10s %s" % (k, st.minimos[k]))
    p("fallas: 0")
    p("tiempo %.0f s" % (time.time() - t0))


def modo_negativos(Ntot, semilla, nmin=6, nmax=30):
    """Controles negativos: las hipótesis del Lema F₄ y del Teorema 6 no sobran."""
    rng = random.Random(semilla)
    cnt = Counter()
    for t in range(Ntot):
        fam = S.FAMILIAS[t % len(S.FAMILIAS)]
        n, gr, et = S.genera(fam, rng, nmin, nmax)
        try:
            esp = N.Espacio(n, gr, et)
        except ValueError:
            continue
        cnt["espacios"] += 1
        # F₄ sin K'(e) >= B(e): ¿sigue siendo ideal?
        for e in range(n):
            if esp.colineal_sin(e) or esp.Kprima(e) >= esp.B(e):
                continue
            G, _ = N.ideal_F4(esp, e, rng=rng, controla=False)
            cnt["F4 sin hipótesis"] += 1
            if not N.es_ideal(G):
                cnt["F4 sin hipótesis: no es ideal"] += 1
        # caso 2 sin Σλ₂ >= nu: ¿hay pisos 1..u sin unidad al frente?
        if esp.J >= 1 and esp.kappa >= 3:
            d = controla_lema4(esp, rng)
            u_malo = d["tstar"] + 1
            if u_malo <= esp.kappa - 1:
                cnt["caso 2: t* < κ - 1"] += 1
                if sum(esp.lam2) >= n * u_malo:
                    raise N.Falla("Teorema 6 refutado")
                G2 = ideal_caso2(esp, d["comps"])
                if N.unidades_hasta(G2, n, u_malo):
                    raise N.Falla("t* mal calculado")
    p("negativos N=%d semilla=%d n en [%d, %d]" % (Ntot, semilla, nmin, nmax))
    for k in sorted(cnt):
        p("  %-32s %d" % (k, cnt[k]))
    p("fallas: 0")


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "prueba"
    a = [int(x) for x in sys.argv[2:]]
    if modo == "prueba":
        modo_prueba()
    elif modo == "familias":
        modo_familias(*a)
    elif modo == "f4":
        modo_f4(*a)
    elif modo == "serie":
        modo_serie(*a)
    elif modo == "exhaustivo":
        modo_exhaustivo(*a)
    elif modo == "negativos":
        modo_negativos(*a)
    else:
        raise SystemExit("modo desconocido")
