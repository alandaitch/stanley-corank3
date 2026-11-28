"""Ataque al Teorema B con espacios lineales reales.

Corre algo_d (virtual_d.py) y una version propia instrumentada de D original.
La version propia comprueba en cada salida de un par (j, i) con resto positivo
que valga la garantia por diferencias (c < c_0) o la de bloque (f_i = k siempre).
Uso: python3 ataque.py [semilla] [repeticiones]
"""
import os
import random
import sys
from bisect import bisect_left
from itertools import combinations

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, RAIZ)
from virtual_d import algo_d  # noqa: E402


# ---------- D original propio, con instrumentacion ----------
GAR = {}  # (diferencias vale, bloque vale) -> cantidad de pares salientes
def d_instr(K, k, big):
    """Devuelve (cadenas o None, violaciones de las garantias, datos)."""
    ms = [m - 1 for m in big if m >= 3]
    if not ms:
        return [], [], {}
    J = max(ms) - 1
    beta = [sum(1 for m in ms if m >= i + 1) for i in range(J + 2)]
    R = [0] + [sum(max(0, m - i) for m in ms) for i in range(1, J + 1)]
    nu = R[:]
    free = sorted(list(range(1, k)) + [k] * K)
    p = J
    c = [0] * (J + 2)          # rondas regulares con f_i < k
    blo = [True] * (J + 2)     # f_i = k en todas las rondas hasta ahora
    chains, viol = [], []
    rnd = 0
    while p >= 1:
        rnd += 1
        f = free[::-1]
        if len(f) <= p:
            return None, viol, {"motivo": "sin f_p", "ronda": rnd}
        for i in range(1, p + 1):
            if f[i] < k:
                blo[i] = False
        q = 0
        while q < p and nu[q + 1] >= f[q + 1]:
            q += 1
        # control de garantias para pares que salen
        for i in range(max(q + 2, 2), p + 1):
            if nu[i] > 0:
                Bv = beta[i]
                c0 = Bv - J + i
                GAR[(c[i] < c0, blo[i])] = GAR.get((c[i] < c0, blo[i]), 0) + 1
                if not (c[i] < c0 or blo[i]):
                    viol.append((rnd, i - 1, i, c[i], c0))
        chain = []
        for i in range(1, q + 1):
            chain.append(f[i])
            nu[i] -= f[i]
            if f[i] < k:
                c[i] += 1
        if q >= 1:
            del free[len(free) - (q + 1):]
        last = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if last is not None and not (rho < last or rho == last == 0):
                return None, viol, {"motivo": "restos", "ronda": rnd}
            last = rho
            if rho == 0:
                continue
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, rho)
                if pos == len(free):
                    return None, viol, {"motivo": "sin fila", "ronda": rnd}
                del free[pos]
            chain.append(rho)
            nu[i] = 0
        if chain:
            chains.append(chain)
        p = q
    return chains, viol, {"J": J}


# ---------- geometria ----------
def pg(q):
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    lines = pts[:]  # dualidad: mismas coordenadas
    idx = {}
    inc = []
    for L in lines:
        inc.append(frozenset(a for a, P in enumerate(pts)
                             if (P[0] * L[0] + P[1] * L[1] + P[2] * L[2]) % q == 0))
    return pts, inc


def datos(S, lineas):
    """S: conjunto de puntos. lineas: rectas del plano ambiente (conjuntos).
    Devuelve (K, k, big) del espacio inducido, o None si es colineal."""
    S = set(S)
    tam = [len(L & S) for L in lineas]
    tam = [t for t in tam if t >= 2]
    n = len(S)
    if not tam or max(tam) == n:
        return None
    tam.sort(reverse=True)
    K = tam[0]
    return K, n - K, [t for t in tam[1:] if t >= 3]


def abstracto(n, sizes, rng):
    """Espacio lineal abstracto: rectas dadas por tamanos, colocadas al azar."""
    cub = set()
    rect = []
    pts = list(range(n))
    for s in sizes:
        for _ in range(200):
            L = rng.sample(pts, s)
            pares = [(min(a, b), max(a, b)) for a, b in combinations(L, 2)]
            if not any(pr in cub for pr in pares):
                cub.update(pares)
                rect.append(s)
                break
    return rect


def correr(nombre, K, k, big, res):
    a = algo_d(K, k, big)
    b, viol, info = d_instr(K, k, big)
    res["casos"] += 1
    if a is None:
        res["none"].append((nombre, K, k, sorted(big, reverse=True)[:12]))
    if (a is None) != (b is None) or (a is not None and a != b):
        res["discrepa"].append((nombre, K, k))
    if viol:
        res["viol"].append((nombre, K, k, viol[:3]))
    if big:
        J = max(big) - 2
        res["maxJ"] = max(res["maxJ"], J)
        res["Jgrande"] += (J * J > k)
        res["Jmax_ratio"] = max(res["Jmax_ratio"], J / max(1, k) ** 0.5)
    res["maxn"] = max(res["maxn"], K + k)


