"""Punto 4: codificación z3 propia del Teorema m par.

Sale del texto de TEOREMA_R_ES.md, §1 (R-es y R-ew), de la regla de O de TEOREMA_PAR, §1,
y de la tabla de candidatos de TEOREMA_PAR, §2. No copia la codificación del autor.

Parámetros: p, M, H, C, V, V3, T, D (la holgura Delta) y P (en lugar de p*M).
Con r fijo (r = 2 en a1, r = 1 en a2) vale m = 3M + r, n = 2p + 1 y:
  n*m = 6P + 2pr + 3M + r,  p*m = 3P + pr,  n*(M - 1) = 2P + M - 2p - 1,
  K = N - 2 = 2p - 2,  K*M = 2P - 2M,  K*(M - 1) = 2P - 2M - 2p + 2.

Uso:
  python3 z3_par.py teorema      # decide a1 y a2 con todos los hechos
  python3 z3_par.py ablacion     # quita un hecho por vez
  python3 z3_par.py candidatos   # quita una fila, un valor de y o un valor de s por vez
  python3 z3_par.py p_fijo PMAX  # fija p = 2..PMAX y P = p*M (sin relajación)
  python3 z3_par.py vacuidad     # los hechos solos son satisfacibles
  python3 z3_par.py minimo       # subfamilias de candidatos
  python3 z3_par.py solo_ds      # solo candidatos que dan una solución de DS′
"""
import sys
import z3



def If(c, a, b):
    return z3.If(c, a, b)


def Min(a, b):
    return z3.If(a <= b, a, b)


def Max(a, b):
    return z3.If(a >= b, a, b)


class Param:
    """Los parámetros simbólicos, o concretos si se pasan enteros."""

    def __init__(self, caso, valores=None, r=None):
        nombres = ['p', 'M', 'H', 'C', 'V', 'V3', 'T', 'D', 'P']
        self.caso = caso
        self.r = r if r is not None else (2 if caso == 'a1' else 1)
        for nom in nombres:
            if valores is not None and nom in valores:
                setattr(self, nom, z3.IntVal(valores[nom]))
            else:
                setattr(self, nom, z3.Int(nom))
        p, M, P, r = self.p, self.M, self.P, self.r
        self.n = 2 * p + 1
        self.m = 3 * M + r
        self.nm = 6 * P + 2 * p * r + 3 * M + r
        self.pm = 3 * P + p * r
        self.n_Mm1 = 2 * P + M - 2 * p - 1
        self.KM = 2 * P - 2 * M
        self.K_Mm1 = 2 * P - 2 * M - 2 * p + 2


def O_z3(q, tau):
    """Regla de la §1 con K = N - 2. Devuelve (finito, valor)."""
    impar = q.M % 2 == 1
    fin = If(impar, tau <= q.KM, tau + tau % 2 <= q.KM)
    val = If(impar, Max(tau % 2, tau - q.K_Mm1), tau % 2)
    return fin, val


def acc_z3(c, v, z):
    """TEOREMA_R, §1. Devuelve (infinito, valor)."""
    inf = z3.Or(z3.And(v == 0, z == 0), z3.And(v == 1, z <= 1))
    val = If(z3.And(v == 0, z >= 1), c, c + 1)
    return inf, val


def acc_es_z3(c, v, z):
    """TEOREMA_R_ES, §1. Devuelve (infinito, valor)."""
    inf = z3.Or(z3.And(v == 0, z == 0), z3.And(v == 1, z == 1))
    val = If(z3.And(v == 0, z >= 1), c, c + 1)
    return inf, val


def cumple_z3(q, modo, F, Z):
    """La hipótesis R-es o R-ew para (F, Z*) dados, escrita desde TEOREMA_R_ES, §1."""
    c, v, z = F
    s, h, nu = Z
    m = q.m
    x = m - 2 * s - h - nu
    xq = x / 3
    cond = [c >= 0, v >= 0, z >= 0, x >= 0, x % 3 == 0, z3.Or(nu == 0, nu == 2)]
    if modo == 'es':
        cond += [3 * c + 2 * v + z == m - 2, s >= 1, h >= 0]
        Cs, Hs, Vs = q.C - 1 - s, q.H - h, q.V + 1 - v - nu
        holg = q.D - z
        inf, val = acc_es_z3(c, v, z)
    else:
        cond += [3 * c + 2 * v + z == m, s >= 0, h >= 1]
        Cs, Hs, Vs = q.C - s, q.H - 1 - h, q.V - v - nu
        holg = q.D + 2 - z
        inf, val = acc_z3(c, v, z)
    ts = q.V3 - c - 2 * xq
    cond += [Cs >= 0, Hs >= 0, Vs >= 0, ts >= 0]
    cond.append(z3.Or(inf, xq <= val))                      # (F*)
    fin, o = O_z3(q, ts)
    cond += [fin, holg >= 0, holg >= o - 2 * Hs]            # (E*)
    cinco = q.p == 2
    cond.append(z3.Implies(z3.And(Hs == 0, Vs == 0, ts >= 1),   # (P*)
                           z3.And(Cs >= 1, z3.Implies(cinco, (m - 2 * Cs) % 3 != 2))))
    return z3.And(cond)


