"""Codificación z3 propia del Teorema m impar (TEOREMA_IMPAR, §2).

Escrita desde TEOREMA_R (§1, §3), TEOREMA_R_PRIMA (§1), TEOREMA_R_ES (§1) y la
tabla de candidatos de TEOREMA_IMPAR. No usa impar.py.

Parámetros: p, M, H, C, V, V3, T, D (la holgura), mu y P (en lugar de pM).
Con r = m - 3M fijo, todo término queda lineal en p, M y P.

Modos:
  teorema               decide los quince casos
  sin_m5                lo mismo sin el hecho m >= 5
  vacuidad              los hechos solos en cada caso: P libre y P = pM con p fijo
  hechos                quita un hecho por vez
  filas                 quita una fila por vez; testigos con P = pM
  subfamilias           busca filas que sobran juntas
  p_fijo PMAX           P = pM exacto con p = 2..PMAX
"""
import sys
import time
import z3
from z3 import Int, If, And, Or, Not, Implies, Solver, sat, unsat


def zmin(a, b):
    return If(a <= b, a, b)


def zmax(*xs):
    out = xs[0]
    for x in xs[1:]:
        out = If(out >= x, out, x)
    return out


class Codificacion:
    def __init__(self, r):
        self.r = r
        self.p, self.M, self.H, self.C = Int('p'), Int('M'), Int('H'), Int('C')
        self.V, self.V3, self.T, self.D = Int('V'), Int('V3'), Int('T'), Int('D')
        self.P, self.mu = Int('P'), Int('mu')
        p, M, P, mu = self.p, self.M, self.P, self.mu
        self.n = 2 * p + 1
        self.N = 2 * p
        self.m = 3 * M + r
        self.nm = 6 * P + 2 * p * r + 3 * M + r          # (2p+1)(3M+r)
        self.pm = 3 * P + p * r                           # p(3M+r)
        self.nmu = 3 * P + p * (r - 1) + mu               # (2p+1)(3M+r-1)/2
        self.dos_pmu = 3 * P + p * (r - 1)                # 2 p mu
        self.n_M1 = 2 * P - 2 * p + M - 1                 # n(M-1)
        self.KM = {'N': 2 * P, 'N-2': 2 * P - 2 * M}      # K M
        self.KM1 = {'N': 2 * P - 2 * p,                   # K (M-1)
                    'N-2': 2 * P - 2 * M - 2 * p + 2}
        self.K = {'N': 2 * p, 'N-2': 2 * p - 2}
        self.dR = 2 * (self.nmu - 2 * self.C - self.V - self.V3)

    # ------------------------------------------------------------ hechos
    def hechos(self, con_m5=True):
        p, M, H, C, V, V3, T, D, P, mu = (self.p, self.M, self.H, self.C, self.V,
                                         self.V3, self.T, self.D, self.P, self.mu)
        n, r = self.n, self.r
        h = [('p>=2', p >= 2), ('M>=1', M >= 1), ('C>=1', C >= 1), ('V3>=1', V3 >= 1),
             ('H>=0', H >= 0), ('V>=0', V >= 0), ('T>=0', T >= 0), ('T<=n', T <= n),
             ('N1: D>=0', D >= 0),
             ('paridad de M', 2 * mu == 3 * M + r - 1),
             ('identidad', 4 * C + 2 * H + 2 * V + 3 * V3 + D == self.nm),
             ('N2', V + V3 <= self.nmu - 2 * C),
             ('N3', 2 * C + H <= self.pm),
             ('H5', V3 <= self.n_M1 + T),
             ('delta>p', 2 * C <= self.dos_pmu - 2 * p),
             ('P>=2M', P >= 2 * M), ('P>=p', P >= p),
             ('P-p-2M+2>=0', P - p - 2 * M + 2 >= 0)]
        if r == 1:
            h += [('H6: T<=2H+D', T <= 2 * H + D), ('H6: T<=n-2', T <= n - 2),
                  ('P-2p-2M+4>=0', P - 2 * p - 2 * M + 4 >= 0)]
        if r == 0:
            h += [('H7: T<=n-2', T <= n - 2)]
        if con_m5:
            h += [('m>=5', self.m >= 5)]
        return h

    # ------------------------------------------------------------ O y acceso
    def O(self, K, tau):
        """Regla de la §1. Devuelve (finito, valor)."""
        Kv, KM, KM1 = self.K[K], self.KM[K], self.KM1[K]
        if self.r == 1:          # M par
            val = zmax(Kv - tau, tau % 2, tau - KM1)
        else:                    # M impar
            val = zmax(Kv - tau, tau % 2)
        return tau <= KM, val

    @staticmethod
    def acc_ge(c, v, z, k):
        """acc(F) >= k, con acc de TEOREMA_R, §1."""
        return If(And(v == 0, z >= 1), c >= k,
                  If(Or(And(v == 1, z >= 2), v >= 2), c + 1 >= k, True))

    @staticmethod
    def acc_es_ge(c, v, z, k):
        """acc_es(F) >= k, con acc_es de TEOREMA_R_ES, §1."""
        return If(And(v == 0, z >= 1), c >= k,
                  If(Or(And(v == 0, z == 0), And(v == 1, z == 1)), True, c + 1 >= k))

    # ------------------------------------------------------------ hipótesis
    def R(self, F):
        c, v, z = F
        tau = self.V3 - c
        fin, val = self.O('N', tau)
        return And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == self.m,
                   c <= self.V3, v <= self.V,
                   self.acc_ge(c, v, z, zmin(self.M, tau)),
                   fin, self.D - z >= 0, self.D - z >= val - 2 * self.H)

    def Rp(self, F):
        c, v, z = F
        tau = self.V3 - c
        N = self.N
        return And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == self.m,
                   c <= self.V3, v <= self.V, tau <= N,
                   self.D - z == zmax(0, N - tau - 2 * self.H),
                   self.acc_ge(c, v, z, zmin(1, tau)))

    def _pstar(self, Cs, Hs, Vs, ts):
        return Implies(And(Hs == 0, Vs == 0, ts >= 1),
                       And(Cs >= 1, Implies(self.p == 2, (self.m - 2 * Cs) % 3 != 2)))

    def Res(self, F, Z):
        c, v, z = F
        s, h, nu = Z
        x = self.m - 2 * s - h - nu
        x3 = x / 3
        Cs, Hs, Vs = self.C - 1 - s, self.H - h, self.V + 1 - v - nu
        ts = self.V3 - c - 2 * x3
        fin, val = self.O('N-2', ts)
        return And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == self.m - 2,
                   Or(nu == 0, nu == 2), s >= 1, h >= 0, x >= 0, x % 3 == 0,
                   Cs >= 0, Hs >= 0, Vs >= 0, ts >= 0,
                   fin, self.D - z >= 0, self.D - z >= val - 2 * Hs,
                   self.acc_es_ge(c, v, z, x3),
                   self._pstar(Cs, Hs, Vs, ts))

    def Rew(self, F, Z):
        c, v, z = F
        s, h, nu = Z
        x = self.m - 2 * s - h - nu
        x3 = x / 3
        Cs, Hs, Vs = self.C - s, self.H - 1 - h, self.V - v - nu
        ts = self.V3 - c - 2 * x3
        fin, val = self.O('N-2', ts)
        return And(c >= 0, v >= 0, z >= 0, 3 * c + 2 * v + z == self.m,
                   Or(nu == 0, nu == 2), s >= 0, h >= 1, x >= 0, x % 3 == 0,
                   Cs >= 0, Hs >= 0, Vs >= 0, ts >= 0,
                   fin, self.D + 2 - z >= 0, self.D + 2 - z >= val - 2 * Hs,
                   self.acc_ge(c, v, z, x3),
                   self._pstar(Cs, Hs, Vs, ts))

    # ------------------------------------------------------------ candidatos
    def candidatos(self):
        """Lista (fila, tipo, F, Z) con expresiones z3, en el orden de la tabla."""
        M, V, V3, C, H, D, m, N, r = (self.M, self.V, self.V3, self.C, self.H, self.D,
                                      self.m, self.N, self.r)
        dR = self.dR
        c0 = zmin(V3, M)
        out = [(1, 'R', (c0, 0, m - 3 * c0), None),
               (2, 'R', (c0, 1, m - 3 * c0 - 2), None)]
        v3 = zmin(V, (m - 3 * c0 + 3) / 2)
        out.append((3, 'R', (c0 - 1, v3, m - 3 * (c0 - 1) - 2 * v3), None))
        c4 = dR + 1
        v4 = zmin(V, (m - 3 * dR - 3) / 2)
        out.append((4, "R'", (c4, v4, m - 3 * c4 - 2 * v4), None))
        v5 = zmin(V, (m - 3 * c0) / 2)
        out.append((5, "R'", (c0, v5, m - 3 * c0 - 2 * v5), None))
        out.append((6, "R'", (c0, v5 - 1, m - 3 * c0 - 2 * (v5 - 1)), None))
        if r in (1, 2):
            if r == 1:
                Fes, Few = (M - 1, 1, 0), (M, 0, 1)
            else:
                Fes, Few = (M, 0, 0), (M, 0, 2)
            c = Fes[0]
            y0 = zmin(M, (V3 - c) / 2)
            y1 = zmin(M, (V3 - c - N + 2 + D + 2 * H) / 2)
            for fila, y in ((7, y0), (8, y1), (9, y1 - 1)):
                Ry = m - 3 * y
                sy = zmin(C - 1, Ry / 2)
                out.append((fila, 'R-es', Fes, (sy, Ry - 2 * sy, 0)))
            y = zmin(M, (V3 - M) / 2)
            out.append((10, 'R-ew', Few, (0, m - 3 * y, 0)))
        return out

    def sirve(self, cand):
        fila, tipo, F, Z = cand
        if tipo == 'R':
            return self.R(F)
        if tipo == "R'":
            return self.Rp(F)
        if tipo == 'R-es':
            return self.Res(F, Z)
        return self.Rew(F, Z)

    def caso(self, nombre):
        if nombre == 'A':
            return Or(self.V >= 2, self.D >= 2)
        _, v0, d0 = nombre
        return And(self.V == v0, self.D == d0)


