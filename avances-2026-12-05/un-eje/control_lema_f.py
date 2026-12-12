# Control del Lema F: una pila de 1 eje de N que empieza por un punto u_1 de L (clase de L primera o ultima)
# se extiende a N + f (f libre en L, cualquier peso): se borra f primero; sus clases son los puntos de R sueltos,
# en el orden de los rayos de u_1 abiertos, y la clase de L en la misma posicion que en la etapa de u_1.
# Toma pilas LF validas de gp5 175, agrega 1 o 2 puntos libres y controla con la biblioteca de otra IA.
# Uso: python3 control_lema_f.py CANTIDAD SEMILLA
import sys, random, itertools
import uneje_lib as U

def extender(g1, a, orden, filas, f):
    """Agrega la etapa de f adelante. g1 es la geometria con f."""
    setR = set(g1.R); u1 = filas[0]
    clL = frozenset(p for p in g1.L if p != f)
    sueltos = []
    for cl in u1:
        if cl <= setR: sueltos += [frozenset([r]) for r in sorted(cl)]
    primera = not (u1[-1] <= setR)                       # la clase de L va ultima en u_1
    fila = (sueltos + [clL]) if primera else ([clL] + sueltos)
    return [f] + orden, [fila] + filas

if __name__ == "__main__":
    cant, sem = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem)
    g, pos, _ = U.geo(175); todas = [list(s) for s in itertools.permutations(g.R)]
    REG = [("sigma", "primero"), ("sigma", "ultimo")]
    hechas = full = 0
    while hechas < cant:
        m = rng.choice((5, 10, 25)); a = {p: rng.randint(1, m) for p in g.points}
        heavy = sorted(g.L, key=lambda u: (-a[u], u)); P = heavy[:rng.randint(1, 4)]
        h = U.buscar_LFr(g, a, P, todas[:15], rng, REG, 200)
        if not h: continue
        nf = rng.randint(1, 2); g1 = U.GeoGen(5, pos, nf); b = dict(a); orden, filas = h["orden"], h["filas"]
        for i in range(nf):
            f = "f%d" % i; b[f] = rng.randint(1, 3 * m)
            # geometria intermedia: los puntos libres f_0..f_i
            gi = U.GeoGen(5, pos, i + 1)
            orden, filas = extender(gi, b, orden, [[frozenset(c) for c in fl] for fl in filas], f)
        ok, msg = U.check_1axis(g1, b, list(zip(orden, filas))); assert ok, (msg, orden)
        if sum(b.values()) <= 110:
            ok, msg = U.full_check_1axis(g1, b, list(zip(orden, filas))); assert ok, msg; full += 1
        hechas += 1
    print("pilas LF extendidas con 1 o 2 puntos libres: %d, todas validas; ideales completos %d" % (hechas, full), flush=True)
