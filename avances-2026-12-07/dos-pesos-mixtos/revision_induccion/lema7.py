"""Lema 7 de INDUCCION.md: la cota (g) por punto de Q. Programa propio de la revisión.

La cota (g) pide enteros d_q, e_q, h_q, v_q >= 0 para cada punto q de Q, con
    2 d_q + e_q + h_q + 2 v_q <= m,    d_q + 2 e_q + h_q <= n - 1,
    suma de d_q = 2C, suma de e_q = 3 H3, suma de h_q = 2H, suma de v_q = V.
No usa código de segmentos/. Decide (g) de dos modos propios:
- z3 con enteros: programación entera, con las tuplas de los puntos en orden decreciente;
- una programación dinámica propia. Las cotas tienen coeficientes >= 0. Así alcanza
  con sumas >= las pedidas: después se bajan valores sueltos. f_k(D, E, Hs) es la
  mayor suma de v_q en k puntos con sumas de d, e y h >= (D, E, Hs).

Modos:
  python3 lema7.py prueba
      Los dos métodos contra fuerza bruta, en vectores chicos al azar.
  python3 lema7.py vectores
      E con m = 11 (registro del autor), los dos vectores del Lema 6 con m = 10, v5,
      vA, vB y el ejemplo de la nota. Región, Lema 6 y cota (g) por los dos métodos.
  python3 lema7.py barrido m0 m1
      La base entera de cada m0 <= m <= m1: cuántos vectores de mi región descarta (g).
      Separa los que descarta también el Lema 6 y los que están en E.
  python3 lema7.py cruce m n muestra
      R_m(n): z3 decide los vectores que (g) descarta y una muestra de los demás.
      Controla la programación dinámica del barrido.
"""
import functools
import sys
import time

import numpy as np

import nucleo as nu

h3 = functools.lru_cache(None)(nu.h3max_dp)

E11 = [(10, 11, 7, 21, 2, 0), (10, 11, 8, 21, 0, 0), (10, 11, 8, 21, 0, 1), (10, 11, 7, 21, 0, 2),
       (10, 11, 7, 22, 0, 0)] + [(22, 11, 70, c, 16 - 2 * c, 0) for c in range(1, 8)]
LEMA6_M10 = [(19, 10, 54, 5, 4, 0), (19, 10, 54, 6, 2, 0)]
V5 = (10, 9, 7, 17, 0, 0)
VA, VB = (12, 11, 12, 24, 0, 0), (12, 11, 10, 25, 0, 1)
EJEMPLO = (10, 11, 8, 21, 0, 0)


def o_de(n):
    """Mayor entero <= n/3 con la paridad de n."""
    k = n // 3
    return k - 1 if (n - k) % 2 else k


def lema6(v):
    n, m, H3, C, H, V = v
    return V == 0 and 3 * H3 + 4 * C + 2 * H + 2 * V == n * m and H3 > m * o_de(n)