CASOS = ['A'] + [('B', v0, d0) for v0 in (0, 1) for d0 in (0, 1)]


def nombre_caso(r, caso):
    if caso == 'A':
        return 'r=%d A' % r
    return 'r=%d B V=%d D=%d' % (r, caso[1], caso[2])


def resolver(r, caso, filas=None, quitar_hechos=(), con_m5=True, extra=(), timeout_ms=None):
    cod = Codificacion(r)
    s = Solver()
    if timeout_ms:
        s.set('timeout', timeout_ms)
    for nombre, f in cod.hechos(con_m5):
        if nombre not in quitar_hechos:
            s.add(f)
    s.add(cod.caso(caso))
    for e in extra:
        s.add(e(cod))
    cands = [c for c in cod.candidatos() if filas is None or c[0] in filas]
    s.add(Not(Or([cod.sirve(c) for c in cands]))) if cands else None
    t = time.time()
    res = s.check()
    dt = time.time() - t
    mod = s.model() if res == sat else None
    return res, dt, mod, cod


def testigo(mod, cod):
    ev = lambda e: mod.eval(e, model_completion=True).as_long()
    p, M = ev(cod.p), ev(cod.M)
    n, m = 2 * p + 1, 3 * M + cod.r
    vec = (n, m, ev(cod.H), ev(cod.C), ev(cod.V), ev(cod.V3))
    return vec, ev(cod.P), p * M, ev(cod.T), ev(cod.D)


