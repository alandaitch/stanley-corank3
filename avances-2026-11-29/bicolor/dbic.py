# D' bicolor OE, código propio, instrumentado.
# Tablero en filas unitarias: K de longitud x y dos de cada longitud 1..x-1.
# Proceso impar: base = 1 fila unitaria; proceso par: base = 2. Nivel i: dos filas unitarias.
# Unidades de medida: filas unitarias (u). Una fila fina = 2 filas unitarias.
import itertools, pickle, sys
from bisect import bisect_left, insort


def minarea(m):
    # área mínima de m filas unitarias con a lo sumo dos por longitud
    t, r = divmod(m, 2)
    return t * (t + 1) + r * (t + 1)


class Proc:
    def __init__(self, ms, impar, x):
        ms = [m for m in ms if m >= 2]
        self.impar, self.x = impar, x
        self.b = 1 if impar else 2
        self.J = max(ms) - 1 if ms else 0
        self.nu = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, self.J + 1)]
        self.p = self.J
        self.cadenas = []

    def activo(self):
        return self.p >= 1 and any(self.nu[1:self.p + 1])

    def demanda(self):
        w1 = 3 if self.impar else 4
        return (w1 * self.nu[1] + 2 * sum(self.nu[2:])) if self.J >= 1 else 0


def correr(x, K, ms_imp, ms_par, slack_u, orden="OE"):
    """Devuelve (cadenas_impares, cadenas_pares, registro) o (None, motivo, registro)."""
    free = sorted([x] * K + [l for l in range(1, x) for _ in range(2)])
    PO, PE = Proc(ms_imp, True, x), Proc(ms_par, False, x)
    reservas = []      # longitudes de filas unitarias retiradas por salidas
    W = {"inc": 0, "reg": 0, "sal": 0}
    A_u = sum(free)
    assert PO.demanda() + PE.demanda() + slack_u == A_u, "identidad de área"
    reg = []
    while PO.activo() or PE.activo():
        if orden == "OE":
            P = PO if PO.activo() else PE
        else:
            P = PE if PE.activo() else PO
        p, nu, b = P.p, P.nu, P.b
        D = PO.demanda() + PE.demanda(); F = sum(free); m = len(free)
        Wt = D + slack_u - F
        assert Wt == W["inc"] + W["reg"] + W["sal"]
        Y = F - minarea(m)
        Yp = sum(1 for r in reservas for f in free if f > r)
        desc = all(nu[i - 1] > nu[i] for i in range(2, p + 1) if nu[i] > 0)
        info = dict(proc="O" if P.impar else "E", p=p, m=m, D=D, F=F, W=Wt, Y=Y, Yp=Yp,
                    nres=len(reservas), desc=desc, nu=list(nu[1:p + 1]), full=sum(1 for f in free if f == x))
        if m < 2 * p + b:
            info["falla"] = True; reg.append(info)
            return None, "falta f_p (%s)" % info["proc"], reg
        f = lambda i: free[-(2 * i + b)]
        fp = f(p)
        o = [min(x, fp + p - i) for i in range(p + 1)]
        info["u0"], info["u1"], info["fp"] = o[0], o[1], fp
        q = 0
        while q < p and nu[q + 1] >= o[q + 1]:
            q += 1
        info["q"] = q
        chain = []
        if q > 0:
            top = free[len(free) - (2 * q + b):][::-1]   # de mayor a menor
            pago = 0
            for i in range(1, q + 1):
                assert o[i] <= f(i)
                chain.append(o[i]); nu[i] -= o[i]
                pago += (2 + (b if i == 1 else 0)) * o[i]
            W["inc"] += b * (o[0] - o[1])
            W["reg"] += sum(top) - pago - b * (o[0] - o[1])
            del free[len(free) - (2 * q + b):]
        last = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if last is not None and not (rho < last or rho == last == 0):
                info["falla"] = True; reg.append(info)
                return None, "restos no decrecen (%s)" % info["proc"], reg
            last = rho
            if rho == 0:
                continue
            if chain and not chain[-1] > rho:
                reg.append(info); return None, "salida no baja", reg
            usado = 0
            for _ in range(2 + (b if i == 1 else 0)):
                pos = bisect_left(free, rho)
                if pos == len(free):
                    info["falla"] = True; reg.append(info)
                    return None, "sin reserva (%s)" % info["proc"], reg
                usado += free[pos]; insort(reservas, free[pos]); del free[pos]
            W["sal"] += usado - (2 + (b if i == 1 else 0)) * rho
            chain.append(rho); nu[i] = 0
        if chain:
            P.cadenas.append(chain)
        P.p = q
        info["Wdesc"] = dict(W)
        reg.append(info)
    return (PO.cadenas, PE.cadenas), "ok", reg


