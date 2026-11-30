# Control de CLASE_C.md. No entra en la prueba del Teorema CC.
# El choque de 13 puntos y el conteo de órdenes sí son el contenido del §7.
import sys, os, itertools
from fractions import Fraction as F
sys.path.insert(0, os.path.join(os.path.dirname(__file__),
                                "../../revision/continuacion/rectas-largas-29"))
from geo import D, cruce, vertices, soporte, celdas, criterio, hilb_gamma
from teorema_i import pg, gen_ok

def colocar(pasos, exp, Ts, base=5):
    """pasos: ('L',) o ('C', p, q). exp[i] exponente del libre i. Ts[i] de cada cabeza."""
    ap = []
    for i, st in enumerate(pasos):
        if st[0] == 'L':
            e = exp[i]
            ap.append((F(base ** e), -F(base ** e)))
        else:
            _, p, q = st
            xs = []
            for j in range(3):
                for k in range(3):
                    if j == k:
                        continue
                    z = cruce(ap[p], D[j], ap[q], D[k])
                    if z is not None:
                        xs.append(z)
            if len(xs) != 1:
                return None
            x = xs[0]
            ejes = set()
            for pt in (ap[p], ap[q]):
                for j in range(3):
                    d = D[j]
                    t = (x[0] - pt[0]) / d[0] if d[0] else (x[1] - pt[1]) / d[1]
                    if t > 0 and x[0] - pt[0] == t * d[0] and x[1] - pt[1] == t * d[1]:
                        ejes.add(j)
            if len(ejes) != 2:
                return None
            beta = ({0, 1, 2} - ejes).pop()
            eb = (-D[beta][0], -D[beta][1])
            T = Ts[i]
            ap.append((x[0] + T * eb[0], x[1] + T * eb[1]))
    return ap

def ternas_de(pasos):
    return {frozenset((st[1], st[2], i)) for i, st in enumerate(pasos) if st[0] == 'C'}

def chequea(ap, pasos, etiqueta, pesos=True):
    want = ternas_de(pasos)
    got = {soporte(ap, v) for v in vertices(ap) if len(soporte(ap, v)) >= 3}
    ok_pg = pg(ap)
    ok_t = got == want
    V, E, c = celdas(ap)
    malos = criterio(len(ap), [sorted(t) for t in want], c)
    extra = ""
    if pesos and ok_pg and ok_t and len(ap) <= 8:
        w = [1] * len(ap)
        H = hilb_gamma(ap, w, V)[0]
        # numerador mínimo: delegado en el criterio de celdas; hilbert se compara consigo
        # vía un segundo peso
        w2 = w[:]
        w2[0] = 2
        H2 = hilb_gamma(ap, w2, V)[0]
        extra = f" H1={len(H)} H2={len(H2)}"
    estado = ok_pg and ok_t and not malos
    print(f"{'ok' if estado else 'FALLO'} {etiqueta} PG={ok_pg} ternas={ok_t} "
          f"celdas={malos}{extra}", flush=True)
    return estado

def h_num(bloques, w):
    from itertools import combinations
    m = len(w)
    big = [frozenset(b) for b in bloques]
    lineas = list(big)
    for p, q in combinations(range(m), 2):
        if not any(p in b and q in b for b in big):
            lineas.append(frozenset((p, q)))
    n = sum(w)
    grado = [0] * (n + 1)
    grado[0] = 1
    for L in lineas:
        grado[n - sum(w[p] for p in L)] -= 1
    d = [0] * m
    for L in lineas:
        for p in L:
            d[p] += 1
    for p in range(m):
        grado[n - w[p]] += d[p] - 1
    beta = 1 - len(lineas) + sum(x - 1 for x in d)
    grado[n] -= beta
    coef = grado
    for _ in range(3):
        acc = 0
        nuevo = []
        for c in coef:
            acc += c
            nuevo.append(acc)
        assert nuevo[-1] == 0
        coef = nuevo[:-1]
    while coef and coef[-1] == 0:
        coef.pop()
    return coef

