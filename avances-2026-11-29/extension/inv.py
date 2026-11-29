"""Invariante G1: un estado es bueno si todo punto presente admite un paso paralelo.

Pregunta: desde un estado bueno y para cada elemento nuevo (paralelo o punto nuevo con d rectas),
existe un paso valido que llega a un estado bueno?
Uso: python3 inv.py <semilla> <tope_pesos> <segundos> <m_min> <m_max> <masa_max>
"""
import os
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ext  # noqa: E402
import geom  # noqa: E402


def iter_pasos(T, h, rng, tope):
    d = len(h) - 1
    T = sorted(T)
    nuevas = h[d] - len(T)
    if nuevas < 0:
        return
    tops = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
    nodos = [0]
    for f in ext.gen_firmas(T, rng):
        nodos[0] += 1
        if nodos[0] > tope:
            raise ext.Tope()
        T1 = []
        for t, i in zip(T, f):
            q = list(t)
            q[i] += 1
            T1.append(tuple(q))
        c1, S = ext.hilb_propio(T1, d)
        if any(c1[j] > h[j] for j in range(d + 1)):
            continue
        if nuevas == 0:
            if c1 == h:
                yield T, f, []
            continue
        cand = []
        for tp in tops:
            if tp in S:
                continue
            if any(tp[i] - 1 >= t[i] and all(tp[j] <= t[j] for j in range(3) if j != i) for t, i in zip(T, f)):
                continue
            cand.append(tp)
        if len(cand) < nuevas:
            continue
        rng.shuffle(cand)
        cuenta = c1[:]
        eleg = []

        def rec(i0, faltan):
            if faltan == 0:
                if cuenta == h:
                    yield list(eleg)
                return
            for i in range(i0, len(cand) - faltan + 1):
                nodos[0] += 1
                if nodos[0] > tope:
                    raise ext.Tope()
                a, b, c = cand[i]
                nv = [(x, y, z) for x in range(a + 1) for y in range(b + 1) for z in range(c + 1)
                      if (x, y, z) not in S]
                for mm in nv:
                    cuenta[sum(mm)] += 1
                if all(cuenta[j] <= h[j] for j in range(d + 1)):
                    S.update(nv)
                    eleg.append(cand[i])
                    yield from rec(i + 1, faltan - 1)
                    eleg.pop()
                    S.difference_update(nv)
                for mm in nv:
                    cuenta[sum(mm)] -= 1

        for V in rec(0, nuevas):
            yield T, f, V


_bueno = {}


def bueno(est, rng):
    if est not in _bueno:
        ok = True
        for p in range(est[0]):
            if ext.probar(est, "par", p, rng, 4000) != "si":
                ok = False
                break
        _bueno[est] = ok
    return _bueno[est]


def sucesor_bueno(est, tipo, dato, rng, max_pasos=150):
    m, big, a, T = est
    if tipo == "par":
        a2 = list(a)
        a2[dato] += 1
        m2, big2, a2 = m, big, tuple(a2)
    else:
        m2, big2, a2 = ext.extender(m, big, a, dato)
    h = ext.h_propio(m2, big2, a2)
    vistos = set()
    try:
        for Ts, f, V in iter_pasos(T, h, rng, 20000):
            T2 = []
            for t, k in zip(Ts, f):
                q = list(t)
                q[k] += 1
                T2.append(tuple(q))
            T2 = tuple(sorted(T2 + list(V)))
            if T2 in vistos:
                continue
            vistos.add(T2)
            assert ext.es_certificado(T2, m2, big2, a2)
            if bueno((m2, big2, a2, T2), rng):
                return "si", len(vistos)
            if len(vistos) >= max_pasos:
                return "tope", len(vistos)
    except ext.Tope:
        return "tope", len(vistos)
    return "no", len(vistos)


if __name__ == "__main__":
    semilla = int(sys.argv[1])
    tope_pesos = int(sys.argv[2])
    segundos = float(sys.argv[3])
    m_min, m_max = int(sys.argv[4]), int(sys.argv[5])
    masa_max = int(sys.argv[6])
    rng = random.Random(semilla)
    t0 = time.time()
    cats = {m: geom.catalogo(m) for m in range(m_min, m_max + 1)}
    cuenta = {}
    vistos = set()
    buenos = malos = 0
    fallas = open(os.path.join(ext.REG, "fallas_inv_%d.txt" % semilla), "w")
    while time.time() - t0 < segundos:
        m = rng.randint(m_min, m_max)
        big = rng.choice(cats[m])
        a = [rng.randint(1, tope_pesos) for _ in range(m)]
        while sum(a) > masa_max:
            a[rng.randrange(m)] = 1
        w = ext.palabra_valida(m, big, a, rng)
        if w is None:
            continue
        estados, _ = ext.pila_al_azar(m, big, a, w, rng, 4000)
        for est in estados:
            if est in vistos or sum(est[2]) < 4:
                continue
            vistos.add(est)
            if not bueno(est, rng):
                malos += 1
                continue
            buenos += 1
            pruebas = [("par", p, "par") for p in range(est[0])]
            for d in range(0, 4):
                exts = ext.extensiones(est[0], est[1], d)
                if len(exts) > 3:
                    exts = rng.sample(exts, 3)
                pruebas += [("nuevo", C, "d%d" % d) for C in exts]
            for tipo, dato, nombre in pruebas:
                r, k = sucesor_bueno(est, tipo, dato, rng)
                c = cuenta.setdefault(nombre, {"si": 0, "no": 0, "tope": 0})
                c[r] += 1
                if r == "no":
                    fallas.write("SIN SUCESOR BUENO %s %r dato %r pasos_validos %d\n" % (nombre, est, dato, k))
                    fallas.flush()
            if time.time() - t0 > segundos:
                break
    fallas.close()
    print("semilla", semilla, "tope_pesos", tope_pesos, "puntos", m_min, m_max, "masa max", masa_max)
    print("estados", len(vistos), "buenos", buenos, "no buenos", malos)
    for k in sorted(cuenta):
        print(k, cuenta[k])
    print("segundos", round(time.time() - t0, 1))