def tuplas(n, m):
    """Tuplas (d, e, h, vmax) de un punto: vmax es el mayor v_q con ese (d, e, h).
    Quita las tuplas dominadas: f_k no crece en ningún eje, así una tupla mayor o igual
    en las cuatro coordenadas nunca pierde."""
    t = []
    for d in range(m // 2 + 1):
        for e in range(m + 1):
            for h in range(m + 1):
                r = m - 2 * d - e - h
                if r >= 0 and d + 2 * e + h <= n - 1:
                    t.append((d, e, h, r // 2))
    t.sort(reverse=True)      # quien domina a una tupla va antes que ella
    quedan = []
    for a in t:
        if not any(all(b[i] >= a[i] for i in range(4)) for b in quedan):
            quedan.append(a)
    return quedan


NEG = -20000                  # cabe en int16: los valores alcanzables son <= 5n


def tabla_dp(n, m, Dt, Et, Ht):
    """f_n como arreglo (Dt+1, Et+1, Ht+1). Un valor < 0 indica que no se alcanza.
    Recurrencia: f_{k+1}(D, E, Hs) = max sobre las tuplas (d, e, h, vmax) de
    vmax + f_k(max(D - d, 0), max(E - e, 0), max(Hs - h, 0))."""
    T = tuplas(n, m)
    dM, eM, hM = (max(t[i] for t in T) for i in range(3))
    f = np.full((Dt + 1, Et + 1, Ht + 1), NEG, dtype=np.int16)
    f[0, 0, 0] = 0
    aux = np.empty_like(f)
    for _ in range(n):
        # P[i] = f[max(i - dM, 0)] en cada eje: un corte de P es f corrido y recortado en 0.
        P = np.pad(f, ((dM, 0), (eM, 0), (hM, 0)), mode='edge')
        g = np.full_like(f, NEG)
        for d, e, h, vm in T:
            s = P[dM - d: dM - d + Dt + 1, eM - e: eM - e + Et + 1, hM - h: hM - h + Ht + 1]
            if vm:
                np.add(s, vm, out=aux)
                np.maximum(g, aux, out=g)
            else:
                np.maximum(g, s, out=g)
        f = g
    return f


def g_dp(v):
    n, m, H3, C, H, V = v
    f = tabla_dp(n, m, 2 * C, 3 * H3, 2 * H)
    return bool(f[2 * C, 3 * H3, 2 * H] >= V)


def g_z3(v, tope=600):
    import z3
    n, m, H3, C, H, V = v
    s = z3.Solver()
    s.set('timeout', int(tope * 1000))
    d = [z3.Int(f'd{q}') for q in range(n)]
    e = [z3.Int(f'e{q}') for q in range(n)]
    h = [z3.Int(f'h{q}') for q in range(n)]
    w = [z3.Int(f'v{q}') for q in range(n)]
    B = m + 1
    clave = []
    for q in range(n):
        s.add(d[q] >= 0, e[q] >= 0, h[q] >= 0, w[q] >= 0)
        s.add(2 * d[q] + e[q] + h[q] + 2 * w[q] <= m, d[q] + 2 * e[q] + h[q] <= n - 1)
        clave.append(((d[q] * B + e[q]) * B + h[q]) * B + w[q])
    for q in range(n - 1):
        s.add(clave[q] >= clave[q + 1])
    s.add(z3.Sum(d) == 2 * C, z3.Sum(e) == 3 * H3, z3.Sum(h) == 2 * H, z3.Sum(w) == V)
    r = s.check()
    if r == z3.sat:
        mod = s.model()
        sol = [tuple(mod[x[q]].as_long() for x in (d, e, h, w)) for q in range(n)]
        assert sum(x[0] for x in sol) == 2 * C and sum(x[1] for x in sol) == 3 * H3
        assert sum(x[2] for x in sol) == 2 * H and sum(x[3] for x in sol) == V
        assert all(2 * a + b + c + 2 * z <= m and a + 2 * b + c <= n - 1 for a, b, c, z in sol)
        return True
    if r == z3.unsat:
        return False
    return None


def bruto(v):
    """Fuerza bruta: multiconjuntos de n tuplas por punto con las sumas exactas."""
    from itertools import combinations_with_replacement
    n, m, H3, C, H, V = v
    T = [(d, e, h, w) for d in range(m + 1) for e in range(m + 1) for h in range(m + 1)
         for w in range(m + 1) if 2 * d + e + h + 2 * w <= m and d + 2 * e + h <= n - 1]
    obj = (2 * C, 3 * H3, 2 * H, V)
    return any(tuple(sum(t[i] for t in c) for i in range(4)) == obj
               for c in combinations_with_replacement(T, n))


def modo_prueba(k=40, semilla=1):
    """Los dos métodos contra fuerza bruta en vectores chicos al azar."""
    import random
    random.seed(semilla)
    cumple = falla = 0
    for n in (4, 5):
        for m in (2, 3, 4):
            for _ in range(k):
                v = (n, m, random.randint(1, 3), random.randint(1, 3), random.randint(0, 3),
                     random.randint(0, 2))
                a, b, c = g_dp(v), g_z3(v), bruto(v)
                assert a == b == c, ('difieren', v, a, b, c)
                cumple += a
                falla += not a
    print(f'prueba: programación dinámica, z3 y fuerza bruta iguales en {cumple + falla} vectores '
          f'chicos al azar: {cumple} cumplen (g) y {falla} no', flush=True)


def modo_vectores():
    grupos = [('E con m = 11, Lema 7 según el registro', E11[:5]),
              ('E con m = 11, Lema 6 según el registro', E11[5:]),
              ('Lema 6 con m = 10', LEMA6_M10), ('v5', [V5]), ('vA y vB', [VA, VB]),
              ('ejemplo del Lema 7', [EJEMPLO])]
    for nombre, vs in grupos:
        print(f'{nombre}:', flush=True)
        for v in vs:
            t0 = time.time()
            reg = nu.en_region(v, h3)
            l6 = lema6(v)
            a, b = g_dp(v), g_z3(v)
            assert a == b, ('los dos métodos difieren', v, a, b)
            print(f'  {v}: en mi región: {"sí" if reg else "no"}; Lema 6: {"descarta" if l6 else "no"}; '
                  f'cota (g): {"cumple" if a else "no cumple"} (programación dinámica y z3 iguales; '
                  f'{time.time() - t0:.1f} s)', flush=True)


EXCLUIDOS = {9: {V5}, 10: set(LEMA6_M10), 11: set(E11)}


def modo_barrido(m0, m1):
    """Toda la base de cada m: 4 <= n <= 2m + 3. Cuenta los vectores de mi región que
    (g) descarta. Separa los que descarta también el Lema 6 y los que la base excluye."""
    for m in range(m0, m1 + 1):
        t0 = time.time()
        tot_R = tot_g = tot_6 = tot_E = 0
        for n in range(4, 2 * m + 4):
            R = nu.region(n, m, h3)
            if not R:
                continue
            f = tabla_dp(n, m, 2 * max(v[3] for v in R), 3 * max(v[2] for v in R), 2 * max(v[4] for v in R))
            malos = sorted(v for v in R if f[2 * v[3], 3 * v[2], 2 * v[4]] < v[5])
            con_l6 = sum(1 for v in malos if lema6(v))
            en_E = sum(1 for v in malos if v in EXCLUIDOS.get(m, ()))
            tot_R += len(R)
            tot_g += len(malos)
            tot_6 += con_l6
            tot_E += en_E
            if malos:
                print(f'm={m} n={n}: {len(R)} vectores en mi región; (g) descarta {len(malos)}; '
                      f'{con_l6} también por el Lema 6; {en_E} están en E ({time.time() - t0:.0f} s)',
                      flush=True)
                for v in malos[:3]:
                    print(f'  por ejemplo {v}', flush=True)
        print(f'm={m}: {tot_R} vectores en la base; (g) descarta {tot_g}; {tot_6} también por el Lema 6; '
              f'{tot_E} están en E ({time.time() - t0:.0f} s)', flush=True)



def modo_cruce(m, n, muestra, semilla=3):
    """R_m(n): la programación dinámica decide cada vector. z3 decide cada vector que
    (g) descarta y una muestra al azar de los demás. Deben coincidir."""
    import random
    t0 = time.time()
    R = nu.region(n, m, h3)
    f = tabla_dp(n, m, 2 * max(v[3] for v in R), 3 * max(v[2] for v in R), 2 * max(v[4] for v in R))
    malos = [v for v in R if f[2 * v[3], 3 * v[2], 2 * v[4]] < v[5]]
    buenos = [v for v in R if f[2 * v[3], 3 * v[2], 2 * v[4]] >= v[5]]
    elegidos = random.Random(semilla).sample(buenos, min(muestra, len(buenos)))
    for v in malos:
        assert g_z3(v) is False, ('z3 no confirma', v)
    for v in elegidos:
        assert g_z3(v) is True, ('z3 no confirma', v)
    print(f'cruce m={m} n={n}: {len(R)} vectores en mi región; (g) descarta {len(malos)} por la '
          f'programación dinámica; z3 confirma esos {len(malos)} y {len(elegidos)} de los demás, al azar '
          f'({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'vectores':
        modo_vectores()
    elif sys.argv[1] == 'prueba':
        modo_prueba()
    elif sys.argv[1] == 'barrido':
        modo_barrido(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'cruce':
        modo_cruce(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