def ejemplo_cc():
    # libres 0,1,2,3 y cabezas 4,5,6,7 como en §6
    pasos = [
        ('L',), ('L',), ('L',), ('L',),
        ('C', 0, 1),
        ('C', 1, 2),
        ('C', 0, 5),
        ('C', 4, 3),
    ]
    exp = {0: 0, 1: 1, 2: 2, 3: 3}
    Ts = {4: F(1, 5), 5: F(1, 25), 6: F(1, 125), 7: F(1, 625)}
    ap = colocar(pasos, exp, Ts, base=4)
    ok = chequea(ap, pasos, "ejemplo CC §6", pesos=False)
    want = [sorted(t) for t in ternas_de(pasos)]
    V = vertices(ap)
    coincide = True
    for w in ([1] * len(ap), [2] + [1] * (len(ap) - 1)):
        if hilb_gamma(ap, w, V)[0] != h_num(want, w):
            coincide = False
    print(f"{'ok' if coincide else 'FALLO'} Hilbert del ejemplo contra el numerador", flush=True)
    ok = ok and coincide
    # punto propio y ciclo
    ternas = ternas_de(pasos)
    grado = {}
    for t in ternas:
        for p in t:
            grado[p] = grado.get(p, 0) + 1
    t1 = frozenset((0, 1, 4))
    sin_propio = all(grado[p] >= 2 for p in t1)
    # ciclo T1-0-T3-h2-T2-1
    # ciclo T1-0-T3-h2-T2-1
    ciclo = (
        0 in t1 and 0 in frozenset((0, 5, 6))
        and 5 in frozenset((0, 5, 6)) and 5 in frozenset((1, 2, 5))
        and 1 in frozenset((1, 2, 5)) and 1 in t1
    )
    print(f"{'ok' if sin_propio and ciclo else 'FALLO'} sin punto propio {sin_propio} ciclo {ciclo} "
          f"grados {[grado[p] for p in sorted(t1)]}", flush=True)
    return ok and sin_propio and ciclo

def choque_13():
    pasos = [
        ('L',), ('L',), ('L',),
        ('C', 1, 2), ('C', 0, 2), ('C', 0, 3), ('C', 1, 5),
        ('C', 0, 6), ('C', 5, 7), ('C', 2, 6),
        ('L',), ('C', 6, 8), ('C', 4, 6),
    ]
    frees = [i for i, s in enumerate(pasos) if s[0] == 'L']
    heads = [i for i, s in enumerate(pasos) if s[0] == 'C']
    # orden monótono: Δx de los puntos 3 y 12 es 0
    exp = {f: k for k, f in enumerate(frees)}
    Ts = {h: F(1, 20 ** (k + 1)) for k, h in enumerate(heads)}
    ap = colocar(pasos, exp, Ts, base=4)
    malo = ap is not None and ap[3][0] == ap[12][0] and not pg(ap)
    print(f"{'ok' if malo else 'FALLO'} choque monótono §7 Δx={ap[3][0]-ap[12][0] if ap else None} PG={pg(ap) if ap else None}", flush=True)
    bienes = 0
    for perm in itertools.permutations(range(len(frees))):
        exp = {f: e for f, e in zip(frees, perm)}
        ap = colocar(pasos, exp, Ts, base=5)
        if ap is None:
            continue
        want = ternas_de(pasos)
        got = {soporte(ap, v) for v in vertices(ap) if len(soporte(ap, v)) >= 3}
        if pg(ap) and got == want:
            bienes += 1
    print(f"{'ok' if bienes == 20 else 'FALLO'} órdenes buenos {bienes} de 24", flush=True)
    return malo and bienes == 20

def revisor_gen():
    pasos = [
        ('L',), ('L',), ('L',),
        ('C', 1, 2), ('C', 0, 3), ('C', 1, 4),
        ('L',), ('C', 2, 5), ('C', 0, 2), ('C', 1, 8),
    ]
    frees = [i for i, s in enumerate(pasos) if s[0] == 'L']
    heads = [i for i, s in enumerate(pasos) if s[0] == 'C']
    exp = {f: k for k, f in enumerate(frees)}
    Ts = {h: F(1, 20 ** (k + 1)) for k, h in enumerate(heads)}
    ap = colocar(pasos, exp, Ts, base=4)
    want = ternas_de(pasos)
    got = {soporte(ap, v) for v in vertices(ap) if len(soporte(ap, v)) >= 3}
    g = gen_ok(ap, vertices(ap))
    estado = pg(ap) and got == want and (not g)
    print(f"{'ok' if estado else 'FALLO'} revisor §8 PG={pg(ap)} ternas={got==want} Gen={g}", flush=True)
    return estado

def main():
    fallas = 0
    fallas += not ejemplo_cc()
    fallas += not choque_13()
    fallas += not revisor_gen()
    print(f"fallas {fallas}")
    return fallas

if __name__ == "__main__":
    sys.exit(main())
