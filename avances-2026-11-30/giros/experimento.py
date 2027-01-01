"""Medicion de giros en paredes, sobre segmentos al azar del espacio de pesos.

Uso: python3 experimento.py GEOMETRIA MODO N SEMILLA [TOPE_BFS]
  GEOMETRIA: fano | ag23 | pg10
  MODO: lejos | azar   (regla del camino)   o   salidas   (tipo al azar y direccion al azar)
Salida: resumen en stdout y una linea JSON por pared en giros_GEOMETRIA_MODO_SEMILLA.jsonl
"""
import json
import random
import sys
import time
from collections import Counter, deque
from fractions import Fraction

from pilas import (GIROS, ag23, anidada, buscar, cola_desde, fano, pares_fallidos, peso_lex,
                   pg23_menos, punto_segmento, relaciones, salida, tabla, vecinos,
                   ventana_minima)

CLASES = ["G1t", "G1e", "G1x", "G2", "G2x", "G3"]
FINOS = ["G1t", "G2", "G3"]
GRUESOS = ["G1x", "G2x", "G3"]
FAMILIAS = ["chicos", "grandes", "pot2", "pot2r", "casi", "casi1", "desp", "rapido"]


def familia(nombre, m, rng):
    if nombre == "chicos":
        return [rng.randint(1, 10) for _ in range(m)]
    if nombre == "grandes":
        return [rng.randint(1, 1000) for _ in range(m)]
    if nombre == "pot2":
        e = list(range(m))
        rng.shuffle(e)
        return [2 ** x for x in e]
    if nombre == "pot2r":
        return [2 ** rng.randint(0, 12) for _ in range(m)]
    if nombre == "casi":
        return [1000 + rng.randint(-5, 5) for _ in range(m)]
    if nombre == "casi1":
        return [rng.randint(1, 2) for _ in range(m)]
    if nombre == "desp":
        return [max(1, int(10 ** rng.uniform(0, 6))) for _ in range(m)]
    if nombre == "rapido":
        e = list(range(m))
        rng.shuffle(e)
        return [3 ** x for x in e]
    raise ValueError(nombre)


def mostrar(T):
    return " | ".join("%d:%s" % (j, ",".join("".join(str(p) for p in range(16) if c >> p & 1) for c in pi))
                      for j, pi in T)


def bfs(G, T, A, wl, tope):
    """Distancia minima con giros gruesos por tipos validos en A hasta un tipo valido en wl.

    Devuelve (d, U), ('callejon', tamano_componente) o ('tope', None).
    """
    WA = tabla(A)
    Wl = tabla(wl)
    dist = {T: 0}
    cola = deque([T])
    while cola:
        U = cola.popleft()
        for _, U2 in vecinos(G, U, GRUESOS):
            if U2 in dist:
                continue
            if not anidada(U2, A, WA):
                continue
            dist[U2] = dist[U] + 1
            if anidada(U2, wl, Wl):
                return dist[U2], U2
            if len(dist) > tope:
                return "tope", None
            cola.append(U2)
    return "callejon", len(dist)


def analizar(G, T, A, v, tope):
    """Analiza la pared (A, v) para el tipo T que sale. Devuelve un diccionario."""
    wl = peso_lex(A, v)
    Wl = tabla(wl)
    ev = {"A": A, "v": v, "T": mostrar(T), "k": len(T), "fallas": pares_fallidos(T, wl, Wl)}
    sirven = {}
    cands = {}
    for c in CLASES:
        L = [T2 for _, T2 in GIROS[c](G, T) if T2 != T and anidada(T2, wl, Wl)]
        sirven[c] = len(L)
        cands[c] = L
    ev["sirven"] = sirven
    r, s, U = ventana_minima(G, T, wl)
    ev["ventana"] = r
    ev["ventana_desde"] = s
    ev["ventana_cola"] = (r is not None and s is not None and s + r >= len(T))
    ev["relaciones"] = relaciones(A)
    s0 = min(ev["fallas"])
    ev["cola_tras_falla"] = cola_desde(G, T, wl, s0 + 1) is not None
    ev["cola_en_falla"] = cola_desde(G, T, wl, s0) is not None
    if any(sirven[c] for c in GRUESOS):
        ev["dist"] = 1
    elif tope > 0:
        d, X = bfs(G, T, A, wl, tope)
        ev["dist"] = d
        if d == "callejon":
            ev["componente"] = X
    else:
        ev["dist"] = "sin_bfs"
    return ev, cands, U


