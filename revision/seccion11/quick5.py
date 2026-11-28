import sys, time
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import *
from tests import labels_only, ST
sys.path.append(ST)
from virtual_greedy import greedy

def is_pp(q):
    for p in range(2, q + 1):
        if q % p == 0:
            x = q
            while x % p == 0:
                x //= p
            return x == 1
    return False

def pg2_prime(q):
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = [tuple(i for p, i in idx.items() if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0) for L in pts]
    assert is_linear_space(len(pts), lines)
    return len(pts), lines

# (1) contraejemplo real: 4 rectas concurrentes de PG(2,11)
v, L = pg2_prime(11)
through0 = [i for i, H in enumerate(L) if 0 in H][:4]
keep = sorted(set(p for i in through0 for p in L[i]))
n, lines = restrict(v, L, keep)
assert is_linear_space(n, lines)
sizes = sorted((len(x) for x in lines), reverse=True)
K = sizes[0]; k = n - K; big = [s for s in sizes[1:] if s >= 3]
print("n =", n, "| tamanos:", sorted(Counter(sizes).items(), reverse=True), "| rectas:", len(lines), "| admisible (Lema 12):", is_admissible(n, K, big))
mL = [s - 1 for s in sizes[1:]]
st = {}
ch, ok = algG(K, k, mL, st)
J = max(mL) - 1
R = [sum(max(0, m - j) for m in mL) for j in range(1, J + 1)]
got = [sum(t[j] for t in ch if len(t) > j) for j in range(J)]
print("mi G termina bien:", ok, "| G del autor termina bien:", greedy(K, k, list(big)) is not None, "|", st)
print("R =", R)
print("cubierto =", got)
print("cadenas =", ch)
area = K * k + comb(k, 2)
print("area del tablero:", area, "| 2R1+R2+...:", 2 * R[0] + sum(R[1:]), "| holgura:", area - 2 * R[0] - sum(R[1:]), "| filas:", n - 1)

# (2) familias TD(s,q): punto central + s grupos (s rectas concurrentes), y sin centro
print("s rectas concurrentes de un plano de orden q (n = sq+1; tamanos (q+1)^s, s^(q^2)); fallas con n <= 130:")
bad = []
for q in range(3, 44):
    for s in range(3, q + 2):
        n2 = s * q + 1
        if n2 > 130: break
        sz = [q + 1] * s + [s] * (q * q)
        assert sum(comb(x, 2) for x in sz) == comb(n2, 2)
        b2 = sz[1:]
        if not labels_only(n2, q + 1, b2):
            bad.append((n2, s, q, "pp" if is_pp(q) else "no pp"))
print("  ", sorted(bad)[:40])
print("TD(s,q) sin centro (n = sq; tamanos q^s, s^(q^2)); fallas con n <= 130:")
bad = []
for q in range(3, 44):
    for s in range(3, q + 1):
        n2 = s * q
        if n2 > 130 or s > q: break
        sz = [q] * s + [s] * (q * q)
        assert sum(comb(x, 2) for x in sz) == comb(n2, 2)
        if not labels_only(n2, q, sz[1:]):
            bad.append((n2, s, q, "pp" if is_pp(q) else "no pp"))
print("  ", sorted(bad)[:40])

# (3) el Teorema 9 en el contraejemplo: programacion entera del autor (solo para comparar) y verificacion propia
from virtual_c import solve_c
t0 = time.time()
M = solve_c(n, sizes, K, time_limit=240)
print("condiciones (a)-(e) del Teorema 9 con programacion entera:", "con solucion" if M is not None else "SIN solucion o sin terminar", "| %.0fs" % (time.time() - t0))
if M is not None:
    M = [[int(x) for x in row] for row in M]
    print("  (a)-(e) violadas:", check_abcde(n, K, sizes[1:], M))
    rows = rows_from_M(n, M)
    print("  pila virtual:", check_virtual(n, sizes, K, rows) or "valida")
    ideal, pure, hil = check_gamma_np(rows, n)
    h, exact = h_lemma10(n, sizes)
    print("  ideal:", ideal, "| puro:", pure, "| Hilbert = h (Lema 10):", hil == h, "| Hilbert = h (conteo de generadores):", hil == h_from_f(f_dual_count(n, sizes)))
