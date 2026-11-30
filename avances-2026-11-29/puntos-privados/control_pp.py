# Control del Teorema PP. No forma parte de la prueba.
# Uso: python3 control_pp.py
import random
import sys
import os
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(__file__),
                                "../../revision/continuacion/rectas-largas-29"))
from geo import vertices, soporte, celdas, criterio, hilb_gamma, h_dual
from teorema_i import pg as geo_pg

def apexes(f, edges, Ts):
    """f bases numeradas 0..f-1, aisladas inclusive. edges: pares a<b. Una cabeza por arista."""
    ap = [(F(3 ** i), -F(3 ** i)) for i in range(f)]
    for k, (a, b) in enumerate(edges):
        assert 0 <= a < b < f
        ap.append((F(3 ** a) - Ts[k], -F(3 ** b) - Ts[k]))
    return ap

def previsto(edges, f):
    return {frozenset((a, b, f + k)) for k, (a, b) in enumerate(edges)}

def ternas(ap):
    return {soporte(ap, v) for v in vertices(ap) if len(soporte(ap, v)) >= 3}

def hilbert_numerador(bloques, w):
    """h del dual por el numerador de WEIGHTED_RESULTS §0, dividido por (1-y)^3."""
    m = len(w)
    big = [frozenset(b) for b in bloques]
    lineas = list(big)
    for p, q in combinations(range(m), 2):
        if not any(p in b and q in b for b in big):
            lineas.append(frozenset((p, q)))
    n = sum(w)
    grado = [0] * (n + 1)
    grado[0] += 1
    for L in lineas:
        masa = sum(w[p] for p in L)
        grado[n - masa] -= 1
    d = [0] * m
    for L in lineas:
        for p in L:
            d[p] += 1
    for p in range(m):
        grado[n - w[p]] += d[p] - 1
    beta = 1 - len(lineas) + sum(d[p] - 1 for p in range(m))
    grado[n] -= beta
    # dividir por (1-y)^3
    coef = grado[:]
    for _ in range(3):
        acc = 0
        nuevo = []
        for c in coef:
            acc += c
            nuevo.append(acc)
        assert nuevo[-1] == 0, nuevo
        coef = nuevo[:-1]
    while coef and coef[-1] == 0:
        coef.pop()
    return coef

def chequear(f, edges, Ts, etiqueta, pesos=None):
    ap = apexes(f, edges, Ts)
    m = len(ap)
    want = previsto(edges, f) if edges else set()
    got = ternas(ap) if m else set()
    ok_pg = geo_pg(ap) if m >= 2 else True
    ok_t = got == want
    V, E, c = celdas(ap) if m else (set(), set(), {})
    malos = criterio(m, [sorted(t) for t in want], c) if m >= 2 else []
    extra = ""
    if pesos:
        for w in pesos:
            H = hilb_gamma(ap, w, V)[0]
            h = hilbert_numerador([sorted(t) for t in want], w)
            # h_dual es lento si la masa crece; lo uso solo con masa <= 12
            if sum(w) <= 12:
                hd = h_dual(m, [sorted(t) for t in want], w)
                if hd != h:
                    extra += f" numerador≠actividad {hd} {h}"
            if H != h:
                extra += f" gamma≠numerador w={w} {H} {h}"
    estado = ok_pg and ok_t and not malos and not extra
    htxt = ""
    if pesos and estado:
        htxt = " H=ok"
    if (not estado) or not etiqueta.startswith("azar"):
        print(f"{'ok' if estado else 'FALLO'} {etiqueta} puntos={m} ternas={len(want)} "
              f"PG={ok_pg} ternas_ok={ok_t} celdas={malos}{htxt}{extra}", flush=True)
    return estado

def pesos_de(m):
    if m > 8:
        return None
    w2 = [1] * m
    w2[0] = 2
    return [[1] * m, w2]

def main():
    fallas = 0
    fallas += not uniforme(5)

    # ciclo de Berge
    edges = [(0, 1), (1, 2), (0, 2)]
    Ts = [F(1, 2), F(1, 3), F(1, 4)]
    fallas += not chequear(3, edges, Ts, "ciclo", pesos_de(6))

    # T común: debe fallar PG y crear la terna de cabezas
    ap = apexes(3, edges, [F(1, 5)] * 3)
    got = ternas(ap)
    cabezas = frozenset((3, 4, 5))
    malo = (not geo_pg(ap)) and (cabezas in got)
    print(f"{'ok' if malo else 'FALLO'} T común: PG={geo_pg(ap)} ternas_extra={sorted(tuple(sorted(t)) for t in got - previsto(edges, 3))}", flush=True)
    fallas += not malo

    # sistema completo sobre 4 y 5 bases
    for n in (4, 5):
        edges = [(i, j) for i, j in combinations(range(n), 2)]
        Ts = [F(1, k + 2) for k in range(len(edges))]
        fallas += not chequear(n, edges, Ts, f"completo {n}", pesos_de(n + len(edges)))

    # estrella: un punto en muchas ternas, hojas propias. También es un bosque.
    edges = [(0, i) for i in range(1, 6)]
    Ts = [F(1, k + 2) for k in range(len(edges))]
    fallas += not chequear(6, edges, Ts, "estrella", pesos_de(6 + len(edges)))

    # grafos al azar
    rng = random.Random(29)
    naz = nrank = 0
    for caso in range(200):
        n = rng.randint(2, 7)
        edges = [(i, j) for i, j in combinations(range(n), 2) if rng.random() < 0.45]
        if not edges and n < 3:
            continue
        Ts = [F(1, k + 2) for k in range(len(edges))]
        m = n + len(edges)
        # rango 3: no todo en una recta. Una sola terna sobre sus dos bases tiene rango 2.
        rango3 = (n >= 3 and not edges) or (len(edges) >= 1 and not (len(edges) == 1 and n == 2))
        naz += 1
        nrank += bool(rango3)
        fallas += not chequear(n, edges, Ts, f"azar {caso} n={n} aristas={len(edges)}",
                               pesos_de(m) if rango3 and m <= 8 else None)
    print(f"ok azar {naz} grafos, de ellos {nrank} de rango 3", flush=True)

    for _ in range(500):
        p, q = sorted(rng.sample(range(10), 2))
        u, v = sorted(rng.sample(range(10), 2))
        izq = 3 ** p + 3 ** q
        der = 3 ** u + 3 ** v
        if (izq == der) != ({p, q} == {u, v}):
            print("FALLO lema 3", p, q, u, v)
            fallas += 1
            break
        A, B, C = rng.sample(range(10), 3)
        if 3 ** A + 3 ** B == 2 * 3 ** C:
            print("FALLO lema 4", A, B, C)
            fallas += 1
            break
    else:
        print("ok lemas 3 y 4 en 500 muestras", flush=True)

    print(f"fallas {fallas}")
    return fallas

def uniforme(f):
    ap = [(F(3 ** i), -F(3 ** i)) for i in range(f)]
    ok = geo_pg(ap) and ternas(ap) == set()
    V, E, c = celdas(ap)
    malos = criterio(f, [], c)
    H = hilb_gamma(ap, [1] * f, V)[0]
    h = hilbert_numerador([], [1] * f)
    estado = ok and not malos and H == h
    print(f"{'ok' if estado else 'FALLO'} uniforme {f} PG={geo_pg(ap)} celdas={malos} H={H==h}", flush=True)
    return estado

if __name__ == "__main__":
    sys.exit(main())
