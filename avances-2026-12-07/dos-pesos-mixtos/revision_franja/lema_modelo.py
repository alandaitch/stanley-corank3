"""Control del Lema del modelo (FRANJA.md §1) contra barrido.factible.

Modos:
  exhaustivo n:m1,m2,...  [n:...]   todo vector que viola (N2), (N3) o (N4)
                                     dentro de los filtros baratos de factible;
                                     cada uno debe ser infactible.
  agudeza n:m1,...                   busca vectores factibles con igualdad
                                     en (N2), en (N3) y en (N4).
  azar semilla cantidad n:m1,...     muestra al azar de vectores que violan
                                     (N2) o (N3); cada uno debe ser infactible.

(N1) coincide con el tercer filtro barato de factible: no hace falta probarlo.
"""
import os
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'busquedas_cuadrados'))
from barrido import factible, empaque  # noqa: E402


def filtros(n, m, H, C, V, V3):
    """Filtros baratos de factible: si fallan, factible devuelve False."""
    return (H + C <= n * (n - 1) // 2 and C + V + 3 * V3 <= m * (m - 1) // 2
            and 2 * H + 4 * C + 2 * V + 3 * V3 <= n * m and V3 <= empaque(m))


def cotas(n, m, H, C, V, V3):
    """Devuelve las violaciones de (N1) a (N4)."""
    p, mu = (n - 1) // 2, (m - 1) // 2
    de = p * mu + 1 - C
    viol = []
    if n * m - 4 * C - 2 * H - 2 * V - 3 * V3 < 0:
        viol.append('N1')
    if V + V3 > mu - 2 + 2 * de:
        viol.append('N2')
    if H > p - 2 + 2 * de:
        viol.append('N3')
    if (de <= p and mu > n) or (de <= 0 and mu > n - 1):
        viol.append('N4')
    return viol


def vectores(n, m):
    for C in range(0, n * m // 4 + 1):
        for H in range(0, (n * m - 4 * C) // 2 + 1):
            for V3 in range(0, empaque(m) + 1):
                resto = n * m - 4 * C - 2 * H - 3 * V3
                if resto < 0:
                    break
                for V in range(0, resto // 2 + 1):
                    if filtros(n, m, H, C, V, V3):
                        yield (H, C, V, V3)


def leer_pares(args):
    pares = []
    for x in args:
        n, ms = x.split(':')
        pares += [(int(n), int(mm)) for mm in ms.split(',')]
    return pares


def exhaustivo(pares):
    total_contra = 0
    for n, m in pares:
        t0 = time.time()
        cuenta = {'N2': 0, 'N3': 0, 'N4': 0}
        llamadas = 0
        contra = []
        total = 0
        for (H, C, V, V3) in vectores(n, m):
            total += 1
            viol = cotas(n, m, H, C, V, V3)
            if not viol:
                continue
            for v in viol:
                cuenta[v] += 1
            llamadas += 1
            if factible(n, m, H, C, V, V3):
                contra.append((n, m, H, C, V, V3, viol))
        total_contra += len(contra)
        print(f"n={n} m={m} vectores_filtrados={total} violan: N2={cuenta['N2']} "
              f"N3={cuenta['N3']} N4={cuenta['N4']} llamadas={llamadas} "
              f"factibles_que_violan={len(contra)} t={time.time() - t0:.1f}s", flush=True)
        for c in contra:
            print('  CONTRAEJEMPLO', c, flush=True)
    print('total de contraejemplos:', total_contra)


def agudeza(pares):
    for n, m in pares:
        p, mu = (n - 1) // 2, (m - 1) // 2
        hallados = {}
        cand = {'N2': [], 'N3': [], 'N4': []}
        for (H, C, V, V3) in vectores(n, m):
            if cotas(n, m, H, C, V, V3):
                continue
            de = p * mu + 1 - C
            if V + V3 == mu - 2 + 2 * de and V3 >= 1:
                cand['N2'].append((H, C, V, V3))
            if H == p - 2 + 2 * de and H >= 1:
                cand['N3'].append((H, C, V, V3))
            if de <= p and mu == n:
                cand['N4'].append((H, C, V, V3))
        for clave in ('N2', 'N3', 'N4'):
            lista = sorted(cand[clave], key=lambda x: -x[1])[:60]
            for vec in lista:
                if factible(n, m, *vec):
                    hallados[clave] = vec
                    break
        print(f"n={n} m={m} igualdad factible: "
              + ', '.join(f"{k}={hallados.get(k)}" for k in ('N2', 'N3', 'N4')), flush=True)


def azar(semilla, cantidad, pares):
    rnd = random.Random(semilla)
    total_contra = 0
    for n, m in pares:
        t0 = time.time()
        viol_vecs = [v for v in vectores(n, m) if set(cotas(n, m, *v)) & {'N2', 'N3', 'N4'}]
        muestra = rnd.sample(viol_vecs, min(cantidad, len(viol_vecs)))
        contra = [v for v in muestra if factible(n, m, *v)]
        total_contra += len(contra)
        print(f"n={n} m={m} violan={len(viol_vecs)} muestra={len(muestra)} "
              f"factibles_que_violan={len(contra)} t={time.time() - t0:.1f}s", flush=True)
        for c in contra:
            print('  CONTRAEJEMPLO', (n, m) + c, flush=True)
    print('total de contraejemplos:', total_contra)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'exhaustivo':
        exhaustivo(leer_pares(sys.argv[2:]))
    elif modo == 'agudeza':
        agudeza(leer_pares(sys.argv[2:]))
    elif modo == 'azar':
        azar(int(sys.argv[2]), int(sys.argv[3]), leer_pares(sys.argv[4:]))
