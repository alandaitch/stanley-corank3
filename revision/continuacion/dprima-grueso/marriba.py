# Tarea 6: Conjeturas M-arriba y G0.
# Modo "azar": espacios de 10 a 14 puntos (PG(2,q) y abstractos), pesos {1,2}, b'<0.
# Modo "cat": muestra de perfiles propios del catálogo (perfiles_rev.json).
# Buscador: programa entero propio. Cada pila se verifica contra h (geometría o perfil).
import sys, json, random, time
from geo import Esp, pg2, restringir, espacio_azar, h_dual, datos
from pve import buscar_milp, ideal, verificar

def patron_Ma(H, sigma):
    g = H // 2 if (H % 2 == 1 or sigma == 0) else H // 2 - 1
    return tuple([1] * (H - 2 * g) + [2] * g)

def h_perfil(n, K, sec):
    # h desde un representante simple: Lema 7.1 dice que h depende sólo de (n, K, masas >= 3).
    # Usamos la fórmula de numeradores: (1-y)^3 H = 1 - sum_L y^(n-w) + O(y^(n-2)).
    d = n - 3; num = [0] * (n + 1); num[0] = 1
    for w in [K] + list(sec): num[n - w] -= 1
    out = [];
    for i in range(d + 1):  # coeficientes de num/(1-y)^3 hasta grado d
        out.append(sum(num[j] * (i - j + 2) * (i - j + 1) // 2 for j in range(i + 1)))
    return out

modo, seed, N, tl = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
st = {}
if modo == "cat":
    P = json.load(open("perfiles_rev.json")); rng.shuffle(P)
    casos = [("cat", o["n"], o["K"], o["sec"], o["sigma"], None) for o in P[:N]]
    # G0: añadimos perfiles con H par y sigma=0
    g0 = [o for o in P if (o["n"] - o["K"]) % 2 == 0 and o["sigma"] == 0][:N]
    casos += [("catG0", o["n"], o["K"], o["sec"], o["sigma"], None) for o in g0]
    it = iter(casos)
    def siguiente():
        return next(it, None)
else:
    pgs = {q: pg2(q) for q in (3, 4, 5, 7, 8, 9)}
    vistos = set()
    def siguiente():
        while True:
            m = rng.randint(10, 14)
            if rng.random() < 0.5:
                q = rng.choice([3, 4, 5, 5, 7, 8, 9]); F, pts, idx, lines = pgs[q]
                if len(pts) < m: continue
                sub = rng.sample(range(len(pts)), m); B = restringir(sub, lines); fu = "pg%d" % q
            else:
                B = espacio_azar(m, rng, p3=rng.random(), p4=rng.choice([0, 0.1, 0.3])); fu = "abs"
            pr = rng.choice([0.5, 0.7, 0.85])
            w = [2 if rng.random() < pr else 1 for _ in range(m)]
            try: E = Esp(m, B, w)
            except AssertionError: continue
            D = datos(E)
            if D["bp"] >= 0 or E.n > 28: continue
            key = (D["n"], D["K"], tuple(D["sec"]), D["sigma"])
            if key in vistos and rng.random() < 0.9: continue
            vistos.add(key)
            return (fu, D["n"], D["K"], D["sec"], D["sigma"], E)
c = 0
while c < N if modo != "cat" else True:
    x = siguiente()
    if x is None: break
    fu, n, K, sec, sg, E = x; H = n - K
    p = (2,) * (H // 2) if fu == "catG0" else patron_Ma(H, sg)
    t0 = time.time()
    r, pis = buscar_milp(n, K, sec, p, tl=tl)
    h = h_dual(E) if E is not None else h_perfil(n, K, sec)
    v = verificar(ideal(n, pis), h)[1] if pis else None
    G0 = (H % 2 == 0 and sg == 0)
    o = {"fuente": fu, "n": n, "K": K, "sec": sec, "sigma": sg, "G0": G0, "patron": "".join(map(str, p)),
         "res": r, "verif": v, "seg": round(time.time() - t0, 1)}
    if E is not None:
        o["bloques"] = sorted(sorted(L) for L in E.lines if len(L) >= 3); o["w"] = E.w
    print(json.dumps(o), flush=True)
    k = (fu.startswith("cat") and fu or "azar", G0, r, v); st[str(k)] = st.get(str(k), 0) + 1; c += 1
print(json.dumps({"resumen": st}), flush=True)