def elegir(G, cands, a0, v, ts, regla, rng):
    lista = [T2 for c in FINOS for T2 in cands[c]] or [T2 for c in GRUESOS for T2 in cands[c]]
    if not lista:
        return None
    if regla == "azar":
        return rng.choice(lista)
    mejor = None
    for T2 in lista:
        s2 = salida(G, T2, a0, v, ts)
        clave = Fraction(2) if s2 is None else s2
        if mejor is None or clave > mejor[0]:
            mejor = (clave, T2)
    return mejor[1]


def geometria(nombre):
    return {"fano": fano, "ag23": ag23, "pg10": pg23_menos}[nombre]()


def main():
    gnom, modo, N, semilla = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    tope = int(sys.argv[5]) if len(sys.argv) > 5 else 5000
    G = geometria(gnom)
    rng = random.Random(semilla)
    salida_json = open("giros_%s_%s_%d.jsonl" % (gnom, modo, semilla), "w")
    tot = Counter()
    t0 = time.time()
    for it in range(N):
        f0, f1 = rng.choice(FAMILIAS), rng.choice(FAMILIAS)
        a0 = familia(f0, G.m, rng)
        a1 = familia(f1, G.m, rng)
        if a0 == a1:
            continue
        v = [a1[p] - a0[p] for p in range(G.m)]
        tot["segmentos"] += 1
        if modo == "salidas":
            T = buscar(G, peso_lex(a0, v), rng)
            ts = salida(G, T, a0, v, Fraction(0))
            if ts is None:
                tot["sin_salida_en_segmento"] += 1
                continue
            eventos = [(T, ts)]
            A = punto_segmento(a0, v, ts)
            ev, cands, U = analizar(G, T, A, v, tope)
            ev["familias"] = [f0, f1]
            registrar(ev, tot, salida_json)
            continue
        T = buscar(G, peso_lex(a0, v), rng)
        t = Fraction(0)
        while True:
            ts = salida(G, T, a0, v, t)
            if ts is None:
                break
            A = punto_segmento(a0, v, ts)
            ev, cands, U = analizar(G, T, A, v, tope)
            ev["familias"] = [f0, f1]
            ev["t"] = str(ts)
            registrar(ev, tot, salida_json)
            T2 = elegir(G, cands, a0, v, ts, modo, rng)
            if T2 is None:
                T2 = U  # ventana minima
            if T2 is None:
                T2 = buscar(G, peso_lex(A, v), rng)
            T = T2
            t = ts
    salida_json.close()
    print("geometria", G.nombre, "modo", modo, "semilla", semilla, "tope_bfs", tope)
    for k in sorted(tot):
        print("  %-28s %d" % (k, tot[k]))
    print("  tiempo %.1f s" % (time.time() - t0))


def registrar(ev, tot, f):
    tot["paredes"] += 1
    s = ev["sirven"]
    for c in CLASES:
        if s[c]:
            tot["un_giro_" + c] += 1
    if any(s[c] for c in CLASES):
        tot["un_giro_alguno"] += 1
    else:
        tot["un_giro_ninguno"] += 1
    if any(s[c] for c in FINOS):
        tot["un_giro_fino"] += 1
    tot["ventana_%s" % ev["ventana"]] += 1
    tot["dist_%s" % ev["dist"]] += 1
    gen = "gen" if ev["relaciones"] == 1 else "deg"
    tot["%s_paredes" % gen] += 1
    if not any(s[c] for c in CLASES):
        tot["%s_un_giro_ninguno" % gen] += 1
    tot["%s_dist_%s" % (gen, ev["dist"])] += 1
    tot["%s_ventana_%s" % (gen, ev["ventana"])] += 1
    s0 = min(ev["fallas"])
    tot["primer_par_fallido_%d" % s0] += 1
    tot["cola_tras_falla_%s" % ev["cola_tras_falla"]] += 1
    tot["cola_en_falla_%s" % ev["cola_en_falla"]] += 1
    if s0 >= 1:
        tot["cola_en_falla_s>=1_%s" % ev["cola_en_falla"]] += 1
    f.write(json.dumps(ev) + "\n")


if __name__ == "__main__":
    main()
