# Control de punta a punta del Teorema C con u0 = 2 o 3 (caso que usa el Lema S).
# Hipótesis: unidades en L0, rectas por unidades de masa <= 5, a0 + 1 >= J + 2,
#            N_par >= floor(x/2) + C(J+1,2) + delta, con delta = max(0, E - (u0-2)x). No se mira D' para decidir.
# Construcción: D' propio sobre S° (un punto virtual), c_j por el Lema S (pocos pisos con residuo malo),
#               s_j voraz, pisos del Teorema 10.7.
# Verificación: ideal y vector h con el verificador de la revisión (sólo lectura).
# Modos: larga N semilla (recta larga más puntos sueltos) | azar N semilla | catalogo M tope
import sys, os, random, itertools
from math import comb
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "revision", "continuacion", "dprima-grueso-2"))
from geo import Esp, h_dual            # verificador de la revisión
from pve import ideal, verificar       # verificador de la revisión
from base import dprima, pisos, catalogo, pg_lines, subespacio

st = Counter()
tes = []

def lema_S(phi, Z, beta, delta):
    """Lema S: c_j <= phi_j con suma Z. Los pisos con c_j = beta módulo 3 son a lo sumo max(x - delta, 1).
    Pide suma(phi) >= Z + delta."""
    c = list(phi)
    assert sum(c) >= Z + delta
    # fase 1: movida A sobre pisos malos
    for j in range(len(c)):
        if sum(c) == Z:
            break
        if c[j] % 3 == beta:
            c[j] -= 1
    # fase 2: movida B sobre pisos buenos
    if sum(c) > Z:
        assert all(a % 3 != beta for a in c)
        j = 0
        while sum(c) >= Z + 2:
            while c[j] == 0:
                j += 1
            c[j] -= 1
            if c[j] % 3 == beta:
                c[j] -= 1
        if sum(c) == Z + 1:
            j = max(range(len(c)), key=lambda i: c[i])
            c[j] -= 1
    assert sum(c) == Z and all(0 <= a <= f for a, f in zip(c, phi))
    assert sum(1 for a in c if a % 3 == beta) <= max(len(c) - delta, 1)
    return c

def instancia(m, L, L0p, emparej, nmax=80):
    u0 = len(emparej)
    assert u0 in (2, 3)
    X = [p for p in range(m) if p not in L0p]
    x = len(X)
    a0 = len(L0p)
    t = 1
    eps = u0 - 2
    E = sum(len(M) for M in emparej)
    sec = [len(y) for y in L if y != L0p and len(y) >= 3]
    J = max(sec) - 2 if sec else 0
    Npar = len(L) - 1 - E
    st["instancias"] += 1
    if x < 2 or a0 + t < J + 2:
        st["fuera: x < 2 o a0 + 1 < J + 2"] += 1
        return
    delta = max(0, E - (u0 - 2)*x)
    if Npar < x//2 + comb(J + 1, 2) + delta:
        st["fuera: pocas rectas pares"] += 1
        return
    st["con hipótesis del Teorema C"] += 1
    st["de ellas con u0 = %d" % u0] += 1
    st["de ellas con a0 < 3J + 4"] += a0 < 3*J + 4
    st["de ellas con E > 0"] += E > 0
    st["de ellas con delta > 0"] += delta > 0
    st["de ellas con u0 = 2 y E = x"] += (u0 == 2 and E == x)
    n2, K2 = x + a0 + t, a0 + t
    tr = []
    ch = dprima(n2, K2, sec, tr)
    assert ch is not None
    libres = tr[-1]["final_libres"] if tr else sorted([x]*K2 + list(range(1, x)))
    Z = E + t*x
    F = sum(libres)
    assert F >= Z + delta, "falla área libre >= Z + delta"
    phi = [sum(1 for f in libres if f >= j) for j in range(1, x + 1)]
    fl = pisos(n2, K2, ch, orden=True)
    rs = [r for c, r, U in fl]
    assert all(r >= f for r, f in zip(rs, phi))
    c = lema_S(phi, Z, 1 if eps == 0 else 2, delta)
    vs = [min(a, b) for a, b in zip(rs, [10**9] + rs[:-1])]
    assert all(cj <= v for cj, v in zip(c, vs))
    s = []
    resto = E
    for cj in c:
        sj = min((2*cj + eps)//3, resto)
        s.append(sj)
        resto -= sj
    assert resto == 0, "faltan treses"
    pis = []
    for (comp, r, U), cj, sj in zip(fl, c, s):
        base = [2*y for y in comp]
        assert all(y == 1 for y in comp[len(comp) - cj:])
        base = base[:len(base) - cj]
        pis.append((2, base + [3]*sj + [1]*(2*cj + eps - 3*sj)))
    U = list(range(m, m + u0))
    bloques = [list(y) for y in L if y != L0p and len(y) >= 3]
    bloques.append(list(L0p) + U)
    for u, M in zip(U, emparej):
        for par in M:
            bloques.append([u] + list(par))
    N = Esp(m + u0, bloques, [2]*m + [1]*u0)
    if N.n > nmax:
        st["pila armada, ideal no verificado por tamaño"] += 1
        return
    ok = verificar(ideal(N.n, pis), h_dual(N))[1]
    st["ideal " + ok] += 1
    if ok != "ok" and len(tes) < 3:
        tes.append((m, sorted(map(sorted, L)), sorted(L0p), emparej))

def emparejamientos(rng, L, L0p, u0, modo):
    ext2 = [y for y in L if len(y) == 2 and not (y & L0p)]
    libres_ = set(ext2)
    out = []
    for _ in range(u0):
        cand = sorted(libres_, key=sorted)
        rng.shuffle(cand)
        M = []
        vistos = set()
        tope = len(cand) if modo == "max" else rng.randint(0, len(cand))
        for par in cand[:tope]:
            if not (par & vistos):
                M.append(tuple(sorted(par)))
                vistos |= par
        for par in M:
            libres_.discard(frozenset(par))
        out.append(M)
    return out

modo = sys.argv[1]
if modo == "larga":
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q = rng.choice([7, 11, 13])
        P, lines = pg_lines(q)
        L0g = rng.choice(lines)
        fuera = [p for p in range(len(P)) if p not in L0g]
        quita = rng.randint(1, 4)                      # puntos de la recta que se omiten: dan rectas exteriores
        sub = rng.sample(list(L0g), len(L0g) - quita) + rng.sample(fuera, rng.randint(2, 12))
        r = subespacio(q, sub)
        if r is None:
            continue
        m, L = r
        L0p = max(L, key=len)
        instancia(m, L, L0p, emparejamientos(rng, L, L0p, rng.choice([2, 3]), rng.choice(["max", "max", "azar"])))
elif modo == "azar":
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q = rng.choice([3, 5, 7])
        P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(6, min(len(P), 24)))
        r = subespacio(q, sub)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        L0p = rng.choice([y for y in L if len(y) >= max(2, big - 1)])
        instancia(m, L, L0p, emparejamientos(rng, L, L0p, rng.choice([2, 3]), rng.choice(["max", "azar"])))
else:
    rng = random.Random(5)
    tope = int(sys.argv[3])
    for m, L in catalogo(5, int(sys.argv[2])):
        if rng.random() > 1.0/tope:
            continue
        for L0p in L:
            if len(L0p) < 2:
                continue
            for u0 in (2, 3):
                instancia(m, L, L0p, emparejamientos(rng, L, L0p, u0, "max"))
for kk in sorted(st):
    print(kk, st[kk])
print("testigos de falla:", tes)
