"""Pilas con pisos no puros (PNP).

Una PNP es una lista de pisos (q_s, sigma_s), s = 1..k.
q_s es el centro: un punto de Q_s. Q_{s+1} = Q_s - q_s. Q_{k+1} es colineal.
sigma_s es un orden lineal de los puntos de Q_{s+1}.
El piso es Lambda_s x [c_{s-1}, c_s), con c_s = a(q_1) + ... + a(q_s).
Lambda_s tiene, por cada punto p de Q_{s+1}, a_p filas iguales:
  filas y en [beta(p), beta(p) + a_p), con beta(p) = masa posterior a p en sigma_s;
  largo rho(p) = masa anterior a p en sigma_s fuera de la recta de p y q_s.
Condiciones:
  (b) rho no decrece a lo largo de sigma_s (Lambda_s es ideal).
  (c) Lambda_{s+1} esta contenido en Lambda_s.
  (P) cada esquina de Lambda_s es plena o esta en Lambda_{s+1}.
Una esquina es plena si su punto es el primero de su grupo en sigma_s.
Una pila real es una PNP con cada grupo contiguo en sigma_s.
"""
import sys
import geom_local  # noqa: F401
import geom


class Buscador:
    def __init__(self, g, regla="libre", limite=10 ** 6, solo_real=False):
        self.g = g
        self.regla = regla
        self.limite = limite
        self.nodos = 0
        self.solo_real = solo_real
        self.memo = {}
        self.sol = None

    def centros(self, Q):
        g = self.g
        pts = [i for i in range(g.m) if Q >> i & 1]
        if self.regla == "libre":
            return pts
        if self.regla == "pesado":
            mx = max(g.a[i] for i in pts)
            return [i for i in pts if g.a[i] == mx]
        if self.regla == "liviano":
            mn = min(g.a[i] for i in pts)
            return [i for i in pts if g.a[i] == mn]
        if isinstance(self.regla, (list, tuple)):
            for q in self.regla:
                if Q >> q & 1:
                    return [q]
        raise ValueError(self.regla)

    def piso(self, Q, filas_abajo, deudas):
        """Busca pisos desde Q hacia arriba. filas_abajo: largos del piso inferior.
        deudas: esquinas no plenas del piso inferior, como dict y -> x."""
        g = self.g
        clave = (Q, tuple(filas_abajo) if filas_abajo is not None else None,
                 tuple(sorted(deudas.items())))
        if clave in self.memo:
            return self.memo[clave]
        res = None
        for q in self.centros(Q):
            Qn = Q & ~(1 << q)
            if not Qn or g.collinear(Q):
                continue
            res = self.orden(Q, q, Qn, filas_abajo, deudas)
            if res is not None:
                res = [(q, res[0])] + res[1]
                break
            if self.nodos > self.limite:
                break
        if self.nodos <= self.limite:
            self.memo[clave] = res
        return res

    def orden(self, Q, q, Qn, filas_abajo, deudas):
        g = self.g
        W = g.w(Qn)
        if deudas and max(deudas) >= W:
            return None
        pts = [i for i in range(g.m) if Qn >> i & 1]
        grupo = {}
        for gi, msk in enumerate(g.groups(Q, q)):
            for i in pts:
                if msk >> i & 1:
                    grupo[i] = gi
        ng = len(set(grupo.values()))
        ultimo = g.collinear(Qn)
        sigma = []
        filas = [0] * W
        usados = [False] * g.m
        mB = [0] * ng
        esquinas = {}

        def rec(pre, rho_prev, g_prev):
            self.nodos += 1
            if self.nodos > self.limite:
                return None
            if pre == W:
                if ultimo:
                    if esquinas:
                        return None
                    return (list(sigma), [])
                arriba = self.piso(Qn, list(filas), dict(esquinas))
                if arriba is None:
                    return None
                return (list(sigma), arriba)
            for p in pts:
                if usados[p]:
                    continue
                gp = grupo[p]
                if self.solo_real and g_prev is not None and gp != g_prev and mB[gp] > 0:
                    continue
                rho = pre - mB[gp]
                if rho < rho_prev:
                    continue
                ap = g.a[p]
                ytop = W - pre - 1
                ybot = W - pre - ap
                if filas_abajo is not None:
                    tope = filas_abajo[ytop] if ytop < len(filas_abajo) else 0
                    if rho > tope:
                        continue
                    mal = False
                    for yc, xc in deudas.items():
                        if ybot <= yc <= ytop and rho <= xc:
                            mal = True
                            break
                    if mal:
                        continue
                nueva = None
                if rho > rho_prev and mB[gp] > 0:
                    nueva = ytop
                    esquinas[ytop] = rho - 1
                usados[p] = True
                sigma.append(p)
                mB[gp] += ap
                for y in range(ybot, ytop + 1):
                    filas[y] = rho
                r = rec(pre + ap, rho, gp)
                usados[p] = False
                sigma.pop()
                mB[gp] -= ap
                if nueva is not None:
                    del esquinas[nueva]
                if r is not None:
                    return r
                if self.nodos > self.limite:
                    return None
            return None

        return rec(0, 0, None)

    def buscar(self):
        g = self.g
        full = (1 << g.m) - 1
        self.sol = self.piso(full, None, {})
        return self.sol


