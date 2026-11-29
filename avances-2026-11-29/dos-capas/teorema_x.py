# Teorema X: una recta terminal con muchas unidades y cualquier configuración fuera de ella.
# Construcción de la prueba, sin D′ y sin programa entero:
#   1. Pisos finos: uno por unidad exterior. El piso 1 lleva B doses; lo demás son unos.
#   2. Capa gruesa: x pisos. Perfil a medias p_L = floor(w_L/2) de todas las rectas distintas de L0.
#      Cadenas de filas completas: en el nivel i, floor(R_i/x) etiquetas iguales a x y un resto.
#   3. Marcas por prefijos de mesetas (Lema V2).
#   4. Pisos gruesos por el Lema M, con una cola grande. Treses y doses en la cola, repartidos parejo.
import itertools
from alg_v import marcar, Falla, tau_


def cadenas_llenas(p, x):
    """Cadenas del paso 2. p: tamaños finos. Devuelve lista de cadenas (etiquetas por nivel)."""
    J = max([m - 2 for m in p], default=0)
    R = [sum(max(m - 1 - i, 0) for m in p) for i in range(1, J + 1)]
    ch = []
    t = 1
    while True:
        c = []
        for Ri in R:
            q, s = divmod(Ri, x)
            if t <= q:
                c.append(x)
            elif t == q + 1 and s > 0:
                c.append(s)
            else:
                break
        if not c:
            break
        ch.append(c)
        t += 1
    return ch, R


def datos_x(n, K, sec, fe, x):
    """Cantidades de la hipótesis (X): rho, Lambda_4, B."""
    AT = sum(n - fe - 2*j for j in range(1, x + 1))
    B = sum(tau_(w) for w in sec) - AT
    p = [w//2 for w in sec if w >= 4]
    ch, R = cadenas_llenas(p, x)
    rho = sum(1 + len(c) for c in ch)
    L4 = sum(1 for w in sec if w >= 4)
    return dict(B=B, rho=rho, L4=L4, cadenas=ch, R=R)


def hipotesis_x(n, K, sec, fe, x, u0):
    d = datos_x(n, K, sec, fe, x)
    return u0 >= 2.5*d["rho"] + 3*d["L4"]/x + 5 and (fe == 0 or u0 >= 2*d["B"]) and d["B"] >= 0


def construir_x(n, K, sec, fe, x):
    """Pila de la prueba del Teorema X para el perfil (n, K, masas). fe unidades exteriores, x dobles exteriores."""
    assert n - K == fe + 2*x and x >= 1
    d = datos_x(n, K, sec, fe, x)
    B, ch = d["B"], d["cadenas"]
    if B < 0 or (fe == 0 and B != 0) or (fe > 0 and 2*B > n - 1):
        raise Falla("presupuesto fino fuera de rango")
    W = lambda j: n - fe - 2*j
    cB = lambda b, j: 1 + sum(1 for l in ch[b] if l >= j)
    O = lambda c: sum(1 for w in sec if w % 2 == 1 and w >= 2*c + 3)
    E = lambda c: sum(1 for w in sec if w % 2 == 0 and w >= 2*c + 2)
    libres0 = {j: W(j) - sum(2*cB(b, j) for b in range(len(ch)) if cB(b, j) >= 2) for j in range(1, x + 1)}
    marca = marcar(ch, x, O, libres0)
    T = lambda b, j: 2*cB(b, j) + marca[(b, j)]
    estado = [["B", b] for b in range(len(ch)) if cB(b, 1) >= 2]
    cola = W(1) - sum(T(b, 1) for _, b in estado)
    if cola < 2:
        raise Falla("cola corta en el piso 1")
    pisos = [([list(e) for e in estado], cola)]
    for j in range(1, x):
        nuevo = []
        for i, (tipo, v) in enumerate(estado):
            if tipo in ("U", "F"):
                nuevo.append(["U", v])
                continue
            b = v
            if cB(b, j + 1) >= 2:
                perd = T(b, j) - T(b, j + 1)
                assert 0 <= perd <= 2
                nuevo.append(["B", b])
            else:
                perd = 2
                nuevo.append(["F", T(b, j) - 2])
            if perd:
                if i == len(estado) - 1:
                    cola += perd              # las celdas del último elemento caen en la cola
                else:
                    nuevo.append(["U", perd])
        cola -= 2
        if cola < 2:
            raise Falla("cola corta")
        estado = nuevo
        pisos.append(([list(e) for e in estado], cola))
    F3 = sum(1 for st, _ in pisos for e in st if e[0] == "F" and e[1] == 3)
    F2 = sum(1 for st, _ in pisos for e in st if e[0] == "F" and e[1] == 2)
    tres, dos = O(1) - F3, E(1) - F2
    if tres < 0 or dos < 0:
        raise Falla("partes forzadas de más")
    out = []
    for s in range(1, fe + 1):
        out.append((1, [2]*B + [1]*(n - 1 - 2*B) if s == 1 else [1]*(n - s)))
    for j, (st, cola) in enumerate(pisos):
        t = tres//x + (1 if j < tres % x else 0)
        s2 = dos//x + (1 if j < dos % x else 0)
        if 3*t + 2*s2 > cola:
            raise Falla("la cola no alcanza")
        comp = []
        for tipo, v in st:
            if tipo == "B":
                comp.append(T(v, j + 1))
            elif tipo == "F":
                comp.append(v)
            else:
                comp += [1]*v
        comp += [3]*t + [2]*s2 + [1]*(cola - 3*t - 2*s2)
        assert sum(comp) == W(j + 1)
        out.append((2, comp))
    return out
