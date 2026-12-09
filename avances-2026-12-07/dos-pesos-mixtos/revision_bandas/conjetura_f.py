# Punto 3 de la revisión (BANDAS §3: equivalencia y Conjetura F′).
# Uso:
#   python3 conjetura_f.py clasicos            # espacios clásicos sin punto bueno y extras
#   python3 conjetura_f.py azar N SEMILLA      # N espacios al azar sin punto bueno
#   python3 conjetura_f.py perfiles NMIN NMAX  # todo perfil (n, tamaños de rectas largas)
#                                              # que cumple condiciones necesarias
#   python3 conjetura_f.py control             # controles negativos
import sys, time, random, itertools, json
from collections import Counter
sys.path.insert(0, '.')
from lib_bandas import *

modo_uso = sys.argv[1] if len(sys.argv) > 1 else 'clasicos'
t0 = time.time()


def fano():
    return 7, [[0, 1, 2], [0, 3, 4], [0, 5, 6], [1, 3, 5], [1, 4, 6], [2, 3, 6], [2, 4, 5]]


def ag23():
    P = lambda x, y: 3 * (x % 3) + (y % 3)
    L = []
    for b in range(3):
        L.append([P(x, b) for x in range(3)])          # y = b
        L.append([P(b, y) for y in range(3)])          # x = b
        L.append([P(x, x + b) for x in range(3)])      # y = x + b
        L.append([P(x, 2 * x + b) for x in range(3)])  # y = 2x + b
    return 9, L


def pappus():
    A1, A2, A3, B1, B2, B3, C1, C2, C3 = range(9)
    return 9, [[A1, A2, A3], [B1, B2, B3], [A1, B2, C3], [A2, B1, C3], [A1, B3, C2], [A3, B1, C2],
               [A2, B3, C1], [A3, B2, C1], [C1, C2, C3]]


def mobius_kantor():
    return 8, [[i, (i + 1) % 8, (i + 3) % 8] for i in range(8)]


def desargues():
    pts = list(itertools.combinations(range(5), 2))
    idx = {p: i for i, p in enumerate(pts)}
    L = [[idx[p] for p in itertools.combinations(T, 2)] for T in itertools.combinations(range(5), 3)]
    return 10, L


def ciclico(v, bases):
    L = []
    vistos = set()
    for B in bases:
        for i in range(v):
            Bl = tuple(sorted((x + i) % v for x in B))
            if Bl not in vistos:
                vistos.add(Bl)
                L.append(list(Bl))
    return v, L


def pg23():
    return ciclico(13, [[0, 1, 3, 9]])


def pg24():
    return ciclico(21, [[3, 6, 7, 12, 14]])


def sts13():
    return ciclico(13, [[0, 1, 4], [0, 2, 7]])


def sts15():
    # puntos y rectas de PG(3,2) como sistema triple de Steiner
    pts = [v for v in range(1, 16)]
    idx = {v: i for i, v in enumerate(pts)}
    L = set()
    for a in pts:
        for b in pts:
            if a < b:
                L.add(tuple(sorted((idx[a], idx[b], idx[a ^ b]))))
    return 15, [list(x) for x in L]


def ag24():
    # GF(4) = {0, 1, x, x+1} como 0..3; suma = xor; producto por tabla
    mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    P = lambda x, y: 4 * x + y
    L = []
    for b in range(4):
        L.append([P(b, y) for y in range(4)])
    for s in range(4):
        for b in range(4):
            L.append([P(x, mul[s][x] ^ b) for x in range(4)])
    return 16, L


def dos_rectas(k1, k2, comparten):
    """Dos rectas de k1 y k2 puntos, con un punto común o disjuntas."""
    if comparten:
        n = k1 + k2 - 1
        return n, [list(range(k1)), [0] + list(range(k1, n))]
    n = k1 + k2
    return n, [list(range(k1)), list(range(k1, n))]


def triangulo(k):
    """Tres rectas de k puntos que se cortan dos a dos en tres vértices."""
    v = [0, 1, 2]
    n = 3 + 3 * (k - 2)
    nxt = 3
    L = []
    for (a, b) in [(0, 1), (1, 2), (0, 2)]:
        L.append([a, b] + list(range(nxt, nxt + k - 2)))
        nxt += k - 2
    return n, L


def tres_concurrentes(k):
    n = 1 + 3 * (k - 1)
    return n, [[0] + list(range(1 + r * (k - 1), 1 + (r + 1) * (k - 1))) for r in range(3)]


