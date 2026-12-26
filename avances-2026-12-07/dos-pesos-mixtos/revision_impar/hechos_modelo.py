"""Hechos (N1) a (N3), (H1), (H4) a (H7) y T <= n en el modelo por punto.

El modelo es barrido.factible. Aquí se copian sus restricciones para leer la
solución por punto. T cuenta los puntos de Q con t_q = M.

Modos:
  simbolico nmin nmax mmax
      Para cada (n, m) con m impar >= 5, deja H, C, V, V3 libres, con C >= 1,
      V3 >= 1 y delta > p. Pide a z3 una solución por punto que viole algún hecho.
      unsat prueba los hechos para todo vector del modelo con ese (n, m).
  vectores nmin nmax mmax
      Recorre el conjunto relajado (lib_impar.relajados). Para cada vector compara
      la copia con barrido.factible. En los del modelo pide una solución que viole
      algún hecho que usa T.
  relajacion
      Controla los hechos de P con P = pM, y M >= 2 con r = 1.
"""
import sys
import os
import z3
from z3 import Int, Sum, If, Or, And, Solver, sat, unsat

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'busquedas_cuadrados'))
from lib_impar import relajados, holgura


def empaque(m):
    v = (m * ((m - 1) // 2)) // 3
    if m % 6 == 5:
        v -= 1
    return max(v, 0)


def restricciones(s, n, m, H, C, V, V3):
    """Copia de barrido.factible. H, C, V, V3 pueden ser enteros o variables z3."""
    s.add(H + C <= n * (n - 1) // 2)
    s.add(C + V + 3 * V3 <= m * (m - 1) // 2)
    s.add(2 * H + 4 * C + 2 * V + 3 * V3 <= n * m)
    s.add(V3 <= empaque(m))
    hq = [Int('hq%d' % k) for k in range(n)]
    cq = [Int('cq%d' % k) for k in range(n)]
    vq = [Int('vq%d' % k) for k in range(n)]
    tq = [Int('tq%d' % k) for k in range(n)]
    for k in range(n):
        s.add(hq[k] >= 0, cq[k] >= 0, vq[k] >= 0, tq[k] >= 0)
        s.add(hq[k] + 2 * cq[k] + 2 * vq[k] + 3 * tq[k] <= m)
        s.add(cq[k] <= C, hq[k] <= H, hq[k] + cq[k] <= n - 1)
    s.add(Sum(hq) == 2 * H, Sum(cq) == 2 * C, Sum(vq) == V, Sum(tq) == V3)
    ht = [Int('ht%d' % k) for k in range(m)]
    ct = [Int('ct%d' % k) for k in range(m)]
    vt = [Int('vt%d' % k) for k in range(m)]
    tt = [Int('tt%d' % k) for k in range(m)]
    for k in range(m):
        s.add(ht[k] >= 0, ct[k] >= 0, vt[k] >= 0, tt[k] >= 0)
        s.add(2 * ht[k] + 2 * ct[k] + vt[k] + tt[k] <= n)
        s.add(vt[k] + ct[k] + 2 * tt[k] <= m - 1)
    s.add(Sum(ht) == H, Sum(ct) == 2 * C, Sum(vt) == 2 * V, Sum(tt) == 3 * V3)
    return hq, cq, vq, tq


def negacion_hechos(n, m, H, C, V, V3, cq, tq):
    """Disyunción de las negaciones de los hechos. Devuelve (lista con nombre, T)."""
    p, mu, M, r = (n - 1) // 2, (m - 1) // 2, m // 3, m % 3
    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    T = Sum([If(t == M, 1, 0) for t in tq])
    dos_c = Sum([If(c >= 1, 1, 0) for c in cq])
    neg = [('N1', D < 0),
           ('N2', V + V3 > n * mu - 2 * C),
           ('N3', 2 * C + H > p * m),
           ('H1', Or([t > M for t in tq])),
           ('H4', dos_c < 2),
           ('H5', V3 > n * (M - 1) + T),
           ('T<=n', T > n)]
    if r == 1:
        neg += [('H6: T<=2H+D', T > 2 * H + D), ('H6: T<=n-2', T > n - 2)]
    if r == 0:
        neg += [('H7: T<=n-2', T > n - 2)]
    return neg, T


def modo_simbolico(nmin, nmax, mmax):
    for n in range(nmin, nmax + 1, 2):
        p = (n - 1) // 2
        for m in range(5, mmax + 1, 2):
            mu = (m - 1) // 2
            H, C, V, V3 = Int('H'), Int('C'), Int('V'), Int('V3')
            res_hechos = []
            neg_names = None
            # un llamado por hecho: más claro y más rápido que la disyunción
            s0 = Solver()
            s0.add(H >= 0, V >= 0, C >= 1, V3 >= 1, C <= p * mu - p)   # delta > p
            hq, cq, vq, tq = restricciones(s0, n, m, H, C, V, V3)
            vacio = s0.check()
            neg, T = negacion_hechos(n, m, H, C, V, V3, cq, tq)
            for nombre, f in neg:
                s0.push()
                s0.add(f)
                res = s0.check()
                s0.pop()
                res_hechos.append('%s:%s' % (nombre, res))
            print('n=%d m=%d modelo con delta>p: %s | %s' % (n, m, vacio, ' '.join(res_hechos)), flush=True)


def modo_vectores(nmin, nmax, mmax):
    from barrido import factible
    tot = en_modelo = dif = viol = 0
    for n in range(nmin, nmax + 1, 2):
        for m in range(5, mmax + 1, 2):
            k_mod = 0
            for vec in relajados(n, m):
                tot += 1
                _, _, H, C, V, V3 = vec
                s = Solver()
                hq, cq, vq, tq = restricciones(s, n, m, H, C, V, V3)
                mio = s.check() == sat
                if mio != factible(*vec):
                    dif += 1
                    print('DIF copia/factible', vec)
                if not mio:
                    continue
                en_modelo += 1
                k_mod += 1
                neg, T = negacion_hechos(n, m, H, C, V, V3, cq, tq)
                s.add(Or([f for _, f in neg]))
                if s.check() != unsat:
                    viol += 1
                    print('VIOLA', vec)
            print('n=%d m=%d vectores del modelo %d' % (n, m, k_mod), flush=True)
    print('relajados', tot, 'en el modelo', en_modelo, 'diferencias con factible', dif,
          'vectores con una solución que viola un hecho', viol)


def modo_relajacion():
    malos = 0
    for p in range(2, 301):
        for M in range(1, 301):
            P = p * M
            ok = P >= 2 * M and P >= p and P - p - 2 * M + 2 >= 0
            if M % 2 == 0:
                ok = ok and P - 2 * p - 2 * M + 4 >= 0
            malos += not ok
    print('P = pM, 2 <= p <= 300, 1 <= M <= 300 (M par para el cuarto hecho): fallas', malos)
    # r = 1 y m >= 5 impar dan M par y M >= 2
    falla_M = [m for m in range(5, 2001, 2) if m % 3 == 1 and not (m // 3 >= 2 and (m // 3) % 2 == 0)]
    print('m impar en [5, 2000] con r = 1 y M impar o M < 2:', falla_M)
    falla_par = [m for m in range(5, 2001, 2) if (m % 3 == 1) != ((m // 3) % 2 == 0)]
    print('m impar en [5, 2000] donde falla "r = 1 si y solo si M par":', falla_par)


def modo_r2(nmax, mmax):
    """Con r = 2: busca vectores del modelo con delta > p donde toda solución tiene T >= n - 1.

    Basta V3 > n(M - 1) + n - 2, pues (H5) da entonces T >= n - 1.
    """
    for n in range(5, nmax + 1, 2):
        p = (n - 1) // 2
        for m in range(5, mmax + 1, 2):
            if m % 3 != 2:
                continue
            mu, M = (m - 1) // 2, m // 3
            H, C, V, V3 = Int('H'), Int('C'), Int('V'), Int('V3')
            s = Solver()
            s.add(H >= 0, V >= 0, C >= 1, V3 >= 1, C <= p * mu - p)
            restricciones(s, n, m, H, C, V, V3)
            s.add(V3 > n * (M - 1) + n - 2)
            res = s.check()
            ej = None
            if res == sat:
                md = s.model()
                ej = (n, m) + tuple(md.eval(x).as_long() for x in (H, C, V, V3))
            print('r=2 n=%d m=%d: vector con T >= n-1 forzado: %s %s' % (n, m, res, ej if ej else ''), flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'simbolico':
        modo_simbolico(*map(int, sys.argv[2:5]))
    elif modo == 'vectores':
        modo_vectores(*map(int, sys.argv[2:5]))
    elif modo == 'relajacion':
        modo_relajacion()
    elif modo == 'r2':
        modo_r2(*map(int, sys.argv[2:4]))
