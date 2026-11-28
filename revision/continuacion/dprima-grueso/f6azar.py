# Tarea 4: F6 al azar dentro y fuera de (C).
# Fuente "abs": espacios lineales abstractos con la forma de F6. Fuente "ag": subconjuntos de AG(2,q) más direcciones.
# Para cada caso: hipótesis, voraz propio, verificación contra h. Si (C) falla y el voraz falla,
# buscamos una PVE toda gruesa con el programa entero propio.
import sys, json, random, itertools
from geo import Esp, pg2, restringir, h_dual, datos
from f6rev import hipotesis, construir, candidatos_L0
from pve import ideal, verificar, buscar_milp

def abstracto(rng, u0, a0, x, pesos):
    U = list(range(u0)); P = list(range(u0, u0 + a0)); X = list(range(u0 + a0, u0 + a0 + x))
    m = u0 + a0 + x; L0 = U + P
    cub = {tuple(sorted(e)) for e in itertools.combinations(L0, 2)}; B = [L0]
    for _ in range(40 * m):
        tipo = rng.choices(["u", "p", "y"], weights=pesos)[0]
        if tipo == "u" and U: S = [rng.choice(U)] + rng.sample(X, 2)
        elif tipo == "p" and P: S = [rng.choice(P)] + rng.sample(X, 2)
        elif tipo == "y" and x >= 3: S = rng.sample(X, 3)
        else: continue
        pr = {tuple(sorted(e)) for e in itertools.combinations(S, 2)}
        if pr & cub: continue
        cub |= pr; B.append(S)
    w = [1] * u0 + [2] * (a0 + x)
    E = Esp(m, B, w)
    return E, frozenset(L0)

def ag(rng, pgs):
    q = rng.choice(list(pgs)); F, pts, idx, lines = pgs[q]
    af = [i for i, p in enumerate(pts) if p[0] == F.one]; inf = [i for i, p in enumerate(pts) if p[0] == 0]
    X = rng.sample(af, rng.randint(3, min(len(af), q + 3)))
    D = rng.sample(inf, rng.randint(2, len(inf)))
    u0 = rng.randint(1, len(D)); U = set(rng.sample(D, u0))
    sub = X + D
    try:
        E = Esp(len(sub), restringir(sub, lines), [1 if g in U else 2 for g in sub])
    except AssertionError:
        return None, None
    L0 = frozenset(range(len(X), len(sub)))
    if L0 not in E.lines: return None, None
    return E, L0

seed, N, fuente = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
pgs = {q: pg2(q) for q in (5, 7, 8, 9)} if fuente == "ag" else None
st = {}; hechos = 0; intentos = 0
while hechos < N and intentos < 200 * N:
    intentos += 1
    if fuente == "ag":
        E, L0 = ag(rng, pgs)
    else:
        a0 = rng.choice([0, 1, 1, 2, 3]) if fuente == "abs" else rng.choice([0, 1])
        u0 = rng.randint(1 if a0 >= 1 else 2, 5); x = rng.randint(3, 9)
        pesos = [3, 2, 2] if fuente == "abs" else [4, 1, 4]
        try: E, L0 = abstracto(rng, u0, a0, x, pesos)
        except AssertionError: continue
    if E is None or not hipotesis(E, L0, exigir_C=False): continue
    if fuente == "sinC" and hipotesis(E, L0): continue
    if E.n > 40: continue
    conC = hipotesis(E, L0)
    pis, why = construir(E, L0)
    r = {"n": E.n, "K": E.wl(L0), "u0": sum(1 for p in L0 if E.w[p] == 1), "x": E.m - len(L0), "C": conC, "voraz": why}
    h = h_dual(E)
    if pis: r["verif"] = verificar(ideal(E.n, pis), h)[1]
    elif fuente == "sinC" or not conC:
        D = datos(E, L0); sec = sorted((E.wl(L) for L in E.lines if L != L0 and E.wl(L) >= 3), reverse=True)
        H = E.n - E.wl(L0)
        a, pp = buscar_milp(E.n, E.wl(L0), sec, (2,) * (H // 2), tl=120)
        r["milp_gruesa"] = a
        if pp: r["verif_milp"] = verificar(ideal(E.n, pp), h)[1]
        r["bloques"] = sorted(sorted(L) for L in E.lines if len(L) >= 3); r["w"] = E.w
    key = (r["C"], r["voraz"], r.get("verif"), r.get("milp_gruesa"), r.get("verif_milp"))
    st[str(key)] = st.get(str(key), 0) + 1; hechos += 1
    if not (r["C"] and r.get("verif") == "ok"):
        print(json.dumps(r), flush=True)
print(json.dumps({"fuente": fuente, "casos": hechos, "resumen": st}), flush=True)
