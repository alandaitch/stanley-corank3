# Pilas de recta fija (omega-pilas): pilas (P1) de 1 eje donde los puntos de L guardan el mismo orden omega en todas las etapas.
# En la etapa s, la ficha r_t va pegada al punto pos(s,t) de L. Una recta de R sin punto en L lleva un lugar virtual de peso 0.
# El control es el Lema 4 exacto entre etapas seguidas. No es la condicion (F): (F) solo compara cortes en el mismo lugar.
# Busqueda: orden sigma = (r_1; resto decreciente) y busqueda local sobre omega. Cada pila hallada pasa check_1axis (otra IA).
# Uso:
#   python3 recta_fija.py pendientes            -> las 21 instancias de pendientes_cwr.jsonl
#   python3 recta_fija.py caza                  -> las instancias que caza_gp.log dejo sin decidir
#   python3 recta_fija.py azar SEMILLA CANT K MAXR MAXL [ITER]   -> regimen "L liviano", configuraciones generales
import random, sys, os, itertools, json, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import check_1axis, full_check_1axis

def tablas(g, a, sigma):
    """Por etapa: lista de (lugar, peso, clase). El lugar es el punto de L de la clase, o ('v', par) si la recta no tiene punto en L."""
    setR = set(g.R); Q = set(g.points); out = []
    for c in sigma:
        fila = []
        for cl in g.classes(Q, c):
            lp = cl - setR
            if lp:
                (u,) = tuple(lp); lugar = u
            else:
                (t,) = tuple(cl); lugar = ("v",) + tuple(sorted((c, t)))
            fila.append((lugar, sum(a[x] for x in cl), cl))
        out.append(fila); Q.discard(c)
    return out

def lugares(tb):
    vistos = []
    for fila in tb:
        for lugar, _, _ in fila:
            if lugar not in vistos: vistos.append(lugar)
    return vistos

def fallas(tb, a, sigma, rango):
    """Cantidad de cortes de la etapa s+1 sin corte de la etapa s en [l', l' + delta], sumada sobre s."""
    cortes = []
    for fila in tb:
        ws = [w for _, w, _ in sorted(fila, key=lambda x: rango[x[0]])]
        cortes.append(list(itertools.accumulate(ws))[:-1])
    f = 0
    for s in range(len(tb) - 1):
        d = a[sigma[s + 1]]; C = cortes[s]; i = 0
        for lp in cortes[s + 1]:
            while i < len(C) and C[i] < lp: i += 1
            if i >= len(C) or C[i] > lp + d: f += 1
    return f

def buscar_omega(g, a, iteraciones=6000, rng=None, sigmas=None):
    """Devuelve (sigma, omega, etapas) o None."""
    rng = rng or random.Random(0)
    if sigmas is None:
        sigmas = [[r1] + sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], r)) for r1 in g.R]
    for sigma in sigmas:
        tb = tablas(g, a, sigma); items = lugares(tb)
        for intento in range(3):
            om = items[:]; rng.shuffle(om)
            rango = {x: i for i, x in enumerate(om)}; f = fallas(tb, a, sigma, rango)
            for it in range(iteraciones):
                if f == 0: break
                i = rng.randrange(len(om)); j = rng.randrange(len(om))
                if i == j: continue
                x = om.pop(i); om.insert(j, x)
                rango = {y: n for n, y in enumerate(om)}; f2 = fallas(tb, a, sigma, rango)
                if f2 <= f or rng.random() < 0.02: f = f2
                else:
                    om.pop(j); om.insert(i, x)
            if f == 0:
                rango = {y: n for n, y in enumerate(om)}
                etapas = [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(sigma, tb)]
                return sigma, om, etapas
    return None

def instancia(d):
    if "posiciones" in d:
        g = GeoGen(d["k"], [[tuple(p) for p in gr] for gr in d["posiciones"]], d["libres"]); a = dict(d["pesos"])
    else:
        g = GeoGen(d["k"], [[tuple(p) for p in gr] for gr in d["pos"]], d["nl"])
        a = {r: w for r, w in zip(g.R, d["wR"])}; a.update({u: w for u, w in zip(g.L, d["wL"])})
    return g, a

def controlar(g, a, r):
    ok, msg = check_1axis(g, a, r[2])
    if ok and sum(a.values()) <= 110: ok, msg = full_check_1axis(g, a, r[2])
    return ok, msg

if __name__ == "__main__":
    modo = sys.argv[1]; rng = random.Random(1); t0 = time.time()
    if modo in ("pendientes", "caza"):
        datos = []
        if modo == "pendientes":
            datos = [json.loads(l) for l in open(os.path.join(AQUI, "pendientes_cwr.jsonl")) if l.strip()]
        else:
            vistos = set()
            for l in open(os.path.join(AQUI, "caza_gp.log")):
                if '{"k"' in l and "tope" in l:
                    js = l[l.index('{"k"'):].strip()
                    if js not in vistos: vistos.add(js); datos.append(json.loads(js))
        con = sin = malos = 0
        for d in datos:
            g, a = instancia(d); r = buscar_omega(g, a, iteraciones=int(sys.argv[2]) if len(sys.argv) > 2 else 20000, rng=rng)
            if r is None: sin += 1; print("SIN omega-pila hallada:", json.dumps(d)[:260], flush=True); continue
            ok, msg = controlar(g, a, r)
            if ok: con += 1; print("omega-pila: sigma %s omega %s" % (r[0], [x if isinstance(x, str) else "v%s%s" % (x[1][1:], x[2][1:]) for x in r[1]]), flush=True)
            else: malos += 1; print("PILA MALA", msg, flush=True)
        print("%s: %d instancias; con omega-pila %d; sin hallar %d; malas %d  (%.0f s)" % (modo, len(datos), con, sin, malos, time.time() - t0), flush=True)
    else:
        seed, cnt, k, maxr, maxl = map(int, sys.argv[2:7]); it = int(sys.argv[7]) if len(sys.argv) > 7 else 6000
        rng = random.Random(seed); con = sin = malos = hechas = 0; ej = []
        while hechas < cnt:
            pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
            if len(g.L) < 3: continue
            a = {r: rng.randint(maxl, maxr) for r in g.R}
            for u in g.L: a[u] = rng.randint(1, maxl)
            hechas += 1
            r = buscar_omega(g, a, iteraciones=it, rng=rng)
            if r is None:
                sin += 1
                if len(ej) < 6: ej.append({"k": k, "posiciones": pos, "libres": len([u for u in g.L if u.startswith("f")]), "pesos": a})
                continue
            ok, msg = controlar(g, a, r)
            if ok: con += 1
            else: malos += 1; print("PILA MALA", pos, a, msg, flush=True)
        print("omega-pilas, k = %d, R en %d..%d, L en 1..%d: %d instancias; con omega-pila %d; sin hallar %d; malas %d  (%.0f s)" % (k, maxl, maxr, maxl, cnt, con, sin, malos, time.time() - t0), flush=True)
        for e in ej: print("   sin hallar:", json.dumps(e), flush=True)
