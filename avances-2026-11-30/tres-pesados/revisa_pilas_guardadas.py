"""Revision independiente de las pilas reales guardadas en planos_orbitas_q<q>.txt.

No usa el codigo de busqueda. Para cada pila controla:
  1. cada piso borra un punto fuera de L_0 y sus clases son exactamente las clases geometricas
     (puntos vivos sobre una misma recta por el punto borrado), con al menos dos clases;
  2. al final quedan exactamente los puntos de L_0;
  3. ventana del Lema 4 para todo peso a >= 1 (tres pesados, resto 1), leida en los coeficientes;
  4. Lema 4 numerico para todos los pesos de la grilla [1, 6]^3.
Uso: python3 revisa_pilas_guardadas.py q [q ...]"""
import os, sys, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(BASE, 'avances-2026-11-30', 'punto-arriba'))
from caza_pg import pg_puntos, rectas_de      # noqa: E402


def leer(q):
    pilas, act = [], None
    for linea in open(os.path.join(AQUI, 'planos_orbitas_q%d.txt' % q)):
        linea = linea.strip()
        if linea.startswith('#'):
            H = eval(linea.split('H=')[1].split(' L0=')[0])
            L0 = eval(linea.split('L0=')[1])
            act = dict(H=H, L0=L0, pisos=[], titulo=linea)
            pilas.append(act)
        elif linea:
            qq, resto = linea.split(':')
            clases = [tuple(int(x) for x in c.split()) for c in resto.split('|')]
            act['pisos'].append((int(qq), clases))
    return pilas


def forma(S, H):
    f = [0, 0, 0, 0]
    for p in S:
        if p in H:
            f[1 + H.index(p)] += 1
        else:
            f[0] += 1
    return f


def no_neg(f):
    return all(c >= 0 for c in f[1:]) and f[0] + sum(f[1:]) >= 0


def revisa(q, pila):
    P = pg_puntos(q)
    L = rectas_de(P, q)
    m = len(P)
    recta = {}
    for R in L:
        for a, b in itertools.combinations(R, 2):
            recta[(a, b)] = recta[(b, a)] = frozenset(R)
    H, L0 = pila['H'], set(pila['L0'])
    S = set(range(m))
    previo = None
    for qq, clases in pila['pisos']:
        if qq not in S or qq in L0:
            return 'punto borrado invalido'
        geo = {}
        for p in S - {qq}:
            geo.setdefault(recta[(qq, p)], set()).add(p)
        if sorted(sorted(c) for c in geo.values()) != sorted(sorted(c) for c in clases) or len(clases) < 2:
            return 'clases no geometricas'
        cortes, acc = [], [0, 0, 0, 0]
        for c in clases[:-1]:
            acc = [x + y for x, y in zip(acc, forma(c, H))]
            cortes.append(acc)
        if previo is not None:
            tau = forma([qq], H)
            for lp in cortes:
                if not any(no_neg([x - y for x, y in zip(l, lp)]) and
                           no_neg([t - (x - y) for t, x, y in zip(tau, l, lp)]) for l in previo):
                    return 'ventana simbolica'
        previo = cortes
        S.discard(qq)
    if S != L0:
        return 'no termina en L_0'
    for a in itertools.product(range(1, 7), repeat=3):
        w = [1] * m
        for h, x in zip(H, a):
            w[h] = x
        prev = None
        for qq, clases in pila['pisos']:
            comp = [sum(w[p] for p in c) for c in clases]
            cs, s = [], 0
            for x in comp[:-1]:
                s += x
                cs.append(s)
            if prev is not None:
                if not all(any(lp <= l <= lp + w[qq] for l in prev) for lp in cs):
                    return 'Lema 4 numerico en %s' % (a,)
            prev = cs
    return 'ok'


if __name__ == '__main__':
    for q in (int(x) for x in sys.argv[1:]):
        for pila in leer(q):
            print(pila['titulo'], '->', revisa(q, pila), '| pisos:', len(pila['pisos']))
