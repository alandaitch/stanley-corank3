# Proposición 15.1: proceso par del D' bicolor corrido primero.
# (1) D' fino propio (INF, sección 2) sobre el tablero fino de DC, con y sin recorte.
# (2) Proceso par propio sobre filas unitarias (sección 11.1).
# Compara cadenas, controla terminación, (B1) par y etiquetas.
import sys, os, random, json
from bisect import bisect_left, insort
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_nucleo import *
from rv_geo import *
from rv_P2 import geos_catalogo, geos_pg

def dprima(R, filas, k, factor, base, recorte):
    """R: necesidades por nivel (lista, nivel 1..J). filas: longitudes (unitarias si factor=2).
    factor: filas unitarias por fila fina. base: filas unitarias de la base.
    Devuelve (cadenas, motivo)."""
    free = sorted(filas)  # ascendente
    nu = [0] + list(R)
    p = len(R)
    cad = []
    def f(i):  # fila fina i (i>=0) desde arriba
        idx = factor * i + base if i >= 1 else base
        return free[-idx] if idx <= len(free) else None
    guard = 0
    while any(nu[1:]):
        guard += 1
        if guard > 10000: return cad, "bucle"
        if recorte:
            while p > 0 and nu[p] == 0: p -= 1
        if p == 0: return cad, "p=0 con necesidad"
        fp = f(p)
        if fp is None: return cad, "falta f_p"
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]: q += 1
        ch = []
        for i in range(1, q + 1):
            if u[i] > f(i): return cad, "oferta > fila"
            ch.append(u[i]); nu[i] -= u[i]
        if q > 0:
            del free[len(free) - (factor * q + base):]
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if rho == 0: continue
            nfil = factor * (2 if i == 1 else 1) if factor == 2 else (2 if i == 1 else 1)
            if factor == 2 and i == 1: nfil = base + 2
            for _ in range(nfil):
                pos = bisect_left(free, rho)
                if pos == len(free): return cad, "sin reserva"
                del free[pos]
            ch.append(rho); nu[i] = 0
        if ch: cad.append(ch)
        p = q
    return cad, "ok"

def control(ch, R, x):
    for c in ch:
        for a, b in zip(c, c[1:]):
            if not (b < a or a == b == x): return False
    L = max([len(c) for c in ch] + [0])
    return [sum(c[i] for c in ch if len(c) > i) for i in range(L)] == list(R)

rng = random.Random(15)
st = {}
def an(k): st[k] = st.get(k, 0) + 1
geos = geos_catalogo(rng, 3000) + geos_pg(rng, 2500)
if len(sys.argv) > 1:
    geos = []
    for _ in range(int(sys.argv[1])):
        q = rng.choice([7, 11, 13])
        pts, rect = pg_rectas(q)
        L = rng.choice(rect)
        otros = [p for p in range(len(pts)) if p not in L]
        m = rng.randint(4, min(len(otros), rng.choice([15, 30, 60])))
        sub = list(L) + rng.sample(otros, m)
        geos.append((sub, restringir(rect, sub)))
for pts, rect in geos:
    mx = max(len(L) for L in rect)
    L0 = rng.choice([L for L in rect if len(L) >= mx - (1 if rng.random() < 0.3 else 0)]) if len(sys.argv) == 1 else max(rect, key=len)
    peso = {p: 2 for p in pts}
    pr = rng.choice([0.0, 0.15, 0.3, 0.6, 1.0])
    for p in L0:
        if rng.random() < pr: peso[p] = 1
    G = Geo(pts, rect, peso)
    L0i = frozenset(G.idx[p] for p in L0)
    K = G.masa(L0i)
    if K < 3 or any(G.masa(L) > K for L in G.rectas): continue
    x = G.np - len(L0i)
    if x < 2: continue
    P = G.perfil(L0i)
    RE = P['RE']
    if not RE: an('sin nivel par'); continue
    an('instancias')
    Kf = K // 2
    fino = [x] * Kf + list(range(1, x))
    unit = [x] * K + [l for l in range(1, x) for _ in (0, 1)]
    c1, m1 = dprima(RE, fino, x, 1, 1, True)
    c2, m2 = dprima(RE, fino, x, 1, 1, False)
    c3, m3 = dprima(RE, unit, x, 2, 2, False)
    c4, m4 = dprima(RE, unit, x, 2, 2, True)
    an('fino recorte ' + m1); an('fino sin recorte ' + m2); an('unit sin recorte ' + m3); an('unit recorte ' + m4)
    if m1 == 'ok' and not control(c1, RE, x): an('fino recorte: control falla')
    if m3 == 'ok' and not control(c3, RE, x): an('unit: control falla')
    an('unit==fino (ambos sin recorte): %s' % (c3 == c2 and m3 == m2))
    an('unit==fino (ambos con recorte): %s' % (c4 == c1 and m4 == m1))
    an('recorte cambia cadenas: %s' % (c1 != c2))
print(json.dumps(st, sort_keys=True, ensure_ascii=False))