def modo_teorema(con_m5=True):
    total = 0.0
    for r in (0, 1, 2):
        for caso in CASOS:
            res, dt, mod, cod = resolver(r, caso, con_m5=con_m5)
            total += dt
            linea = '%-18s %-6s %7.1f s' % (nombre_caso(r, caso), res, dt)
            if res == sat:
                linea += '  testigo %s' % (testigo(mod, cod),)
            print(linea, flush=True)
    print('tiempo total %.1f s' % total)


def modo_vacuidad():
    for r in (0, 1, 2):
        for caso in CASOS:
            cod = Codificacion(r)
            s = Solver()
            for _, f in cod.hechos():
                s.add(f)
            s.add(cod.caso(caso))
            res_libre = s.check()
            # P = pM con p fijo
            hallado = None
            for p0 in range(2, 9):
                s.push()
                s.add(cod.p == p0, cod.P == p0 * cod.M)
                if s.check() == sat:
                    mod = s.model()
                    hallado = testigo(mod, cod)
                    s.pop()
                    break
                s.pop()
            print('%-18s P libre: %-5s  P = pM: %s' % (nombre_caso(r, caso), res_libre, hallado), flush=True)


def modo_hechos():
    for r in (0, 1, 2):
        nombres = [nm for nm, _ in Codificacion(r).hechos()]
        for quitar in nombres:
            res_casos = []
            for caso in CASOS:
                res, dt, mod, cod = resolver(r, caso, quitar_hechos=(quitar,), timeout_ms=600000)
                tag = str(res)
                if res == sat:
                    vec, P, pM, T, D = testigo(mod, cod)
                    tag += '%s%s' % (vec, '' if P == pM else ' P!=pM')
                res_casos.append(tag)
            sats = [(CASOS[i], t) for i, t in enumerate(res_casos) if not t.startswith('unsat')]
            print('r=%d sin %-16s %s' % (r, quitar, 'unsat en los 5 casos' if not sats else sats), flush=True)


