# Control del Lema AE (absorcion exacta). e = punto de R privado y mas liviano que todos los demas salvo quizas r_1.
# N'' = N sin e y sin los anfitriones de las rectas por e. Si (sigma', omega'') es una pila de recta fija anidada de N'',
# entonces sigma = (sigma', e) y omega = (b_1, ..., b_{k-1}, omega'') es una de N, con b_s el lugar del par (r_s, e).
# Pesos de L cualesquiera (tambien pesados). Cada pila armada pasa check_1axis (otra IA).
# Uso: python3 regla_absorcion.py CANT SEMILLA
import sys, os, random, itertools
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
from cubrir_exacto import RF, GeoGen, check_1axis
import regla_lib as RL
def pila_geo(g, a, sg, om):
    rango = {x: i for i, x in enumerate(om)}; tb = RF.tablas(g, a, sg)
    return [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(sg, tb)]
if __name__ == "__main__":
    cant, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); hechas = sin_base = buenas = 0; neg = negmal = 0
    while hechas < cant:
        k = rng.choice([4, 5, 6, 7]); e = k - 1
        bl = RL.patron_al_azar(k - 1, rng, rng.choice([0.3, 0.6, 0.9]), rng.choice([2, 3]), 0.2)   # patron de R'' = {0..k-2}
        priv = [[(i, e)] for i in range(k - 1) if rng.random() < 0.7]                           # rectas por e: anfitrion propio o virtual
        nlib = rng.choice([2, 3])                                                                # puntos libres: L'' tiene al menos 2 puntos
        g = GeoGen(k, bl + priv, nlib); g2 = GeoGen(k - 1, bl, nlib)
        wR = [rng.randint(5, 30) for _ in range(k - 1)]; wR.append(rng.randint(1, min(wR)))
        a = {"r%d" % i: wR[i] for i in range(k)}
        for i in range(len(bl)): a["u%d" % i] = rng.randint(1, 60)
        for j in range(len(priv)): a["u%d" % (len(bl) + j)] = rng.randint(1, 60)
        for j in range(nlib): a["f%d" % j] = rng.randint(1, 60)
        a2 = {p: a[p] for p in g2.points}
        base = RF.buscar_omega(g2, a2, iteraciones=4000, rng=rng)
        if base is None: sin_base += 1; continue
        hechas += 1; sg2, om2, _ = base
        b = []
        for s, r in enumerate(sg2):
            i = int(r[1:]); x = next((j for j, pr in enumerate(priv) if pr[0][0] == i), None)
            b.append("u%d" % (len(bl) + x) if x is not None else ("v", r, "r%d" % e))
        sg = list(sg2) + ["r%d" % e]; om = b + list(om2)
        ok, msg = check_1axis(g, a, pila_geo(g, a, sg, om)); assert ok, (msg, bl, priv, a, sg, om); buenas += 1
        # control negativo: el bloque b al reves
        om_n = b[::-1] + list(om2); okn, _ = check_1axis(g, a, pila_geo(g, a, sg, om_n)); neg += 1; negmal += (not okn)
    print("Lema AE: %d instancias con pila de N'' (sin pila hallada para N'': %d); pilas armadas que pasan check_1axis: %d. Control negativo (bloque al reves): fallan %d de %d"
          % (hechas, sin_base, buenas, negmal, neg))