def ideal_de(g, sol):
    """Construye el conjunto de monomios de una PNP."""
    G = []
    Q = (1 << g.m) - 1
    c = 0
    for q, sigma in sol:
        Qn = Q & ~(1 << q)
        W = g.w(Qn)
        grupo = {}
        for gi, msk in enumerate(g.groups(Q, q)):
            for i in range(g.m):
                if msk >> i & 1:
                    grupo[i] = gi
        mB = {}
        pre = 0
        for p in sigma:
            rho = pre - mB.get(grupo[p], 0)
            ap = g.a[p]
            for y in range(W - pre - ap, W - pre):
                for x in range(rho):
                    for z in range(c, c + g.a[q]):
                        G.append((x, y, z))
            mB[grupo[p]] = mB.get(grupo[p], 0) + ap
            pre += ap
        c += g.a[q]
        Q = Qn
    return G


def verificar(g, sol):
    from actividad import es_ideal_puro, hilbert
    G = ideal_de(g, sol)
    d = g.n - 3
    ok, msg = es_ideal_puro(G, d)
    if not ok:
        return False, msg
    if hilbert(G, d) != geom.hvec_recursivo(g):
        return False, "hilbert"
    return True, "ok"


def es_real(g, sol):
    """Dice si cada piso tiene sus grupos contiguos (pila real)."""
    Q = (1 << g.m) - 1
    for q, sigma in sol:
        grupo = {}
        for gi, msk in enumerate(g.groups(Q, q)):
            for i in range(g.m):
                if msk >> i & 1:
                    grupo[i] = gi
        vistos = set()
        prev = None
        for p in sigma:
            gp = grupo[p]
            if gp != prev and gp in vistos:
                return False
            vistos.add(gp)
            prev = gp
        Q &= ~(1 << q)
    return True


if __name__ == "__main__":
    fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
    for a in ([1] * 7, [16, 14, 11, 9, 10, 6, 5], [5, 10, 20, 1, 2, 3, 4]):
        g = geom.Geo(7, fano, a)
        for regla in ("libre", "pesado", "liviano"):
            for solo_real in (True, False):
                b = Buscador(g, regla=regla, solo_real=solo_real, limite=3 * 10 ** 5)
                s = b.buscar()
                v = verificar(g, s) if s else None
                print(a, regla, "real" if solo_real else "pnp", "si" if s else ("?" if b.nodos > b.limite else "no"),
                      b.nodos, v, es_real(g, s) if s else "", flush=True)