def testigo_pM(r, caso, filas, pmax=10):
    """Busca un testigo sat con P = pM exacto, p fijo."""
    for p0 in range(2, pmax + 1):
        res, dt, mod, cod = resolver(r, caso, filas=filas,
                                     extra=(lambda c, p0=p0: c.p == p0,
                                            lambda c, p0=p0: c.P == p0 * c.M),
                                     timeout_ms=300000)
        if res == sat:
            return testigo(mod, cod)
    return None


def modo_filas(pmax=10):
    todas = list(range(1, 11))
    for quitar in todas:
        filas = [f for f in todas if f != quitar]
        out = []
        for r in (0, 1, 2):
            if r == 0 and quitar >= 7:
                continue
            for caso in CASOS:
                res, dt, mod, cod = resolver(r, caso, filas=filas, timeout_ms=600000)
                if res == sat:
                    vec, P, pM, T, D = testigo(mod, cod)
                    w = testigo_pM(r, caso, filas, pmax)
                    out.append((nombre_caso(r, caso), vec, 'P=pM' if P == pM else 'P!=pM', 'testigo con P=pM: %s' % (w,)))
                elif res != unsat:
                    out.append((nombre_caso(r, caso), str(res)))
        print('sin la fila %2d: %s' % (quitar, out if out else 'unsat en todos los casos'), flush=True)


def modo_p_fijo(pmax):
    for p0 in range(2, pmax + 1):
        res_all = []
        for r in (0, 1, 2):
            for caso in CASOS:
                res, dt, mod, cod = resolver(r, caso, extra=(lambda c, p0=p0: c.p == p0,
                                                            lambda c, p0=p0: c.P == p0 * c.M),
                                             timeout_ms=600000)
                res_all.append(str(res))
        print('p = %2d (n = %2d): %s' % (p0, 2 * p0 + 1,
              'unsat en los 15' if all(x == 'unsat' for x in res_all) else res_all), flush=True)


def modo_subfamilias():
    """Prueba quitar pares de filas. Informa los pares que sobran juntos."""
    import itertools
    todas = list(range(1, 11))
    for a, b in itertools.combinations(todas, 2):
        filas = [f for f in todas if f not in (a, b)]
        ok = True
        for r in (0, 1, 2):
            for caso in CASOS:
                res, dt, mod, cod = resolver(r, caso, filas=filas, timeout_ms=300000)
                if res != unsat:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            print('sobran juntas las filas', a, b, flush=True)
    print('fin de subfamilias')


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'teorema':
        modo_teorema()
    elif modo == 'sin_m5':
        modo_teorema(con_m5=False)
    elif modo == 'vacuidad':
        modo_vacuidad()
    elif modo == 'hechos':
        modo_hechos()
    elif modo == 'filas':
        modo_filas()
    elif modo == 'p_fijo':
        modo_p_fijo(int(sys.argv[2]))
    elif modo == 'subfamilias':
        modo_subfamilias()
