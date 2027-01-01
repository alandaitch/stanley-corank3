# Control del Lema M: en una pila LF con la clase de L ultima en cada etapa de P = (u_1, ..., u_p),
# la validez no depende de a(u_1) y se conserva al subir a(u_2), ..., a(u_p).
# Toma pilas LF validas halladas en puntos al azar, cambia a(u_1) al azar y sube los demas pesos de P,
# y controla la pila con el verificador de otra IA (Lema 4; con masa <= 110 tambien el ideal completo).
# Control negativo: bajar a(u_t) con t >= 2 debe romper la pila en algunos casos.
# Uso: python3 control_lema_m.py CANTIDAD SEMILLA
import sys, random, itertools
import uneje_lib as U

REGLA_U = [("sigma", "ultimo")]

if __name__ == "__main__":
    cant, sem = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(sem)
    g, pos, nfree = U.geo(175); todas = [list(s) for s in itertools.permutations(g.R)]
    hechas = ok_cnt = full = neg_rotas = neg = 0
    while hechas < cant:
        maxw = rng.choice((6, 12, 30))
        a = {p: rng.randint(1, maxw) for p in g.points}
        heavy = sorted(g.L, key=lambda u: (-a[u], u)); p = rng.randint(1, 4); P = heavy[:p]
        h = U.buscar_LFr(g, a, P, todas[:20], rng, REGLA_U, 200)
        if not h: continue
        hechas += 1
        for _ in range(3):
            b = dict(a); b[P[0]] = rng.randint(1, 4 * maxw)
            for u in P[1:]: b[u] = a[u] + rng.randint(0, 2 * maxw)
            ok, msg = U.check_1axis(g, b, list(zip(h["orden"], h["filas"])))
            assert ok, (a, b, h, msg)
            if sum(b.values()) <= 110:
                ok, msg = U.full_check_1axis(g, b, list(zip(h["orden"], h["filas"]))); assert ok, msg; full += 1
            ok_cnt += 1
        if p >= 2:
            b = dict(a); t = rng.randint(1, p - 1); b[P[t]] = 1; neg += 1
            ok, _ = U.check_1axis(g, b, list(zip(h["orden"], h["filas"])))
            if not ok: neg_rotas += 1
    print("pilas LF %d; pruebas con pesos cambiados %d, todas validas; ideales completos %d; control negativo: %d de %d rotas" % (hechas, ok_cnt, full, neg_rotas, neg), flush=True)
