# Sondeo de la Conjetura GP en configuraciones generales: R = k puntos en posicion general, fusiones al azar
# (2 o 3 rectas por punto de L), posiciones ausentes (fantasmas) y puntos libres.
# Para cada instancia: certificado CW; si no hay, Teorema RP; si no, busqueda exhaustiva de pila (P1) con tope.
# Usa el buscador de CW de cadenas_w.py y el verificador y el buscador de pilas de otra IA, con una geometria propia.
# Uso: python3 sondeo_general.py SEMILLA CANTIDAD K MAXR MAXL [TOPE_SEG]
import random, sys, os, itertools, time, signal
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import cadenas_w as CW
from gp5_4_ag_lib import full_check_3axis
from gp5_4_ag_buscar import search

class GeoGen:
    """Espacio lineal N = L ∪ R con R en posicion general. posiciones: lista de listas de pares de R (rectas por ese punto de L)."""
    def __init__(self, k, posiciones, nlibres):
        self.R = ["r%d" % i for i in range(k)]
        self.L = ["u%d" % i for i in range(len(posiciones))] + ["f%d" % i for i in range(nlibres)]
        self.points = self.R + self.L
        lines = [frozenset(self.L)] if len(self.L) >= 2 else []
        cub = set()
        for i, pares in enumerate(posiciones):
            for (x, y) in pares:
                lines.append(frozenset(("r%d" % x, "r%d" % y, "u%d" % i))); cub.add((x, y))
        for b in list(lines):
            for p, q in itertools.combinations(sorted(b), 2): cub.add((p, q))
        cubiertos = set()
        for b in lines:
            for p, q in itertools.combinations(sorted(b), 2): cubiertos.add((p, q))
        for p, q in itertools.combinations(sorted(self.points), 2):
            if (p, q) not in cubiertos: lines.append(frozenset((p, q)))
        for l1, l2 in itertools.combinations(lines, 2): assert len(l1 & l2) <= 1
        self.lines = lines
    def classes(self, Q, j):
        Q = set(Q); out = []
        for l in self.lines:
            if j in l:
                c = frozenset((l & Q) - {j})
                if c: out.append(c)
        return out
    def rank3(self, Q):
        Q = set(Q)
        return len(Q) >= 3 and not any(Q <= l for l in self.lines)

def config_al_azar(rng, k):
    pares = list(itertools.combinations(range(k), 2)); rng.shuffle(pares)
    posiciones = []; usados = set()
    for pr in pares:
        if pr in usados: continue
        grupo = [pr]; usados.add(pr)
        if rng.random() < 0.45:                       # intentar una fusion de 2 o 3 rectas
            tam = rng.choice([2, 2, 3])
            for q in pares:
                if len(grupo) >= tam: break
                if q in usados: continue
                if all(not (set(q) & set(g)) for g in grupo): grupo.append(q); usados.add(q)
        if len(grupo) == 1 and rng.random() < 0.25: continue        # recta sin punto en L (fantasma)
        posiciones.append(grupo)
    return posiciones

class Tope(Exception): pass
def _al(sig, frm): raise Tope()

if __name__ == "__main__":
    signal.signal(signal.SIGALRM, _al)
    seed, cnt, k, maxr, maxl = map(int, sys.argv[1:6]); tope = int(sys.argv[6]) if len(sys.argv) > 6 else 5
    rng = random.Random(seed)
    res = {"CW": 0, "RP": 0, "P1": 0, "sin_P1": 0, "tope": 0}; chk = malos = 0; ej = []; t0 = time.time(); hechas = 0
    while hechas < cnt:
        pos = config_al_azar(rng, k)
        g = GeoGen(k, pos, rng.randint(0, 2))
        if len(g.L) < 3: continue
        a = {r: rng.randint(1, maxr) for r in g.R}
        nesp = rng.randint(3, min(7, len(g.L)))
        esp = rng.sample(g.L, nesp)
        for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
        hechas += 1
        aR = sum(a[r] for r in g.R); mx = max(a[r] for r in g.R)
        c = CW.certificado_cw(g, a)
        if c is not None:
            res["CW"] += 1
            if sum(a.values()) <= 56:
                ok, msg = full_check_3axis(g, a, CW.etapas(g, a, c)); chk += 1
                if not ok: malos += 1; print("CERTIFICADO MALO", pos, a, msg, flush=True)
            continue
        libres = [u for u in g.L if u[0] == "f"]
        if sum(1 for u in g.L if u not in libres and a[u] < aR - mx) <= 1: res["RP"] += 1; continue
        try:
            signal.alarm(tope); r = search(g, a); signal.alarm(0)
            key = "P1" if r else "sin_P1"
            if not r and len(ej) < 6: ej.append((pos, a))
        except Tope: key = "tope"
        res[key] += 1
    print("sondeo general k = %d (R en 1..%d, pesados de L en 2..%d, tope %d s): %s; Gamma chequeados %d, malos %d  (%.0f s)" % (k, maxr, maxl, tope, res, chk, malos, time.time() - t0), flush=True)
    for e in ej: print("   SIN CW, sin RP y sin pila (P1):", e)