# ---------- geometría ----------

def lineas(m, trip):
    L = [frozenset(t) for t in trip]
    cub = set()
    for t in L:
        for a, c in itertools.combinations(sorted(t), 2):
            cub.add((a, c))
    for a, c in itertools.combinations(range(m), 2):
        if (a, c) not in cub:
            L.append(frozenset((a, c)))
    return L


def datos(m, Ls, w, L0):
    X = [p for p in range(m) if p not in L0]
    x = len(X)
    K = sum(w[p] for p in L0)
    sec = [L for L in Ls if L != L0]
    imp = [L for L in sec if any(w[p] == 1 for p in L)]
    par = [L for L in sec if not any(w[p] == 1 for p in L)]
    # m_L = cantidad de puntos de X en L (unidades en L0)
    mi = [len(L) - 1 for L in imp]; me = [len(L) - 1 for L in par]
    bO = sum(1 for v in mi if v >= 1); bE = len(par)   # toda recta par tiene masa >= 4
    return dict(x=x, K=K, n=sum(w), mi=mi, me=me, bO=bO, bE=bE, u0=sum(1 for p in L0 if w[p] == 1),
                a0=sum(1 for p in L0 if w[p] == 2), imp=imp, par=par)


# ---------- h por otra vía: soportes y oráculo de rango ----------

def h_dual(m, Ls, w):
    n = sum(w)
    lines = [L for L in Ls]
    def rango(Sset):
        if len(Sset) == 0: return 0
        if len(Sset) == 1: return 1
        return 2 if any(Sset <= L for L in lines) else 3
    # s[k] = cantidad de k-subconjuntos generadores (rango 3) de los n elementos
    s = [0] * (n + 1)
    from math import comb
    for mask in range(1 << m):
        Sset = frozenset(p for p in range(m) if mask >> p & 1)
        if rango(Sset) < 3: continue
        poly = [1]
        for p in Sset:
            f = [0] + [comb(w[p], c) for c in range(1, w[p] + 1)]
            new = [0] * (len(poly) + len(f) - 1)
            for i, a in enumerate(poly):
                if a:
                    for j, c in enumerate(f):
                        new[i + j] += a * c
            poly = new
        for k, c in enumerate(poly):
            s[k] += c
    # T_N(1,y) = sum_k s_k (y-1)^(k-3); h_i = coef de y^(n-3-i)
    T = [0] * (n - 2)
    for k in range(3, n + 1):
        e = k - 3
        for j in range(e + 1):
            T[j] += s[k] * comb(e, j) * (-1) ** (e - j)
    h = [T[n - 3 - i] for i in range(n - 2)]
    while h and h[-1] == 0: h.pop()
    return h


def escalera(comp):
    W = sum(comp); cells = set(); acc = 0
    for c in comp[:-1]:
        acc += c
        for a in range(W - acc):
            for bb in range(acc):
                cells.add((a, bb))
    return cells


def verificar(pisos, h):
    S = set(); z0 = 0
    for esp, comp in pisos:
        E = escalera(comp)
        for z in range(z0, z0 + esp):
            for (a, bb) in E:
                S.add((a, bb, z))
        z0 += esp
    for mon in S:
        for i in range(3):
            if mon[i]:
                d = list(mon); d[i] -= 1
                if tuple(d) not in S: return False, "no ideal"
    top = len(h) - 1; cnt = [0] * (top + 1)
    for mon in S:
        d = sum(mon)
        if d > top: return False, "grado"
        cnt[d] += 1
        if d < top and not any(tuple(mon[j] + (j == i) for j in range(3)) in S for i in range(3)):
            return False, "no puro"
    return (cnt == list(h)), ("ok" if cnt == list(h) else "hilbert")
