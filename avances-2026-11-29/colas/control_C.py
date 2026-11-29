# Control de punta a punta del Teorema C (versión incondicional de 10.8).
# Hipótesis: unidades en L0, rectas por unidades de masa <= 5, u0 >= 4, a0 + t >= J + 2,
#            N_par >= floor(x/2) + C(J+1,2). No se mira D' para decidir.
# Construcción: D' propio sobre S° (base.py), c_j <= phi_j (filas libres finales), s_j voraz, pisos del Teorema 10.7.
# Verificación: ideal y vector h con el verificador de la revisión (sólo lectura): geo.Esp, geo.h_dual, pve.ideal, pve.verificar.
# Modos: azar N semilla | catalogo M tope | redes | corta N semilla (a0 = 0 o 1)
import sys, os, random, itertools
from math import comb
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "revision", "continuacion", "dprima-grueso-2"))
from geo import Esp, h_dual            # verificador de la revisión
from pve import ideal, verificar       # verificador de la revisión
from base import dprima, pisos, catalogo, pg_lines, subespacio, lineas

st = Counter()
tes = []

def instancia(m, L, L0p, emparej, verificar_ideal=True, nmax=80):
    """S' = (m, L) simple, L0p recta de S', emparej = lista (una por unidad) de listas de pares exteriores disjuntos.
    Arma N, comprueba las hipótesis del Teorema C, construye la pila y la verifica."""
    u0 = len(emparej)
    X = [p for p in range(m) if p not in L0p]
    x = len(X)
    a0 = len(L0p)
    t = u0 // 2
    eps = u0 - 2*t
    usados = set()
    for M in emparej:
        vistos = set()
        for par in M:
            par = frozenset(par)
            assert par in set(L) and not (par & L0p) and par not in usados and not (par & vistos)
            usados.add(par)
            vistos |= par
    E = sum(len(M) for M in emparej)
    sec = [len(y) for y in L if y != L0p and len(y) >= 3]
    J = max(sec) - 2 if sec else 0
    es_recta = L0p in set(L)                 # con a0 <= 1, L0 - U no es una recta de S'
    Npar = len(L) - (1 if es_recta else 0) - E
    st["instancias"] += 1
    if u0 < 4 or x < 2:
        st["fuera: u0 < 4 o x < 2"] += 1
        return
    if a0 + t < J + 2:
        st["fuera: a0 + t < J + 2"] += 1
        return
    if Npar < x//2 + comb(J + 1, 2):
        st["fuera: pocas rectas pares"] += 1
        return
    st["con hipótesis del Teorema C"] += 1
    st["de ellas con a0 < J + 2 (L0' no máxima)"] += a0 < J + 2
    st["de ellas con a0 <= 1"] += a0 <= 1
    # D' sobre S°
    n2, K2 = x + a0 + t, a0 + t
    tr = []
    ch = dprima(n2, K2, sec, tr)
    assert ch is not None, "D' no termina"
    k = x
    libres = tr[-1]["final_libres"] if tr else sorted([k]*K2 + list(range(1, k)))
    b2 = Npar + E + t*x
    F = sum(libres)
    W = b2 - F
    Z = E + t*x
    assert W <= x//2 + comb(J + 1, 2), "falla la cota del desperdicio"
    assert F >= Z, "falla área libre >= Z"
    phi = [sum(1 for f in libres if f >= j) for j in range(1, k + 1)]
    fl = pisos(n2, K2, ch, orden=True)
    rs = [r for c, r, U in fl]
    assert all(r >= f for r, f in zip(rs, phi)), "falla r_j >= phi_j"
    lab = [l for c in ch for l in c if l < x]
    st["de ellas con etiquetas repetidas (fuera del 10.8 original)"] += len(lab) != len(set(lab))
    st["de ellas con u0 en {4,5} (fuera del 10.8 original)"] += u0 in (4, 5)
    # reparto: c_j <= phi_j desde abajo, s_j voraz
    c = []
    resto = Z
    for f in phi:
        cj = min(f, resto)
        c.append(cj)
        resto -= cj
    assert resto == 0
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
    st["pila armada"] += 1
    if not verificar_ideal:
        return
    # N como espacio ponderado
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
        cand = list(libres_)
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
if modo == "azar":
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q = rng.choice([3, 5, 7])
        P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(6, min(len(P), 26)))
        r = subespacio(q, sub)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        if rng.random() < 0.7:
            L0p = rng.choice([y for y in L if len(y) == big])
        else:
            L0p = rng.choice([y for y in L if len(y) >= max(2, big - 1)])
        u0 = rng.randint(4, 9)
        instancia(m, L, L0p, emparejamientos(rng, L, L0p, u0, rng.choice(["max", "azar"])))
elif modo == "corta":
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q = rng.choice([3, 5, 7])
        P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(5, min(len(P), 18)))
        r = subespacio(q, sub)
        if r is None:
            continue
        m, L = r
        L0p = frozenset([rng.randrange(m)]) if rng.random() < 0.6 else frozenset()
        big = max(len(y) for y in L)
        u0 = rng.randint(2*max(1, big - len(L0p)), 2*max(1, big - len(L0p)) + 5)
        if u0 < 4:
            u0 = 4
        instancia(m, L, L0p, emparejamientos(rng, L, L0p, u0, rng.choice(["max", "azar"])))
elif modo == "catalogo":
    rng = random.Random(5)
    tope = int(sys.argv[3])
    for m, L in catalogo(5, int(sys.argv[2])):
        if rng.random() > 1.0/tope:
            continue
        for L0p in L:
            if len(L0p) < 2:
                continue
            for u0 in (4, 5, 6):
                instancia(m, L, L0p, emparejamientos(rng, L, L0p, u0, "max"))
else:
    # redes de la revisión: q = 7, r = 7, u0 = 4 y 5, con factores perfectos en la clase faltante
    from redes import red
    q = 7
    m, L = red(q, q)
    P, lines = pg_lines(q)
    afin = [i for i, p in enumerate(P) if p[0] == 1]
    pos = {g: i for i, g in enumerate(afin)}
    inf = [i for i, p in enumerate(P) if p[0] == 0]
    falta = inf[q]
    clase = [[pos[g] for g in ln if g in pos] for ln in lines if falta in ln and len([g for g in ln if g in pos]) == q]
    L0p = next(y for y in L if len(y) == q)
    def factor(i, Pl):
        return [(Pl[5], Pl[i]), (Pl[(i + 1) % 5], Pl[(i - 1) % 5]), (Pl[(i + 2) % 5], Pl[(i - 2) % 5])]
    for u0 in (4, 5):
        emp = []
        for kk in range(u0):
            M = []
            for O in clase:
                Pl = [y for y in O if y not in L0p]
                assert len(Pl) == 6
                M += [tuple(sorted(par)) for par in factor(kk, Pl)]
            emp.append(M)
        instancia(m, L, L0p, emp, nmax=110)
for kk in sorted(st):
    print(kk, st[kk])
print("testigos de falla:", tes)
