"""Contraejemplo al Lema DS' para n impar: (n, m, H, C, V, V3) = (5, 11, 0, 10, 0, 5).

1. Arma un espacio lineal con esas cuentas y lo verifica.
2. Confirma con z3 que DS' no tiene solución (ds_prima.resolver2).
3. Busca patrones válidos para todo w >= a (unif), con y sin la unidad de G_Q.
4. Busca cuadrículas de un peso (grid) para varias razones w/a:
   sin unidades, con la unidad de G_Q y con unidades de G_T en la última columna.

Q = q1..q5. T = t0 y u_k, u'_k para k = 1..5.
Rectas (1,3): {q_k, t0, u_k, u'_k}. Un cuadrado por par {i, j} de Q.
Los cuadrados salen de una casi 1-factorización de K5.

Uso: python3 contraejemplo_5_11.py [SEGUNDOS_POR_BUSQUEDA]
"""
import os
import signal
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), 'busquedas_cuadrados'))
from itertools import combinations

N = {1: [(2, 5), (3, 4)], 2: [(1, 3), (4, 5)], 3: [(1, 5), (2, 4)],
     4: [(1, 2), (3, 5)], 5: [(1, 4), (2, 3)]}


def emparejamientos(resto):
    a = min(resto)
    otros = [x for x in resto if x != a]
    sal = []
    for b in otros:
        c, d = [x for x in otros if x != b]
        sal.append(frozenset([frozenset((a, b)), frozenset((c, d))]))
    return sal


def construir():
    usa = {}
    for k in range(1, 6):
        resto = [x for x in range(1, 6) if x != k]
        nk = frozenset(frozenset(e) for e in N[k])
        otros = [M for M in emparejamientos(resto) if M != nk]
        assert len(otros) == 2
        for idx, M in enumerate(otros):
            u = f"u{k}" + ("'" if idx else "")
            for e in M:
                usa.setdefault(e, []).append(u)
    rectas = []
    for e, us in usa.items():
        assert len(us) == 2, (e, us)
        i, j = sorted(e)
        rectas.append(('C', {f"q{i}", f"q{j}", us[0], us[1]}))
    for k in range(1, 6):
        rectas.append(('T', {f"q{k}", "t0", f"u{k}", f"u{k}'"}))
    return rectas


def verificar(rectas):
    Q = [f"q{i}" for i in range(1, 6)]
    T = ["t0"] + [f"u{k}{s}" for k in range(1, 6) for s in ("", "'")]
    assert len(T) == 11
    puntos = Q + T
    cubre = {}
    for tipo, R in rectas:
        assert len(R) == 4
        nq = sum(1 for x in R if x in Q)
        assert (tipo, nq) in (('C', 2), ('T', 1)), (tipo, R)
        for par in combinations(sorted(R), 2):
            assert par not in cubre, ('par repetido', par)
            cubre[par] = R
    C = sum(1 for t, _ in rectas if t == 'C')
    V3 = sum(1 for t, _ in rectas if t == 'T')
    # cada q ve cada t en exactamente una recta de 4 puntos
    for q in Q:
        for t in T:
            assert tuple(sorted((q, t))) in cubre, ('falta', q, t)
    return C, V3, len(cubre)



def busquedas(tope):
    from ds_prima import resolver2
    from unif import buscar_unif
    from grid import buscar
    n, m, H, C, V, V3 = 5, 11, 0, 10, 0, 5
    sol = resolver2(n, m, H, C, V, V3, tope=tope)
    print("DS':", 'sin solución' if sol is None else ('tope' if sol == 'tope' else 'CON SOLUCIÓN'), flush=True)
    cuenta = {'W': H + C, 'A': V + C + V3, 'WA': C, '2A': V3}
    f2 = tuple(range(0, m - 2, 3))
    for uq in (None, n - 3):
        P = buscar_unif(n, m, cuenta, filas2a=f2, unidadQ=uq, tope=tope)
        r = 'ninguno' if P is None else ('tope' if P == 'tope' else 'EXISTE')
        print('patrón para todo w >= a, unidad de G_Q =', uq, ':', r, flush=True)
    for w, a in ((1, 1), (3, 2), (2, 1), (5, 2), (3, 1), (7, 2), (4, 1), (5, 1)):
        cu = {}
        for val, c in ((w, H + C), (a, V + C + V3), (w + a, C), (2 * a, V3)):
            cu[val] = cu.get(val, 0) + c
        fila = []
        for nombre, uq, uT in (('sin unidades', None, ()), ('unidad G_Q', n - 3, ()),
                               ('unidades G_T', None, tuple(range(1, m - 2)))):
            D = buscar(n, m, w, a, cu, filas2a=f2, unidades_T=uT, tope=tope, unidadQ=uq)
            r = 'no' if D is None else ('tope' if D == 'tope' else 'sí')
            fila.append(f'{nombre}: {r}')
        print(f'w/a = {w}/{a}:', '; '.join(fila), flush=True)


if __name__ == '__main__':
    tope = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    signal.alarm(40 * tope)
    rs = construir()
    C, V3, pares = verificar(rs)
    print('espacio lineal: C =', C, 'V3 =', V3, 'pares en rectas de 4 puntos =', pares)
    busquedas(tope)
