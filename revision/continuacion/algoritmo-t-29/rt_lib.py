# Biblioteca propia del revisor. No importa codigo del autor.
# Geometria de rango 3, torre, algoritmo T, (B''), pared del Lema 4, pila, ideal y h.
from math import comb, isqrt
from itertools import combinations

# ---------- PG(2,8) ----------
def gf8():
    # GF(8) = GF(2)[x]/(x^3+x+1); elementos 0..7 como bits
    def mul(a, b):
        r = 0
        for i in range(3):
            if (b >> i) & 1:
                r ^= a << i
        for d in (4, 3):
            if r >> d & 1:
                r ^= 0b1011 << (d - 3)
        return r
    inv = {}
    for a in range(1, 8):
        for b in range(1, 8):
            if mul(a, b) == 1:
                inv[a] = b
    return mul, inv

def pg2_8():
    mul, inv = gf8()
    pts = []
    for x in range(8):
        for y in range(8):
            pts.append((x, y, 1))
    for x in range(8):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {P: i for i, P in enumerate(pts)}
    def dot(a, b):
        return mul(a[0], b[0]) ^ mul(a[1], b[1]) ^ mul(a[2], b[2])
    lines = []
    for L in pts:  # dualidad: las rectas tienen las mismas coordenadas
        lines.append(frozenset(i for i, P in enumerate(pts) if dot(L, P) == 0))
    return pts, lines, idx

def restrict(lines, S):
    """Rectas del subespacio S (conjunto de indices): trazas con >=2 puntos."""
    S = set(S)
    out = set()
    for L in lines:
        t = frozenset(L & S)
        if len(t) >= 2:
            out.add(t)
    return list(out)

def check_linear_space(S, lines):
    S = list(S)
    cnt = {}
    for L in lines:
        for a, b in combinations(sorted(L), 2):
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
    for a, b in combinations(sorted(S), 2):
        if cnt.get((a, b), 0) != 1:
            return False
    return True

# ---------- perfil ----------
def perfil(S, lines, p):
    rays = [L for L in lines if p in L]
    ext = [L for L in lines if p not in L]
    covered = set().union(*rays) if rays else set()
    g = [len(L) - 1 for L in rays]
    # rayos de un punto: puntos no cubiertos por rectas de >=3 puntos por p
    # (las rectas de dos puntos {p,x} ya estan en lines)
    g.sort(reverse=True)
    ells = sorted((len(L) for L in ext), reverse=True)
    return g, ells

def datos(g, ells):
    W = sum(g)
    e = len(ells)
    H = max(ells)
    J = H - 2
    E = [sum(max(l - 1 - i, 0) for l in ells) for i in range(1, J + 1)]
    return W, e, H, J, E

# ---------- torre y tablero ----------
def torre(g, gfin):
    """Torre por capas para masa final gfin (real o virtual). g: rayos. Devuelve k, j, Z, filas o None."""
    W = sum(g)
    k = W - gfin
    g1 = max(g)
    z = []
    for u in range(1, g1):
        zu = sum(max(gi - u, 0) for gi in g) - max(gfin - u, 0)
        z.append(zu)
    j = [sum(1 for zu in z if zu >= s) for s in range(1, k + 1)]
    # control de multiconjunto
    ms = []
    for gi in g:
        ms += list(range(gi))
    for v in range(gfin):
        ms.remove(v)
    assert sorted(ms) == sorted(j), "multiconjunto"
    ok = all(j[s + 1] >= j[s] - 1 for s in range(k - 1)) and j[-1] <= gfin - 1
    Hs = [W - (s + 1) - j[s] for s in range(k)]
    Z = sorted(set(zu for zu in z if zu >= 1))
    return dict(k=k, j=j, Hs=Hs, Z=Z, ok=ok, z=z)

def filas_de(Hs):
    # para cada altura y <= H_1, fila de longitud #{s: H_s >= y}
    return sorted((sum(1 for x in Hs if x >= y) for y in range(1, Hs[0] + 1)), reverse=True)