def prueba(nombre, n, grandes, directo=True, ambos=True):
    rectas = completa(n, grandes)
    assert es_espacio_lineal(n, rectas)
    buenos = puntos_buenos(range(n), rectas)
    tams = tamanos_largos(range(n), rectas)
    hf = h_formula(n, tams)
    if directo and n <= 16:
        hd = h_dual_directo(range(n), rectas)
        assert hd == hf, (nombre, hd, hf)
    hp = h_prima(n, tams)
    assert hp == [hf[i + 1] - (i + 2) for i in range(n - 3)]
    t1 = time.time()
    G = busca_ideal(n - 3, hf, must_in=cara(n), tiempo=600)
    dt1 = time.time() - t1
    r1 = 'hallado' if isinstance(G, set) else G
    if isinstance(G, set):
        ok, info = verifica_ideal_unitario(G, n - 3, hf)
        assert ok, info
        assert set(cara(n)) <= G
    r2 = None
    if ambos:
        Gp = busca_ideal(n - 4, hp, tiempo=600)
        r2 = 'hallado' if isinstance(Gp, set) else Gp
        if isinstance(Gp, set):
            ok2, _ = verifica_ideal_unitario(Gp, n - 4, hp)
            assert ok2
            GQ = set(cara(n)) | {(x, y, z + 1) for (x, y, z) in Gp}
            ok3, info3 = verifica_ideal_unitario(GQ, n - 3, hf)
            assert ok3, info3
    print('  %-28s n=%2d buenos=%d rectas largas=%s h=%s h\'=%s  G_Q^0 con F: %s (%.1fs)  G\' con h\': %s'
          % (nombre, n, len(buenos), dict(Counter(tams)), hf, hp, r1, dt1, r2))
    sys.stdout.flush()
    return r1, r2, len(buenos)


if modo_uso == 'clasicos':
    print('Espacios clásicos (los cinco de la nota) y extras')
    for nombre, f in [('Fano', fano), ('AG(2,3)', ag23), ('Pappus', pappus), ('Möbius-Kantor 8_3', mobius_kantor),
                      ('Desargues', desargues)]:
        n, L = f()
        prueba(nombre, n, L)
    print('Extras sin punto bueno')
    extras = [('PG(2,3)', pg23()), ('STS(13) cíclico', sts13()), ('STS(15) = PG(3,2)', sts15()),
              ('AG(2,4)', ag24()), ('PG(2,4)', pg24())]
    for k1, k2, c in [(3, 3, True), (4, 4, True), (5, 5, True), (6, 6, True), (4, 6, True), (3, 7, True),
                      (3, 3, False), (4, 4, False), (5, 5, False), (3, 6, False)]:
        extras.append(('dos rectas %d+%d %s' % (k1, k2, 'con punto común' if c else 'disjuntas'), dos_rectas(k1, k2, c)))
    for k in (3, 4, 5):
        extras.append(('triángulo de rectas de %d' % k, triangulo(k)))
        extras.append(('tres concurrentes de %d' % k, tres_concurrentes(k)))
    for nombre, (n, L) in extras:
        prueba(nombre, n, L, directo=(n <= 14))

elif modo_uso == 'azar':
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    SEM = int(sys.argv[3]) if len(sys.argv) > 3 else 11
    rng = random.Random(SEM)
    hechos = Counter()
    perfiles = set()
    intentos = 0
    while hechos['espacios'] < N and intentos < 200000:
        intentos += 1
        n = rng.randint(6, 12)
        grandes = espacio_azar(n, rng, intentos=rng.randint(n, 6 * n))
        rectas = completa(n, grandes)
        if rango(range(n), recta_de(rectas)) < 3:
            continue
        if puntos_buenos(range(n), rectas):
            continue
        tams = tamanos_largos(range(n), rectas)
        perfiles.add((n, tuple(tams)))
        r1, r2, _ = prueba('azar %d' % hechos['espacios'], n, grandes, directo=(n <= 12))
        hechos['espacios'] += 1
        hechos['G_Q^0 con F ' + r1] += 1
        hechos['G\' ' + str(r2)] += 1
    print('RESUMEN', dict(hechos), 'perfiles distintos', len(perfiles), 'intentos', intentos)