def main():
    semilla = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rep = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    rng = random.Random(semilla)
    res = {"casos": 0, "none": [], "discrepa": [], "viol": [], "maxJ": 0,
           "Jgrande": 0, "Jmax_ratio": 0.0, "maxn": 0}
    fam = {}

    def reg(f, K_k_big):
        if K_k_big is None:
            return
        fam[f] = fam.get(f, 0) + 1
        correr(f, *K_k_big, res)

    for q in (2, 3, 5, 7, 11, 13):
        pts, L = pg(q)
        N = len(pts)
        todos = set(range(N))
        reg("PG(2,%d)" % q, datos(todos, L))
        # plano afin y planos con puntos borrados
        afin = todos - L[-1]
        reg("AG(2,%d)" % q, datos(afin, L))
        for _ in range(rep):
            t = rng.randint(1, N - 3)
            reg("PG borrado", datos(set(rng.sample(sorted(todos), N - t)), L))
            t = rng.randint(1, len(afin) - 3)
            reg("AG borrado", datos(set(rng.sample(sorted(afin), len(afin) - t)), L))
        # uniones de s rectas en posicion general (sin tres concurrentes)
        for s in range(2, q + 3):
            for _ in range(max(1, rep // 3)):
                orden = list(range(N))
                rng.shuffle(orden)
                elig = []
                for l in orden:
                    if len(elig) == s:
                        break
                    ok = True
                    for a, b in combinations(elig, 2):
                        if len(L[a] & L[b] & L[l]) > 0:
                            ok = False
                            break
                    if ok:
                        elig.append(l)
                if len(elig) < s:
                    continue
                U = set().union(*(L[l] for l in elig))
                reg("union %d rectas gral" % s, datos(U, L))
                # variante: solo cruces + algunos puntos
                cruces = set()
                for a, b in combinations(elig, 2):
                    cruces |= (L[a] & L[b])
                extra = set(rng.sample(sorted(U), rng.randint(0, len(U))))
                reg("cruces+parte", datos(cruces | extra, L))
        # q impar: tangentes a la conica y^2 = xz (q + 1 rectas, sin tres concurrentes)
        if q % 2 == 1:
            def norm(v):
                v = [x % q for x in v]
                for c in (2, 1, 0):
                    if v[c]:
                        inv = pow(v[c], q - 2, q)
                        return tuple((x * inv) % q for x in v)
            pos = {P: a for a, P in enumerate(pts)}
            tang = [pos[norm((-t * t, 2 * t, -1))] for t in range(q)] + [pos[norm((-1, 0, 0))]]
            for s in range(2, q + 2):
                for _ in range(max(1, rep // 3)):
                    elig = rng.sample(tang, s)
                    U = set().union(*(L[l] for l in elig))
                    reg("tangentes conica", datos(U, L))
                    cruces = set()
                    for a, b in combinations(elig, 2):
                        cruces |= (L[a] & L[b])
                    reg("cruces tangentes", datos(cruces, L))
                    extra = set(rng.sample(sorted(todos - U), rng.randint(0, len(todos - U))))
                    reg("tangentes+extra", datos(U | extra, L))
        # rectas concurrentes, con y sin centro
        for s in range(2, q + 2):
            for _ in range(max(1, rep // 5)):
                P = rng.randrange(N)
                por = [l for l in range(N) if P in L[l]]
                elig = rng.sample(por, s)
                U = set().union(*(L[l] for l in elig))
                reg("concurrentes", datos(U, L))
                reg("concurrentes sin centro", datos(U - {P}, L))
                extra = set(rng.sample(sorted(todos - U), rng.randint(0, min(len(todos - U), 3 * q))))
                reg("concurrentes+extra", datos(U | extra, L))
        # una recta larga + otra recta larga + puntos sueltos
        for _ in range(rep):
            a, b = rng.sample(range(N), 2)
            base = L[a] | L[b]
            extra = set(rng.sample(sorted(todos - base), rng.randint(1, min(len(todos - base), 2 * q + 2))))
            reg("dos rectas+extra", datos(base | extra, L))

    # espacio de 120 puntos y su familia: pares de un conjunto de m indices
    for m in range(5, 26):
        n = m * (m - 1) // 2
        K = m - 1
        reg("pares de %d indices" % m, (K, n - K, [K] * (m - 1)))

    # abstractos al azar con una segunda recta larga
    for _ in range(rep * 20):
        K = rng.randint(6, 40)
        k = rng.randint(K, 4 * K * K)
        n = K + k
        J2 = rng.randint(3, min(K - 1, k))           # tamano de la segunda recta
        sizes = [K, J2]
        cnt = rng.randint(1, 3 * K)
        for _ in range(cnt):
            sizes.append(rng.randint(3, J2))
        rect = abstracto(n, sizes, rng)
        if not rect or rect[0] != K:
            continue
        reg("abstracto", (K, k, rect[1:]))

    # abstractos densos: K cerca de J + 2, muchas rectas casi tan largas como L_0
    for _ in range(rep * 20):
        K = rng.randint(5, 30)
        k = rng.randint(K, K * K)
        n = K + k
        J2 = min(K - rng.randint(1, 2), k)
        if J2 < 3:
            continue
        sizes = [K] + [J2] * rng.randint(1, 4)
        lo = max(3, J2 - rng.randint(0, 4))
        sizes += [rng.randint(lo, J2) for _ in range(rng.randint(K, 6 * K))]
        rect = abstracto(n, sizes, rng)
        if not rect or rect[0] != K:
            continue
        reg("abstracto denso", (K, k, rect[1:]))

    print("semilla", semilla, "rep", rep)
    print("casos:", res["casos"], "| n maximo:", res["maxn"], "| J maximo:", res["maxJ"])
    print("casos con J^2 > k:", res["Jgrande"], "| max J/sqrt(k): %.3f" % res["Jmax_ratio"])
    for f in sorted(fam):
        print("  %-26s %d" % (f, fam[f]))
    print("algo_d devuelve None:", len(res["none"]))
    for x in res["none"][:20]:
        print("  NONE", x)
    print("discrepancias algo_d vs propia:", len(res["discrepa"]))
    for x in res["discrepa"][:10]:
        print("  DISC", x)
    print("pares salientes con resto positivo, por garantia (dif, bloque):", sorted(GAR.items()))
    print("pares sin garantia (ni c<c0 ni bloque):", len(res["viol"]))
    for x in res["viol"][:20]:
        print("  VIOL", x)


if __name__ == "__main__":
    main()
