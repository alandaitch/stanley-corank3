# Control del motor propio: (1) Lema 4 por cortes = inclusion de escaleras (definicion); (2) buscador C++ = fuerza bruta con Lema 4 directo.
import random, sys, itertools, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import revision_liviana_lib as B
rng = random.Random(20261205)
def geo_azar(tipo, rng, maxl=1):
    rR = B.rectas_R(tipo); libres = list(rR); rng.shuffle(libres); grupos = []
    while libres:
        l = libres.pop()
        u = rng.random()
        if u < 0.3: continue
        par = [m for m in libres if not set(m) & set(l)]
        if par and rng.random() < 0.5:
            m = rng.choice(par); libres.remove(m); grupos.append([l, m])
        else: grupos.append([l])
    nf = rng.randint(0, 2); nf = max(nf, 2 - len(grupos))
    return B.Geo(tipo, grupos, nf)
# (1) escaleras vs Lema 4
n1 = bad1 = val1 = 0; t0 = time.time()
while n1 < 3000:
    tipo = rng.choice(["gp3", "c3", "gp4", "k1", "gp5", "c3a", "c3b", "c4"]); g = geo_azar(tipo, rng)
    a = [rng.randint(1, 4) for _ in range(g.np)]
    sigma = list(range(g.k)); rng.shuffle(sigma); omega = list(range(g.nplaces)); rng.shuffle(omega)
    if sum(a) > 40: continue
    x, _ = B.pila_anidada(g, sigma, omega, a); y = B.pila_anidada_por_escaleras(g, sigma, omega, a)
    n1 += 1; bad1 += (x != y); val1 += bool(x)
    if x != y: print("DISCREPANCIA", tipo, a, sigma, omega)
print("(1) Lema 4 por cortes vs inclusion de escaleras: %d pares (sigma, omega) al azar (%d anidados, %d no); discrepancias %d; %.0f s" % (n1, val1, n1 - val1, bad1, time.time() - t0))
# cuantos validos
# (2) C++ vs fuerza bruta (lugares <= 6, k <= 4)
n2 = bad2 = si = 0; t0 = time.time(); casos = []
while len(casos) < 400:
    tipo = rng.choice(["gp2", "gp3", "c3", "gp4", "k1", "c4r4"]); g = geo_azar(tipo, rng)
    if g.nplaces > 6: continue
    a = [rng.randint(1, rng.choice([2, 3, 6, 12])) for _ in range(g.np)]
    casos.append((g, a))
res = B.correr(casos)
for (g, a), (est, nod, sg, om) in zip(casos, res):
    fb = B.fuerza_bruta(g, a); n2 += 1; si += fb is not None
    if (est == "FOUND") != (fb is not None): bad2 += 1; print("DISCREPANCIA C++/fb", a, est, fb)
    if est == "FOUND":
        ok, _ = B.pila_anidada(g, sg, om, a)
        if not ok: bad2 += 1; print("C++ devolvio pila invalida", a, sg, om)
print("(2) C++ vs fuerza bruta: %d casos (%d con pila, %d sin pila); discrepancias %d; %.0f s" % (n2, si, n2 - si, bad2, time.time() - t0))
# (3) casos con anfitriones pesados (sin hipotesis): comparar C++ y fuerza bruta, buscando casos SIN pila
n3 = bad3 = sin = 0; t0 = time.time(); casos = []
while len(casos) < 3000:
    tipo = rng.choice(["gp3", "c3", "gp4", "k1", "gp5", "c3a"]); g = geo_azar(tipo, rng)
    if g.nplaces > 7: continue
    a = [rng.randint(1, 12) for _ in range(g.k)] + [rng.randint(1, 40) for _ in range(g.nL)]
    casos.append((g, a))
res = B.correr(casos)
cand = [(c, r) for c, r in zip(casos, res) if r[0] == "NONE"]
print("(3) casos %d; el C++ dice SIN pila en %d" % (len(casos), len(cand)))
posi = [(c, r) for c, r in zip(casos, res) if r[0] == "FOUND"]
rng.shuffle(posi)
for (g, a), (est, nod, sg, om) in cand[:25] + posi[:40]:
    if g.nplaces > 6 and g.k > 4: continue
    fb = B.fuerza_bruta(g, a); n3 += 1
    if (est == "FOUND") != (fb is not None): bad3 += 1; print("DISCREPANCIA", a, est, fb)
    if est == "FOUND":
        ok, _ = B.pila_anidada(g, sg, om, a)
        if not ok: bad3 += 1
    else: sin += 1
print("(3) controlados con fuerza bruta: %d (de ellos %d sin pila); discrepancias %d; %.0f s" % (n3, sin, bad3, time.time() - t0))