elif modo_uso == 'perfiles':
    NMIN = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    NMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    cache = {}
    tot = Counter()
    for n in range(NMIN, NMAX + 1):
        cn = Counter()
        tope = b2(n)

        def gen(maxs, resto_pares, actual):
            yield list(actual)
            for s in range(min(maxs, n - 1), 2, -1):
                if b2(s) <= resto_pares:
                    actual.append(s)
                    yield from gen(s, resto_pares - b2(s), actual)
                    actual.pop()

        for tams in gen(n - 1, tope, []):
            tams = sorted(tams, reverse=True)
            if tams:
                s1 = tams[0]
                if s1 == n - 1 and len(tams) > 1:
                    continue
                if len(tams) >= 2 and tams[0] + tams[1] > n + 1:
                    continue
                # pares entre los n - s1 puntos fuera de la recta mayor
                if sum(b2(s - 1) for s in tams[1:]) > b2(n - s1):
                    continue
            hp = h_prima(n, tams)
            cn['perfiles'] += 1
            if any(x < 0 for x in hp):
                cn['h\' negativo'] += 1
                print('  h\' NEGATIVO', n, tams, hp)
                continue
            if hp and hp[0] == 0:
                cn['h\' nulo (casi lápiz)'] += 1
                continue
            key = tuple(hp)
            if key not in cache:
                G = busca_ideal(n - 4, hp, tiempo=300)
                cache[key] = 'puro' if isinstance(G, set) else G
                if isinstance(G, set):
                    ok, info = verifica_ideal_unitario(G, n - 4, hp)
                    assert ok, info
            cn['h\' ' + cache[key]] += 1
            if cache[key] != 'puro':
                print('  NO PURO', n, tams, hp, cache[key])
        print('  n = %d: %s  vectores h\' distintos acumulados: %d  %.0fs' % (n, dict(cn), len(cache), time.time() - t0))
        sys.stdout.flush()
        tot.update(cn)
    print('RESUMEN', dict(tot), 'vectores h\' distintos', len(cache))

elif modo_uso == 'control':
    print('Controles negativos')
    # 1. el de la nota: cuatro unidades con h = (1,3,6,3): imposible por conteo (h_3 = 3 < 4)
    h = [1, 3, 6, 3]
    r = busca_ideal(3, h, must_in=[(j, 3 - j, 0) for j in range(4)])
    print('  nota: h = (1,3,6,3) con cuatro unidades:', r, '(h_3 = 3 < 4: falla por conteo)')
    # 2. no trivial: h = (1,3,6,10,7) admite ideal puro; con F (5 puntos de grado 4) no:
    #    h' = (1,3,6,2) no es O-sucesión pura y el conteo no lo excluye.
    h = [1, 3, 6, 10, 7]
    r0 = busca_ideal(4, h)
    r1 = busca_ideal(4, h, must_in=cara(7))
    r1z = busca_ideal_z3(4, h, must_in=cara(7))
    print('  h = (1,3,6,10,7): ideal puro sin pedir F:', 'hallado' if isinstance(r0, set) else r0,
          '; con F (milp):', r1 if isinstance(r1, str) else 'hallado', '; con F (z3):', r1z if isinstance(r1z, str) else 'hallado')
    # 3. h' = (1,3,6,2) directamente
    r2 = busca_ideal(3, [1, 3, 6, 2])
    print('  h\' = (1,3,6,2):', r2 if isinstance(r2, str) else 'hallado')
    # 4. Fano: con F se halla; con F y sin un punto de grado 3 fuera de F se mide la holgura
    n, L = fano()
    hf = h_formula(n, tamanos_largos(range(n), completa(n, L)))
    Gs = busca_ideal(n - 3, hf, must_in=cara(n))
    print('  Fano con F:', 'hallado' if isinstance(Gs, set) else Gs)
    # 5. control del motor: vectores puros conocidos y no puros conocidos en grado bajo
    for hv, esperado in [([1, 3, 6, 3], 'puro'), ([1, 3, 6, 2], 'no'), ([1, 3, 4, 4], 'puro'), ([1, 2, 3, 4], 'puro'),
                         ([1, 3, 5, 1], 'no'), ([1, 3, 1], 'no'), ([1, 2, 1], 'puro')]:
        G = busca_ideal(len(hv) - 1, hv)
        Gz = busca_ideal_z3(len(hv) - 1, hv)
        print('  motor', hv, 'milp:', 'puro' if isinstance(G, set) else G, ' z3:', 'puro' if isinstance(Gz, set) else Gz,
              ' esperado:', esperado)
    # 6. casi lápiz: n - 1 puntos en una recta y uno fuera. Tiene punto bueno y G_Q^0 = F.
    #    Ahí h' = 0: no es O-sucesión (h'_0 = 0). La Conjetura F′ literal falla en este caso.
    for n in range(4, 11):
        grandes = [list(range(n - 1))]
        rectas = completa(n, grandes)
        tams = tamanos_largos(range(n), rectas)
        hf = h_formula(n, tams)
        hd = h_dual_directo(range(n), rectas)
        hp = h_prima(n, tams)
        okF, _ = verifica_ideal_unitario(set(cara(n)), n - 3, hf)
        # otro ideal puro con la misma serie que no contiene F: la cara y = 0
        Gy = {(x, 0, d - x) for d in range(n - 2) for x in range(d + 1)}
        okY, _ = verifica_ideal_unitario(Gy, n - 3, hf)
        print('  casi lápiz n=%d: buenos=%d h=%s (directo igual: %s) h\'=%s  F es G_Q^0: %s  cara y=0 es G_Q^0 sin F: %s'
              % (n, len(puntos_buenos(range(n), rectas)), hf, hd == hf, hp, okF, okY and not set(cara(n)) <= Gy))
print('FIN %.0fs' % (time.time() - t0))
