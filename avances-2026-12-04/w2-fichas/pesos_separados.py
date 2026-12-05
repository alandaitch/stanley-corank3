# Control del Teorema SEP (pesos separados). Vale para cualquier matroide simple de rango 3; no pide posicion general.
# Orden p_1, ..., p_n con a(p_2) >= a(p_3) >= ...  Hipotesis: para cada etapa s no final y cada recta por p_s que no pasa por p_{s+1},
# el peso de sus puntos entre p_{s+2}, ..., p_n es a lo sumo a(p_{s+1}) + 1.
# Pila: en cada etapa la clase que muere (la de p_{s+1}) va ultima; excepcion: si el resto de la clase que murio antes pesa mas, va ultimo ese resto.
# Geometrias: subconjuntos al azar de PG(2,3) (tienen rectas de 3 y 4 puntos). Verificador: el de otra IA (Lema 4 y, si la masa es chica, Gamma completo).
# Uso: python3 pesos_separados.py SEMILLA CANTIDAD [negativo]
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import check_1axis, full_check_1axis

def pg23():
    pts = []
    for v in itertools.product(range(3), repeat=3):
        if any(v) and next(x for x in v if x) == 1: pts.append(v)
    def norm(v):
        f = next(x for x in v if x); return tuple((x * f) % 3 for x in v)       # en F_3, 1/f = f
    lines = set()
    for p, q in itertools.combinations(pts, 2):
        l = {p, q}
        for c1, c2 in ((1, 1), (1, 2)):
            l.add(norm(tuple((c1 * x + c2 * y) % 3 for x, y in zip(p, q))))
        lines.add(frozenset(l))
    assert len(pts) == 13 and len(lines) == 13
    return pts, lines

class Sub:
    def __init__(self, nombres, lines):
        self.points = list(nombres); S = set(nombres)
        self.lines = [frozenset(l & S) for l in lines if len(l & S) >= 2]
        self.lines = list(set(self.lines))
    def classes(self, Q, j):
        Q = set(Q); return [frozenset((l & Q) - {j}) for l in self.lines if j in l and (l & Q) - {j}]
    def rank3(self, Q):
        Q = set(Q); return len(Q) >= 3 and not any(Q <= l for l in self.lines)

def pila_sep(g, a, orden):
    """Devuelve (etapas, hipotesis_ok)."""
    Q = set(g.points); etapas = []; hip = True; resto_prev = None
    for s, p in enumerate(orden):
        if not g.rank3(Q): break
        cl = g.classes(Q, p); final = not g.rank3(Q - {p})
        if final:
            ult = [c for c in cl if resto_prev and c == resto_prev]
            pi = [c for c in cl if c not in ult] + ult
            etapas.append((p, pi)); break
        sig = orden[s + 1]; D = [c for c in cl if sig in c][0]
        for c in cl:
            if c is not D and sum(a[x] for x in c) > a[sig] + 1: hip = False
        ult = D
        if resto_prev is not None and resto_prev in cl and resto_prev != D and sum(a[x] for x in resto_prev) > sum(a[x] for x in D): ult = resto_prev
        etapas.append((p, [c for c in cl if c != ult] + [ult]))
        resto_prev = frozenset(D - {sig}) if len(D) > 1 else None
        Q.discard(p)
    return etapas, hip

if __name__ == "__main__":
    seed, cnt = int(sys.argv[1]), int(sys.argv[2]); neg = len(sys.argv) > 3
    rng = random.Random(seed); pts, lines = pg23(); nombres = {p: "p%d" % i for i, p in enumerate(pts)}
    L2 = [frozenset(nombres[p] for p in l) for l in lines]
    hechas = ok1 = okG = chkG = fallan = sin_hip = 0; tam = {}
    while hechas < cnt:
        n = rng.randint(5, 9); S = rng.sample(list(nombres.values()), n); g = Sub(S, L2)
        if not g.rank3(S): continue
        orden = S[:]; rng.shuffle(orden)
        # pesos: de atras hacia adelante, cumpliendo la hipotesis con holgura 0, 1 o 2 (o violandola en el control negativo)
        a = {}
        a[orden[-1]] = rng.randint(1, 3)
        for s in range(n - 2, -1, -1):
            p = orden[s]; sig = orden[s + 1] if s + 1 < n else None
            # peso de p_{s+1} ya puesto; aca fijamos a(p_s) >= a(p_{s+1}) y miramos la hipotesis de la etapa s-1 al fijar a(p_s)
            vivos = set(orden[s + 1:])
            if s >= 1:
                prev = orden[s - 1]
                nec = 0
                for l in g.lines:
                    if prev in l and p not in l: nec = max(nec, sum(a[x] for x in l & vivos) - 1)
                base = max(nec, a[orden[s + 1]])
                a[p] = max(1, base - rng.randint(1, 3)) if (neg and rng.random() < 0.5) else base + rng.randint(0, 2)
                if neg: a[p] = max(a[p], 1)
            else:
                a[p] = rng.randint(1, 6)
        if neg:
            orden = [orden[0]] + sorted(orden[1:], key=lambda x: -a[x])
        etapas, hip = pila_sep(g, a, orden)
        hechas += 1; tam[n] = tam.get(n, 0) + 1
        if not hip:
            sin_hip += 1
            if not neg: print("ERROR del generador: hipotesis no vale", flush=True)
            ok, msg = check_1axis(g, a, etapas)
            if not ok: fallan += 1
            continue
        ok, msg = check_1axis(g, a, etapas)
        if not ok: print("FALLA con hipotesis valida:", orden, a, msg, flush=True); fallan += 1; continue
        ok1 += 1
        if sum(a.values()) <= 100:
            chkG += 1; ok, msg = full_check_1axis(g, a, etapas)
            if ok: okG += 1
            else: print("Gamma MALO:", orden, a, msg, flush=True)
    if neg: print("control negativo SEP: %d instancias; hipotesis violada en %d; de esas, la regla falla en %d" % (cnt, sin_hip, fallan))
    else: print("Teorema SEP: %d instancias (subconjuntos de PG(2,3), tamanos %s); Lema 4 vale en %d; Gamma completo chequeado %d, correcto %d; fallas %d" % (cnt, dict(sorted(tam.items())), ok1, chkG, okG, fallan))
