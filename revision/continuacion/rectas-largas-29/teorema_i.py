# Control del Teorema I: 100 instancias al azar con código propio.
# Uso: python3 teorema_i.py [grilla]   (grilla: parámetros enteros chicos, para buscar fallas de (Gen))
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *
from itertools import combinations
from fractions import Fraction as F

GRILLA = len(sys.argv) > 1 and sys.argv[1] == 'grilla'
random.seed(2911 if not GRILLA else 13)


def rnd(lo, hi):
    if GRILLA:
        return F(random.randint(lo, hi))
    return F(random.randint(lo * 10**6, hi * 10**6), 10**6) + F(1, random.randint(10**3, 10**4))


def pg(ap):
    for a, b in combinations(ap, 2):
        d = (b[0] - a[0], b[1] - a[1], 0)
        if len(set(d)) < 3:
            return False
    return True


def en_rayo(c, j, z):
    d = D[j]
    t = (z[0] - c[0]) / d[0] if d[0] != 0 else (z[1] - c[1]) / d[1]
    return t > 0 and z[0] - c[0] == t * d[0] and z[1] - c[1] == t * d[1], t


def gen_ok(ap, V):
    for x in V:
        P = soporte(ap, x)
        if len(P) != 2 or x in ap:
            continue
        ejes = set()
        for p in P:
            for j in range(3):
                if en_rayo(ap[p], j, x)[0]:
                    ejes.add(j)
        b = ({0, 1, 2} - ejes).pop()
        for z in set(ap) | V:
            if en_rayo(x, b, z)[0]:
                return False
    return True


def generar(m):
    # espacio lineal en la clase C: cada punto nuevo completa a lo sumo una recta
    trip = []
    pasos = []
    while True:
        trip, pasos = [], []
        for e in range(m):
            pares = [(p, q) for p, q in combinations(range(e), 2)
                     if not any(p in t and q in t for t in trip)]
            if e >= 3 and pares and random.random() < 0.7:
                p, q = random.choice(pares)
                trip.append(frozenset([p, q, e]))
                pasos.append(('cruce', p, q))
            else:
                pasos.append(('libre',))
        if trip:
            return trip, pasos


def bosque(m, trip):
    # grafo de incidencia puntos-ternas sin ciclos
    n_v = m + len(trip)
    n_e = sum(len(t) for t in trip)
    par = list(range(n_v))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for i, t in enumerate(trip):
        for p in t:
            a, b = f(p), f(m + i)
            if a == b:
                return False
            par[a] = b
    return True


def construir(m, pasos):
    ap = []
    fallas_gen = 0
    for e, st in enumerate(pasos):
        for intento in range(200):
            V = vertices(ap) if ap else set()
            if st[0] == 'libre':
                c = (rnd(-40, 40), rnd(-40, 40))
            else:
                _, p, q = st
                # x = L_p ∩ L_q
                xs = set()
                for j in range(3):
                    for k in range(3):
                        if j != k:
                            z = cruce(ap[p], D[j], ap[q], D[k])
                            if z is not None:
                                xs.add(z)
                assert len(xs) == 1
                x = xs.pop()
                ejes = {j for j in range(3) for r in (p, q) if en_rayo(ap[r], j, x)[0]}
                assert len(ejes) == 2
                b = ({0, 1, 2} - ejes).pop()
                eb = (-D[b][0], -D[b][1])
                u0 = F(10**9)
                for z in V | set(ap):
                    ok, t = en_rayo(x, b, z)  # x + t D[b]: semieje inferior
                    ok2, t2 = en_rayo(x, b, (2 * x[0] - z[0], 2 * x[1] - z[1]))  # reflejo: semieje superior
                    if ok2:
                        u0 = min(u0, t2)
                T = rnd(0, 1) * min(u0, F(5)) if not GRILLA else F(random.randint(1, 4))
                if T <= 0 or T >= u0:
                    continue
                c = (x[0] + T * eb[0], x[1] + T * eb[1])
            ap2 = ap + [c]
            if not pg(ap2):
                continue
            V2 = vertices(ap2)
            # N_{A'} = N' : vértices triples exactamente las ternas previstas
            if not gen_ok(ap2, V2):
                fallas_gen += 1
                continue
            ap = ap2
            break
        else:
            return None, fallas_gen
    return ap, fallas_gen


def principal():
    inst = 0
    ok_n = ok_h = no_bosque = fg_tot = abort = 0
    while inst < 100:
        m = random.randint(5, 9)
        trip, pasos = generar(m)
        ap, fg = construir(m, pasos)
        fg_tot += fg
        if ap is None:
            abort += 1
            print('abortada', m, pasos, flush=True)
            continue
        inst += 1
        V, E, c = celdas(ap)
        bl = [sorted(t) for t in trip]
        malos = criterio(m, bl, c)
        triples = {soporte(ap, v) for v in V if len(soporte(ap, v)) >= 3}
        okn = (triples == set(trip)) and pg(ap) and not malos
        w = [random.randint(1, 2) for _ in range(m)]
        if sum(w) > 14:
            w = [1] * m
        H = hilb_gamma(ap, w, V)[0]
        h = h_dual(m, bl, w)
        okh = H == h
        ok_n += okn; ok_h += okh
        nb = not bosque(m, trip)
        no_bosque += nb
        print(inst, m, len(trip), 'no-bosque' if nb else 'bosque', 'N_A=N' if okn else 'FALLA N', 'H ok' if okh else ('FALLA H', H, h), flush=True)
    print(f'instancias {inst}; N_A=N {ok_n}; Hilb ok {ok_h}; no-bosque {no_bosque}; rechazos por (Gen) {fg_tot}; abortadas {abort}')


if __name__ == '__main__':
    principal()
