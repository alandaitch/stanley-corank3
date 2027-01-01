"""Genera configuraciones al azar para control_ideales.py y las guarda en JSON.

Q = {0, ..., n - 1} con peso w y T = {n, ..., n + m - 1} con peso a.
Rectas: (3,1), (2,2), (2,1), (1,2) mixtas; (3,0) en Q (Q pavimento por construcción);
rectas solo de T con 3 o más puntos según un estilo ("T no uniforme").
Toda recta comparte a lo sumo un punto con otra. Los pares libres van en rectas de dos puntos.

Uso: python3 -B generar.py SALIDA.json [SEMILLA]
"""
import json
import random
import sys
from collections import Counter

FANO = [[0, 1, 3], [1, 2, 4], [2, 3, 5], [3, 4, 6], [4, 5, 0], [5, 6, 1], [6, 0, 2]]
AG23 = ([[3 * y + x for x in range(3)] for y in range(3)]
        + [[3 * y + x for y in range(3)] for x in range(3)]
        + [[3 * ((e * x + c) % 3) + x for x in range(3)] for e in (1, 2) for c in range(3)])


def pares_de(L):
    return {(x, y) for x in L for y in L if x < y}


def rectas_T(m, rng, estilo):
    """Rectas solo de T, en índices locales 0..m-1. Ninguna cubre T entero."""
    if estilo == 'uniforme':
        return []
    if estilo == 'fano':
        return rng.sample(FANO, rng.randint(2, 4))
    if estilo == 'ag23':
        return rng.sample(AG23, rng.randint(3, 7))
    if estilo == 'casi_lapiz':
        return [rng.sample(range(m), rng.choice([m - 1, m - 2]))]
    if estilo == 'largas':
        out, usados = [], set()
        tam = [rng.choice([3, 4, 5, 6]) for _ in range(rng.randint(2, 5))]
        for s in tam:
            s = min(s, m - 1)
            for _ in range(200):
                L = rng.sample(range(m), s)
                if not pares_de(L) & usados:
                    usados |= pares_de(L)
                    out.append(L)
                    break
        return out
    raise ValueError(estilo)


def configuracion(n, m, rng, estilo, intentos, cap31=None, sin_v=False, completar=False):
    Q, T = list(range(n)), list(range(n, n + m))
    perm = rng.sample(T, m)                       # T con nombres al azar
    rectas, usados = [], set()
    for L in rectas_T(m, rng, estilo):
        L = sorted(perm[i] for i in L)
        assert not pares_de(L) & usados
        usados |= pares_de(L)
        rectas.append(L)
    cuenta = Counter()
    fases = [(3, 1), (2, 2), (3, 0), (2, 1), (1, 2)]
    rng.shuffle(fases)
    fases = [(3, 1), (2, 2)] + fases
    for (r, s) in fases:
        if (r, s) == (1, 2) and sin_v:
            continue
        for _ in range(rng.randint(intentos // 4, intentos)):
            if (r, s) == (3, 1) and cap31 is not None and cuenta[(3, 1)] >= cap31:
                break
            L = rng.sample(Q, r) + rng.sample(T, s)
            p = pares_de(L)
            if p & usados:
                continue
            usados |= p
            rectas.append(sorted(L))
            cuenta[(r, s)] += 1
    if completar:
        # Cubre pares (q, t) libres con rectas (2,1) o (1,2): sube la carga hacia nm.
        libres = [(q, t) for q in Q for t in T if (q, t) not in usados]
        rng.shuffle(libres)
        for q, t in libres:
            if (q, t) in usados:
                continue
            opciones = [('q', x) for x in Q if x != q] + ([] if sin_v else [('t', y) for y in T if y != t])
            rng.shuffle(opciones)
            for k, x in opciones:
                L = sorted([q, t, x])
                if not pares_de(L) & usados:
                    usados |= pares_de(L)
                    rectas.append(L)
                    break
    return rectas


def tipo(L, n):
    return (sum(1 for x in L if x < n), sum(1 for x in L if x >= n))


def main(salida, semilla=7):
    rng = random.Random(semilla)
    confs = []
    for m in range(7, 13):
        cono = 2 * m + 3
        ns = [rng.randint(6, m), rng.randint(m + 1, 2 * m - 1), rng.randint(2 * m, cono),
              rng.randint(cono + 1, cono + 3), rng.randint(cono + 4, cono + 7)]
        especial = {7: 'fano', 8: 'fano', 9: 'ag23', 10: 'casi_lapiz', 11: 'ag23', 12: 'casi_lapiz'}[m]
        estilos = ['uniforme', 'uniforme', 'largas', 'largas', especial]
        rng.shuffle(estilos)
        caps = [1, 3, None, None, None]
        rng.shuffle(caps)
        for n, estilo, cap31 in zip(ns, estilos, caps):
            intentos = rng.choice([300, 2000, 6000])
            sin_v = rng.random() < 0.3
            completar = rng.random() < 0.5
            for _ in range(200):
                rectas = configuracion(n, m, rng, estilo, intentos, cap31, sin_v, completar)
                tipos = Counter(tipo(L, n) for L in rectas)
                if tipos[(3, 1)] >= 1 and tipos[(2, 2)] >= 1 and \
                        (estilo == 'uniforme' or any(t[0] == 0 for t in tipos)):
                    break
            else:
                raise RuntimeError(('sin configuración', n, m, estilo))
            confs.append({'nombre': f'm{m}_n{n}_{estilo}', 'n': n, 'm': m, 'estilo': estilo,
                          'intentos': intentos, 'cap31': cap31, 'sin_v': sin_v,
                          'completar': completar, 'mixtas': rectas})
            t = dict(sorted(Counter(tipo(L, n) for L in rectas).items()))
            print(f'{len(confs) - 1:2d} m={m} n={n} {estilo:10s} intentos={intentos} cap31={cap31} '
                  f'sin_v={sin_v} completar={completar} tipos={t}')
    json.dump(confs, open(salida, 'w'))


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 7)
