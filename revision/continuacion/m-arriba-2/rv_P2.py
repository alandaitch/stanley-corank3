# Control adversarial del Teorema P''.
# Para geometrías reales (catálogo y PG(2,q)) con H par y (A):
#   enumera (o muestrea) sistemas bicolores, filtra (B1)-(B4),
#   arma la pila con la regla literal de la prueba y la verifica contra h por conteo.
# Uso: python3 rv_P2.py modo semilla cantidad
#   modo: catalogo | pg | numerico
import sys, os, random, itertools, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_nucleo import *
from rv_geo import *

def cadenas(R, x):
    """Todas las cadenas c con c_t <= R_t."""
    out = []
    def rec(c):
        if c:
            out.append(tuple(c))
        t = len(c)
        if t >= len(R):
            return
        ub = min(x, R[t]) if t == 0 else min(R[t], c[-1] if c[-1] == x else c[-1] - 1)
        for v in range(1, ub + 1):
            c.append(v)
            rec(c)
            c.pop()
    rec([])
    return out

def familias(R, x, tope=3000):
    if not R:
        yield []
        return
    chs = sorted(cadenas(R, x), reverse=True)
    cnt = [0]
    def rec(rem, start, fam):
        if cnt[0] >= tope:
            return
        if not any(rem):
            cnt[0] += 1
            yield list(fam)
            return
        # el primer nivel positivo debe ser el 1
        if rem[0] == 0:
            return
        for k in range(start, len(chs)):
            c = chs[k]
            if all(rem[t] >= c[t] for t in range(len(c))):
                # poda: tras restar, los niveles >= len(c) deben poder cubrirse
                new = list(rem)
                for t in range(len(c)):
                    new[t] -= c[t]
                ok = True
                for t in range(1, len(new)):
                    if new[t] > 0 and new[t - 1] == 0:
                        ok = False
                        break
                if not ok:
                    continue
                fam.append(c)
                yield from rec(new, k, fam)
                fam.pop()
    yield from rec(list(R), 0, [])

def probar_perfil(P, h, rng, tope, log, etiqueta):
    """Prueba sistemas sobre un perfil. Devuelve (sistemas validos, fallas)."""
    x = P['x']
    FO = list(familias(P['RO'], x, tope))
    FE = list(familias(P['RE'], x, tope))
    pares = [(a, b) for a in FO for b in FE]
    rng.shuffle(pares)
    val = fal = 0
    motivos = {}
    for odd, even in pares[:tope]:
        ok, m = chequear_B(P, odd, even)
        motivos[m] = motivos.get(m, 0) + 1
        if not ok:
            continue
        val += 1
        for rep in range(2):
            try:
                pisos = construir(P, odd, even, rng=rng, orden='azar')
            except ValueError as e:
                fal += 1
                log.write(json.dumps(dict(et=etiqueta, P=P, odd=odd, even=even, error=str(e))) + "\n")
                break
            v = ventanas_ok(pisos)
            r = verificar_pila(pisos, h) if v else (False, "ventanas")
            if not r[0]:
                fal += 1
                log.write(json.dumps(dict(et=etiqueta, P=P, odd=odd, even=even, error=r[1], pisos=pisos)) + "\n")
                break
    return val, fal, motivos

def geos_catalogo(rng, cant):
    cats = {k: catalogo(k) for k in (8, 9, 10)}
    out = []
    for _ in range(cant):
        k = rng.choice([7, 8, 9, 9, 10, 10])
        d = cats[10] if k == 10 else cats[9] if k == 9 else cats[8]
        sp = rng.choice(d[k])
        rect = completar_rectas(k, sp)
        out.append((list(range(k)), rect))
    return out

def geos_pg(rng, cant):
    out = []
    for _ in range(cant):
        q = rng.choice([3, 5, 5, 7])
        pts, rect = pg_rectas(q)
        m = rng.randint(6, min(len(pts), 14))
        sub = rng.sample(range(len(pts)), m)
        out.append((sub, restringir(rect, sub)))
    return out

def pesos(pts, rect, rng):
    """Elige L0 y pesos con unidades colineales (en L0 o en otra recta)."""
    L0 = rng.choice([L for L in rect])
    peso = {p: 2 for p in pts}
    modo = rng.random()
    if modo < 0.7:
        for p in L0:
            if rng.random() < 0.6:
                peso[p] = 1
    else:
        L1 = rng.choice(rect)
        for p in L1:
            if rng.random() < 0.6:
                peso[p] = 1
    return L0, peso

def main():
    modo, semilla, cant = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    t0 = time.time()
    log = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rv_P2_%s_%d.log' % (modo, semilla)), 'w')
    tot_val = tot_fal = perf = 0
    motivos = {}
    geos = geos_catalogo(rng, cant) if modo == 'catalogo' else geos_pg(rng, cant)
    for pts, rect in geos:
        if time.time() - t0 > 150:
            break
        L0, peso = pesos(pts, rect, rng)
        G = Geo(pts, rect, peso)
        L0i = frozenset(G.idx[p] for p in L0)
        K = G.masa(L0i)
        if (G.n - K) % 2 or K < 3 or G.n - K < 2:
            continue
        P = G.perfil(L0i)
        if not P['A_ok']:
            continue
        h = G.h()
        assert h == h_formula(G.n, [G.masa(L) for L in G.rectas])
        perf += 1
        v, f, m = probar_perfil(P, h, rng, 400, log, modo)
        tot_val += v
        tot_fal += f
        for k in m:
            motivos[k] = motivos.get(k, 0) + m[k]
    import rv_nucleo
    res = dict(rasgos=rv_nucleo.RASGOS, modo=modo, semilla=semilla, perfiles=perf, sistemas_validos=tot_val, fallas=tot_fal,
               motivos=motivos, seg=round(time.time() - t0))
    log.write(json.dumps(res) + "\n")
    print(res)

if __name__ == '__main__':
    main()