def filas_tabla(q):
    M = q.M
    if q.caso == 'a1':
        return [('es', (M, 0, 0), M), ('ew', (M, 0, 2), M)]
    return [('es', (M - 1, 1, 0), M - 1), ('ew', (M, 0, 1), M), ('ew', (M - 1, 1, 2), M)]


def candidatos_z3(q, quitar_fila=None, quitar_y=None, quitar_s=None,
                  ys=(0, 1, 2), es_idx=range(6), ew_idx=range(4), solo_ds=False):
    """Lista de fórmulas, una por candidato de la tabla de la §2.
    ys, es_idx y ew_idx eligen una subfamilia: desplazamientos de y y opciones de s."""
    out = []
    for i, (modo, F, ymax) in enumerate(filas_tabla(q)):
        if i == quitar_fila:
            continue
        c = F[0]
        yF = Min(ymax, (q.V3 - c) / 2)
        for j, y in enumerate((yF, yF - 1, yF - 2)):
            if j == quitar_y or j not in ys:
                continue
            R = q.m - 3 * y
            if modo == 'es':
                s0 = Min(q.C - 1, R / 2)
                ss = [s0, s0 - 1, s0 - 2, 1, 2, 3]
                idx = es_idx
            else:
                s1 = Min(q.C, (R - 1) / 2)
                ss = [0, 1, 2, s1]
                idx = ew_idx
            for k, s in enumerate(ss):
                if quitar_s is not None and (modo, k) == quitar_s:
                    continue
                if k not in idx:
                    continue
                f = cumple_z3(q, modo, F, (s, R - 2 * s, 0))
                if solo_ds and modo == 'es':
                    f = z3.And(f, R - 2 * s <= 1)   # h* <= 1: solución de DS′
                out.append(z3.And(y >= 0, f))
    return out


def hechos(q, quitar=()):
    """Hechos del modelo por punto. Cada uno tiene nombre para la ablación."""
    h = {}
    h['basicos'] = z3.And(q.p >= 2, q.M >= 1, q.C >= 1, q.H >= 0, q.V >= 0, q.V3 >= 1,
                          q.T >= 0, q.T <= q.n)
    h['D>=0'] = q.D >= 0
    h['identidad'] = 4 * q.C + 2 * q.H + 2 * q.V + 3 * q.V3 + q.D == q.nm
    h['H2'] = 2 * q.C + q.H <= q.pm
    h['H5'] = q.V3 <= q.n_Mm1 + q.T
    h['P>=2M'] = q.P >= 2 * q.M
    h['P>=p'] = q.P >= q.p
    h['(p-2)(M-1)>=0'] = q.P - q.p - 2 * q.M + 2 >= 0
    if q.caso == 'a1':
        h['caso'] = z3.And(q.M % 2 == 0, q.V == 0, q.D <= 1, q.V3 >= q.M)
    else:
        h['caso'] = z3.And(q.M % 2 == 1, q.V <= 1, q.D == 0, q.V3 >= q.M)
        h['T<=2H+D'] = q.T <= 2 * q.H + q.D
        h['T<=n-2'] = q.T <= q.n - 2
    return [f for k, f in h.items() if k not in quitar], list(h.keys())


def decidir(caso, quitar=(), extra=(), cand_kw=None, tope_ms=600000):
    q = Param(caso)
    hs, _ = hechos(q, quitar)
    s = z3.Solver()
    s.set('timeout', tope_ms)
    s.add(*hs)
    s.add(*extra(q) if extra else [])
    s.add(z3.Not(z3.Or(candidatos_z3(q, **(cand_kw or {})))))
    res = s.check()
    modelo = None
    if res == z3.sat:
        mo = s.model()
        modelo = {k: mo.eval(getattr(q, k), model_completion=True).as_long()
                  for k in ['p', 'M', 'H', 'C', 'V', 'V3', 'T', 'D', 'P']}
    return res, modelo


def vector_de(caso, mo):
    r = 2 if caso == 'a1' else 1
    n = 2 * mo['p'] + 1
    m = 3 * mo['M'] + r
    return (n, m, mo['H'], mo['C'], mo['V'], mo['V3'])