# ---------- algoritmo T ----------
def algT(k, filas, nu, trace=False):
    """filas: longitudes (multiconjunto). nu: necesidades nivel 1..J.
    Devuelve (ok, cadenas, info). info: lista por ronda."""
    libres = sorted(filas, reverse=True)
    nu = list(nu)
    p = len(nu)
    cadenas = []
    info = []
    while True:
        if all(x == 0 for x in nu[:p]) or p == 0:
            return True, cadenas, info
        if len(libres) < p + 1:
            return False, cadenas, info
        f = libres
        u = [min(k, f[p] + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q] >= u[q + 1]:
            q += 1
        rinfo = dict(p=p, q=q, u=u[:], f=f[:p + 1], nu=nu[:p], free=len(libres))
        cad = []
        reg_waste = 0
        if q > 0:
            for i in range(1, q + 1):
                nu[i - 1] -= u[i]
                cad.append(u[i])
            reg_waste = (u[0] - u[1]) + sum(f[i] - u[i] for i in range(q + 1))
            rinfo['u0u1'] = u[0] - u[1]
            rinfo['regcharge'] = sum(f[i] - u[i] for i in range(q + 1))
            libres = f[q + 1:]
        else:
            rinfo['u0u1'] = 0
            rinfo['regcharge'] = 0
        exw = 0
        exits = []
        for i in range(q + 1, p + 1):
            rho = nu[i - 1]
            if rho > 0:
                need = 2 if i == 1 else 1
                for _ in range(need):
                    cand = [x for x in libres if x >= rho]
                    if not cand:
                        return False, cadenas, info + [rinfo]
                    w = min(cand)
                    libres.remove(w)
                    exw += w - rho
                cad.append(rho)
                exits.append(rho)
                nu[i - 1] = 0
        rinfo['exw'] = exw
        rinfo['exits'] = exits
        info.append(rinfo)
        if cad:
            cadenas.append(cad)
        p = q

def check_chains(k, Hs, cadenas, E):
    J = len(E)
    for c in cadenas:
        for a, b in zip(c, c[1:]):
            if not (a > b or (a == b == k)):
                return False, "cadena no valida %s" % c
        if any(x < 1 or x > k for x in c):
            return False, "rango"
    sums = [0] * J
    for c in cadenas:
        for i, x in enumerate(c):
            sums[i] += x
    if sums != E:
        return False, "C1 %s vs %s" % (sums, E)
    for s in range(1, k + 1):
        T = sum(1 + sum(1 for x in c if x >= s) for c in cadenas if c[0] >= s)
        if T > Hs[s - 1]:
            return False, "C2 en s=%d" % s
    return True, ""

# ---------- primera ronda y criterio ----------
def primera_ronda(k, filas, nu):
    libres = sorted(filas, reverse=True)
    p = len(nu)
    f = libres
    u = [min(k, f[p] + p - i) for i in range(p + 1)]
    q = 0
    while q < p and nu[q] >= u[q + 1]:
        q += 1
    W1 = 0
    delta = 1 if (q > 0 and u[1] < k) else 0
    if q > 0:
        W1 += sum(f[i] - u[i] for i in range(q + 1))
        libres = f[q + 1:]
    for i in range(q + 1, p + 1):
        rho = nu[i - 1] - (0)
        if rho > 0:
            for _ in range(2 if i == 1 else 1):
                cand = [x for x in libres if x >= rho]
                if not cand:
                    return q, None, delta
                w = min(cand)
                libres.remove(w)
                W1 += w - rho
    return q, W1, delta

def Bpp(k, h, J, nu, e, q1, W1, delta):
    """Devuelve (vale, pide). pide = None si q1 = 0."""
    if q1 == 0:
        return True, None
    rad = nu[0] - 1 - (k if (q1 >= 1 and delta == 0) else 0)
    if rad < 0:
        kap = 0  # no hay ronda con demanda positiva despues de la primera (ver informe)
    else:
        kap = min(k // 2, isqrt(rad))
    pide = kap + comb(q1, 2) + q1 * (h + J - q1 + 1) + W1 - 1
    return e >= pide, pide

def Bprima(k, h, J, e, q1, W1):
    if q1 == 0:
        return True, None
    pide = k // 2 + comb(q1, 2) + q1 * (h + J - q1 + 1) + W1
    return e >= pide, pide

# ---------- pared del Lema 4 (construccion propia) ----------
def pared(k, Hs, cadenas):
    """Construye omega_1..omega_k como listas de partes. Construccion directa:
    en el piso s, ladrillos vivos (en orden fijo de cadenas) y unidades al final;
    luego se controla (P1)-(P3) aparte."""
    om = []
    # estado: lista de (tipo, id, tam)
    alive = [c for c in cadenas if c[0] >= 1]
    def size(c, s):
        return 1 + sum(1 for x in c if x >= s)
    cur = []
    for ci, c in enumerate(cadenas):
        cur.append(['b', ci, size(c, 1)])
    T1 = sum(x[2] for x in cur)
    assert T1 <= Hs[0]
    cur += [['u', -1, 1] for _ in range(Hs[0] - T1)]
    om.append([x[2] for x in cur])
    for s in range(1, k):
        delta = Hs[s - 1] - Hs[s]
        new = []
        aff_pos = []
        for x in cur:
            if x[0] == 'b':
                c = cadenas[x[1]]
                ns = size(c, s + 1) if c[0] >= s + 1 else 1
                if ns < x[2]:
                    # afectado: (w-1, 1)
                    if x[2] - 1 == 1:
                        new.append(['u', -1, 1])
                    else:
                        new.append(['b', x[1], x[2] - 1])
                    aff_pos.append(len(new))
                    new.append(['u', -1, 1])
                else:
                    new.append(x)
            else:
                new.append(x)
        if delta == 1:
            if aff_pos:
                del new[aff_pos[-1]]
            else:
                # quitar una unidad
                for idx in range(len(new) - 1, -1, -1):
                    if new[idx][0] == 'u':
                        del new[idx]
                        break
                else:
                    raise RuntimeError("no hay unidad")
        cur = new
        om.append([x[2] for x in cur])
    return om

def psums(comp):
    out = set()
    t = 0
    for x in comp:
        t += x
        out.add(t)
    return out

def check_pared(Hs, om, ells):
    k = len(Hs)
    for s in range(k):
        if sum(om[s]) != Hs[s] or Hs[s] < 1:
            return False, "P1 s=%d" % (s + 1)
    for s in range(k - 1):
        A = psums(om[s])
        for l in psums(om[s + 1]):
            if l not in A and (l + 1) not in A:
                return False, "P2 s=%d" % (s + 1)
    cnt = {}
    for s in range(k):
        for x in om[s]:
            if x >= 2:
                cnt[x] = cnt.get(x, 0) + 1
    # b_mu = exteriores de tamano > mu
    bmu = {}
    for mu in range(2, max(ells) + 1):
        b = sum(1 for l in ells if l > mu)
        if b:
            bmu[mu] = b
    if cnt != bmu:
        return False, "P3 %s vs %s" % (sorted(cnt.items()), sorted(bmu.items()))
    return True, ""

# ---------- ideal y h ----------
def ideal_hilbert(piles, n):
    """piles: lista de composiciones pi_1..pi_k (pi_s suma n-s). Devuelve (cerrado, puro, hilbert)."""
    k = len(piles)
    stairs = []
    for s, pi in enumerate(piles, start=1):
        M = sum(pi)
        assert M == n - s, (M, n - s)
        assert len(pi) >= 2
        cuts = sorted(psums(pi[:-1]))
        S = set()
        for l in cuts:
            for x in range(M - l):
                for y in range(l):
                    S.add((x, y))
        stairs.append(S)
    closed = all(stairs[s + 1] <= stairs[s] for s in range(k - 1))
    G = set()
    for s, S in enumerate(stairs):
        for (x, y) in S:
            G.add((x, y, s))
    # cierre por coordenadas (control directo)
    for (x, y, z) in G:
        for d in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(d) >= 0 and d not in G:
                closed = False
    pure = True
    for (x, y, z) in G:
        if (x + 1, y, z) not in G and (x, y + 1, z) not in G and (x, y, z + 1) not in G:
            if x + y + z != n - 3:
                pure = False
    hil = [0] * (n - 2)
    for (x, y, z) in G:
        hil[x + y + z] += 1
    return closed, pure, hil

def h_dual(S, lines, p, a):
    """h de N(a)^*: coeficientes via T_M(1,y)=sum_{A genera}(y-1)^{|A|-3}.
    Conteo de no generadores por recta, sobre el multiconjunto con a copias de p."""
    S = list(S)
    n = len(S) - 1 + a
    mass = lambda L: len(L) - 1 + a if p in L else len(L)
    # no generadores de tamano s
    nl = len(lines)
    deg = {x: sum(1 for L in lines if x in L) for x in S}
    nongen = [0] * (n + 1)
    for s in range(n + 1):
        v = sum(comb(mass(L), s) for L in lines)
        for x in S:
            ax = a if x == p else 1
            v -= (deg[x] - 1) * comb(ax, s)
        if s == 0:
            v = 1
        nongen[s] = v
    # generadores de tamano s
    gen = [comb(n, s) - nongen[s] for s in range(n + 1)]
    # polinomio sum gen[s] (y-1)^(s-3)
    d = n - 3
    poly = [0] * (d + 1)
    for s in range(3, n + 1):
        m = s - 3
        for j in range(m + 1):
            poly[j] += gen[s] * comb(m, j) * (-1) ** (m - j)
    # h_i = coef de y^(d-i)
    return [poly[d - i] for i in range(d + 1)]

def h_brute(S, lines, p, a):
    """Enumeracion directa (solo espacios chicos)."""
    S = list(S)
    elems = [(x, c) for x in S for c in range(a if x == p else 1)]
    n = len(elems)
    def rank(A):
        pts = set(x for x, c in A)
        if len(pts) <= 1:
            return len(pts)
        if any(pts <= L for L in lines):
            return 2
        return 3
    from itertools import combinations as C
    gen = [0] * (n + 1)
    for s in range(n + 1):
        for A in C(elems, s):
            if rank(A) == 3:
                gen[s] += 1
    d = n - 3
    poly = [0] * (d + 1)
    for s in range(3, n + 1):
        m = s - 3
        for j in range(m + 1):
            poly[j] += gen[s] * comb(m, j) * (-1) ** (m - j)
    return [poly[d - i] for i in range(d + 1)]
