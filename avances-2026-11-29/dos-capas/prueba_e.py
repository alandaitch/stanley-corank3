# Enunciado (E) de la sección 14.3: una sola unidad, en la recta terminal de masa máxima.
# La cadena impar toma la fila unitaria de la unidad y, para cada etiqueta, las dos filas unitarias de esa longitud.
# Después corre el proceso par de `MA` (bicolor.Proceso) sobre el tablero perforado y arma la pila con arena.pila_arena.
# Compara con la estrategia OE de `MA`. Cada pila se verifica contra h. Escribe prueba_e_<semilla>.log.
# Uso: python3 prueba_e.py semilla cantidad | python3 prueba_e.py red q
import sys, os, json, random
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(os.path.dirname(AQUI))
MA = os.path.join(BASE, "avances-2026-11-28", "m-arriba")
for d in ("pesos-uno-y-dos", "dprima-grueso", "m-arriba"):
    sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", d))
sys.path.insert(0, BASE)
os.chdir(MA)
from nucleo import pg_lines, geo_pg_subset, check_ideal, stack_ideal, target_h
from haz import anidan
from arena import pila_arena
from bicolor import Proceso, pila_bicolor

def pista_justa(G, L0):
    X = [p for p in G.pts if p not in L0]; x = len(X); K = G.wl(L0)
    sec = [L for L in G.lines if L != L0]
    imp = [L for L in sec if any(G.w[p] == 1 for p in L)]
    par = [L for L in sec if not any(G.w[p] == 1 for p in L)]
    free = sorted([x] * K + [l for l in range(1, x) for _ in range(2)])
    PO = Proceso([len(L) - 1 for L in imp], True, x)
    pista = [v for v in PO.nu[1:] if v > 0]
    free.remove(x)
    for l in pista:
        if free.count(l) < 2 or l >= x: return None, "la pista no cabe justa"
        free.remove(l); free.remove(l)
    PE = Proceso([len(L) - 1 for L in par], False, x)
    datos = {"x": x, "K": K, "JO": PO.J, "JE": PE.J, "E1": sum(1 for L in par if len(L) >= 2)}
    while PE.activo():
        r = PE.ronda(free)
        if r is not None: return None, "par: " + r
    if any(PE.nu[1:]): return None, "par: demanda sin pagar"
    co = [pista] if pista else []; ce = PE.cadenas; cadenas = co + ce
    marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    pisos, why = pila_arena(G.n, K, x, cadenas, marca, len(imp), len(par))
    if pisos is None: return None, "arena: " + str(why)
    for a, b in zip(pisos, pisos[1:]):
        if not anidan(a[1], b[1], 2): return None, "no anida"
    if not check_ideal(stack_ideal(pisos), target_h(G))[0]: return None, "verificador"
    return pisos, "ok"

def instancia_azar(rng):
    q = rng.choice([3, 5, 5, 7, 7])
    pts, lines = pg_lines(q); inf = list(range(q * q, q * q + q + 1))
    a0 = rng.randint(2, q); S0 = rng.sample(inf, a0 + 1); u = S0[0]
    x = rng.randint(2, min(q * q, 34)); X = rng.sample(range(q * q), x)
    return q, S0, u, X

def instancia_red(q):
    # AG(2,q) menos la recta a = 0; su dirección es la unidad. Es el testigo (F3) de `MA`.
    inf = list(range(q * q, q * q + q + 1)); u = q * q + q
    X = [a * q + b for a in range(1, q) for b in range(q)]
    return q, inf, u, X

def correr(q, S0, u, X):
    sub = sorted(set(S0) | set(X)); w = {p: (1 if p == u else 2) for p in sub}
    G = geo_pg_subset(q, sub).reweight(w)
    L0 = next(L for L in G.lines if set(S0) <= set(L))
    K = G.wl(L0)
    if any(G.wl(L) > K for L in G.lines): return None
    r = {"q": q, "n": G.n, "K": K, "x": len(X)}
    pisos, why = pista_justa(G, L0); r["pista_justa"] = why
    try:
        pisos2, why2 = pila_bicolor(G, L0, "OE")
        if pisos2 is not None and not check_ideal(stack_ideal(pisos2), target_h(G))[0]: why2 = "verificador"
    except Exception as e: why2 = repr(e)[:60]
    r["OE"] = why2
    return r

if __name__ == "__main__":
    if sys.argv[1] == "red":   # un solo testigo (F3): python3 prueba_e.py red q
        r = correr(*instancia_red(int(sys.argv[2])))
        print(json.dumps(r)); print(json.dumps(r), file=open(os.path.join(AQUI, "prueba_e_red%s.log" % sys.argv[2]), "w"))
        sys.exit(0)
    semilla, cant = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(semilla)
    out = open(os.path.join(AQUI, "prueba_e_%d.log" % semilla), "w"); C = Counter()
    casos = [instancia_red(q) for q in (3, 5, 7)]
    hechos = 0
    while hechos < cant:
        r = correr(*(casos.pop() if casos else instancia_azar(rng)))
        if r is None: continue
        hechos += 1
        C["pista justa: " + ("ok" if r["pista_justa"] == "ok" else "falla")] += 1
        C["OE: " + ("ok" if r["OE"] == "ok" else "falla")] += 1
        if r["pista_justa"] != "ok" or r["OE"] != "ok": print(json.dumps(r), file=out, flush=True)
    print(json.dumps(C, sort_keys=True), file=out); print(json.dumps(C, sort_keys=True))
