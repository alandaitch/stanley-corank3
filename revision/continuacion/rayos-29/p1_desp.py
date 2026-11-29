"""Control de la identidad de desperdicio (I) y de la cota de cargos del Lema 7.

Ejecuta T registrando D (longitud retirada menos pago ponderado).
En cada ronda controla (I): demanda ponderada + e = área libre + D.
Si T falla por falta de f_p (sin (B)), controla en ese instante:
  área libre = C(m+1,2) + X;   D + X <= floor(k/2) + sum_{l=1}^{z}(J-l) + J*h,
con z reservas y X pares (hueco o reserva, fila libre mayor).
Perfiles: abstractos densos (como p1_estres.py) y el catálogo m<=9 con todo rayo L.
Uso: python3 p1_desp.py iteraciones semilla
"""
import sys, random, os, pickle
from math import comb
from p1_algT import datos, presupuesto_B
from p1_lib import completar, perfil

it_n, sem = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(sem)


def T_desp(d):
    k, J, e, h = d["k"], d["J"], d["e"], d["h"]
    if J <= 0:
        return None
    free = sorted(d["filas"], reverse=True)
    huecos = set(d["Z"])
    reservas = []
    nu = [None] + [d["E"][i] for i in range(1, J + 1)]
    p = J
    D = 0
    while True:
        dem = 2 * nu[1] + sum(nu[2:]) if J >= 1 else 0
        if dem + e != sum(free) + D:
            return "IDENTIDAD (I) falla"
        if all(nu[i] == 0 for i in range(1, p + 1)):
            return None
        if len(free) <= p:
            mm = len(free)
            if any(f == k for f in free):
                return "fila libre de longitud k en la falla"
            marcas = list(huecos) + [r for r in reservas if r < k]
            X = sum(1 for g in marcas for f in free if f > g)
            if sum(free) != comb(mm + 1, 2) + X:
                return "área libre != C(m+1,2)+X"
            z = len(reservas)
            cota = k // 2 + sum(J - l for l in range(1, z + 1)) + J * len(huecos)
            if D + X > cota:
                return "COTA DE CARGOS falla D=%d X=%d cota=%d" % (D, X, cota)
            if z > J - p:
                return "z > J-p"
            return "falla-ok"
        fp = free[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
            D += sum(free[:q + 1]) - (u[1] + sum(u[1:q + 1]))
            free = free[q + 1:]
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                rho = nu[i]
                for _ in range(2 if i == 1 else 1):
                    cand = [x for x in free if x >= rho]
                    if not cand:
                        return "salida-sin-fila"
                    w = min(cand)
                    free.remove(w)
                    reservas.append(w)
                    D += w - rho
                nu[i] = 0
        p = q
        if p == 0:
            dem = 0
            if dem + e != sum(free) + D:
                return "IDENTIDAD (I) falla al final"
            return None


st = {}


def reg(r):
    st[r] = st.get(r, 0) + 1
    if r and r not in ("falla-ok", "salida-sin-fila"):
        print(r)


# abstractos densos
for _ in range(it_n):
    t = rng.randint(3, 12)
    gL = rng.randint(1, 12)
    otros = sorted([rng.randint(1, gL) for _ in range(t - 1)], reverse=True)
    if rng.random() < 0.5:  # L no necesariamente mayor
        otros = sorted([rng.randint(1, 12) for _ in range(t - 1)], reverse=True)
    g = [gL] + otros
    P = sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
    ext, rest = [], P
    Hmax = rng.randint(3, t)
    for _ in range(rng.randint(0, 40 * t)):
        l = rng.randint(max(3, Hmax - 1), Hmax)
        if comb(l, 2) <= rest:
            ext.append(l)
            rest -= comb(l, 2)
    ext += [2] * rest
    reg(T_desp(datos(gL, otros, ext)))
print("abstractos", st)
st.clear()
BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
cat = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
for m in range(4, 10):
    for big in cat[m]:
        if any(len(L) == m for L in big):
            continue
        rectas = completar(m, [list(L) for L in big])
        for p in range(m):
            for L in [R for R in rectas if p in R]:
                gL, otros, ext = perfil(m, rectas, p, L)
                reg(T_desp(datos(gL, otros, ext)))
print("catalogo", st)
