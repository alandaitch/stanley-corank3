# Control del Lema R: el promedio de las pilas reales sobre todos los órdenes de X da arreglos monótonos.
# a^O_c(s), a^E_c(s) = cantidad de ladrillos del piso s con al menos c etiquetas vivas, por color.
# Se controla, con fracciones exactas: (M1) no crecen en s; (M2) a_c(s+1) >= a_{c+1}(s); (M3) sumas R_c; (M4) capacidad.
import sys, json, random, itertools
from fractions import Fraction
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from collections import Counter, defaultdict
rng = random.Random(3); st = Counter(); c0 = 0
while c0 < 40:
    q = rng.choice([3, 5, 7]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(3, 7))
    pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    L0g = [L for L in G.lines if set(a) <= L][0]
    c0 += 1; x = len(X); n = G.n
    sec = [L for L in G.lines if L != L0g]
    info = []                                        # (puntos exteriores, color, corrimiento de niveles)
    for L in sec:
        ext = [p for p in L if p in X]
        impar = any(w[p] == 1 for p in L); toca = any(p in L0g for p in L)
        info.append((set(ext), "O" if impar else "E", 0 if toca else 1, len(L) - 1))
    Jmax = max(m for _, _, _, m in info)
    suma = defaultdict(Fraction); N = 0
    for perm in itertools.permutations(X):
        N += 1; pos = {p: i + 1 for i, p in enumerate(perm)}
        for ext, col, corr, m in info:
            for p in ext:
                s = pos[p]; r = sum(1 for z in ext if pos[z] > s); j = r - corr
                for c in range(1, j + 1): suma[(col, c, s)] += 1
    A = lambda col, c, s: suma[(col, c, s)] / N if 1 <= s <= x else Fraction(0)
    ok = True
    for col in "OE":
        for c in range(1, Jmax + 1):
            R = sum(max(0, m - c) for ext, cc, corr, m in info if cc == col)
            ok &= sum(A(col, c, s) for s in range(1, x + 1)) == R                      # (M3)
            for s in range(1, x):
                ok &= A(col, c, s) >= A(col, c, s + 1)                                 # (M1)
                ok &= A(col, c, s + 1) >= A(col, c + 1, s)                             # (M2)
    for s in range(1, x + 1):
        carga = sum(2 * A("E", c, s) + 2 * A("O", c, s) for c in range(1, Jmax + 1)) + 2 * A("E", 1, s) + A("O", 1, s)
        ok &= carga <= n - 2 * s                                                       # (M4)
    st["instancias"] += 1; st["cumplen (M1)-(M4)"] += ok
print(json.dumps(st)); open("lema_R.log", "w").write(json.dumps(st) + "\n")