def main():
    modo = sys.argv[1]
    if modo == 'teorema':
        for caso in ('a1', 'a2'):
            res, mo = decidir(caso)
            print('caso', caso, 'negación:', res, mo if mo else '', flush=True)
    elif modo == 'ablacion':
        for caso in ('a1', 'a2'):
            _, nombres = hechos(Param(caso))
            for nom in nombres:
                if nom in ('caso', 'identidad', 'basicos'):
                    continue
                res, mo = decidir(caso, quitar=(nom,))
                extra = ''
                if mo:
                    pM = mo['p'] * mo['M']
                    extra = 'modelo %s; P = pM: %s; vector %s' % (mo, mo['P'] == pM, vector_de(caso, mo))
                print('caso', caso, 'sin', nom, ':', res, extra, flush=True)
            if caso == 'a1':
                # (H1) en lugar de (H5): V3 <= nM = 2P + M
                res, mo = decidir(caso, quitar=('H5',), extra=lambda q: [q.V3 <= 2 * q.P + q.M])
                print('caso', caso, 'con (H1) en lugar de (H5):', res, mo or '', flush=True)
            # sin las tres cotas de P: P solo >= 0
            res, mo = decidir(caso, quitar=('P>=2M', 'P>=p', '(p-2)(M-1)>=0'),
                              extra=lambda q: [q.P >= 0])
            print('caso', caso, 'sin las tres cotas de P (solo P >= 0):', res, mo or '', flush=True)
            # p = 1 (n = 3), fuera del enunciado
            res, mo = decidir(caso, quitar=('basicos',),
                              extra=lambda q: [q.p >= 1, q.M >= 1, q.C >= 1, q.H >= 0, q.V >= 0,
                                               q.V3 >= 1, q.T >= 0, q.T <= q.n])
            print('caso', caso, 'con p >= 1 (admite n = 3):', res, mo or '', flush=True)
    elif modo == 'candidatos':
        for caso in ('a1', 'a2'):
            filas = filas_tabla(Param(caso))
            for i in range(len(filas)):
                res, mo = decidir(caso, cand_kw={'quitar_fila': i})
                print('caso', caso, 'sin la fila', i, filas[i][0], ':', res, mo or '', flush=True)
            for j in range(3):
                res, mo = decidir(caso, cand_kw={'quitar_y': j})
                print('caso', caso, 'sin y = y_F -', j, ':', res, mo or '', flush=True)
            for md, k in [('es', k) for k in range(6)] + [('ew', k) for k in range(4)]:
                res, mo = decidir(caso, cand_kw={'quitar_s': (md, k)})
                print('caso', caso, 'sin la opción de s número', k, 'de', md, ':', res, mo or '', flush=True)
    elif modo == 'vacuidad':
        # Los hechos solos deben ser satisfacibles: si no, unsat no diría nada.
        for caso in ('a1', 'a2'):
            for p in (2, 3, 4):
                q = Param(caso)
                hs, _ = hechos(q)
                s = z3.Solver()
                s.add(*hs)
                s.add(q.p == p, q.P == p * q.M)
                res = s.check()
                mo = None
                if res == z3.sat:
                    mo = {k: s.model().eval(getattr(q, k), model_completion=True).as_long()
                          for k in ['p', 'M', 'H', 'C', 'V', 'V3', 'T', 'D', 'P']}
                print('caso', caso, 'p', p, 'hechos solos con P = pM:', res,
                      'vector', vector_de(caso, mo) if mo else '', flush=True)
    elif modo == 'minimo':
        familias = [
            ('y en {y_F, y_F-1}; es: s_0; ew: 0, 1, 2, s_1', dict(ys=(0, 1), es_idx=(0,), ew_idx=(0, 1, 2, 3))),
            ('y en {y_F, y_F-1}; es: s_0; ew: 0, s_1', dict(ys=(0, 1), es_idx=(0,), ew_idx=(0, 3))),
            ('y en {y_F, y_F-1}; es: s_0; ew: s_1', dict(ys=(0, 1), es_idx=(0,), ew_idx=(3,))),
            ('y en {y_F, y_F-1}; es: s_0; ew: 0', dict(ys=(0, 1), es_idx=(0,), ew_idx=(0,))),
            ('y en {y_F, y_F-1}; es: s_0; ew: 0, 1', dict(ys=(0, 1), es_idx=(0,), ew_idx=(0, 1))),
            ('y en {y_F}; es: s_0; ew: 0, 1, 2, s_1', dict(ys=(0,), es_idx=(0,), ew_idx=(0, 1, 2, 3))),
        ]
        for caso in ('a1', 'a2'):
            for nombre, kw in familias:
                res, mo = decidir(caso, cand_kw=kw)
                print('caso', caso, 'familia', nombre, ':', res, mo or '', flush=True)
    elif modo == 'solo_ds':
        # Candidatos que dan una solución de DS′: R-ew, o R-es con h* <= 1 (TEOREMA_R_ES, §1).
        for caso in ('a1', 'a2'):
            res, mo = decidir(caso, cand_kw={'solo_ds': True})
            print('caso', caso, 'solo candidatos con solución de DS′:', res, mo or '', flush=True)
    elif modo == 'p_fijo':
        pmax = int(sys.argv[2])
        for caso in ('a1', 'a2'):
            for p in range(2, pmax + 1):
                res, mo = decidir(caso, quitar=('P>=2M', 'P>=p', '(p-2)(M-1)>=0'),
                                  extra=lambda q, p=p: [q.p == p, q.P == p * q.M])
                print('caso', caso, 'p', p, ':', res, mo or '', flush=True)


if __name__ == '__main__':
    main()
