"""
Control directo por multicomplejos 3D para los árboles 11D (modos y, x, z, wx, wz).
Genera vectores de pesos enteros concretos a en PG(2,3) (incluidos a(11) y a(12) arbitrarios,
empates, y perfiles cercanos a la frontera W2-Y / W2-X), baja por el árbol hasta la hoja,
construye EXPLÍCITAMENTE el ideal de orden 3D Gamma ⊂ N^3 y verifica:
  1. Ideal de orden en N^3.
  2. Pureza de grado exacto n - 3.
  3. Vector h exacto igual al de (PG(2,3), a).

Uso: python3 control_ideales_w2.py archivo.jsonl [muestras_por_arbol] [max_arboles]
"""
import json
import random
import sys
from itertools import product


def geometria_pg23():
    pts = [v for v in product(range(3), repeat=3) if any(v) and [x for x in v if x][0] == 1]
    return [frozenset(i for i in range(13) if sum(x * y for x, y in zip(u, pts[i])) % 3 == 0) for u in pts]


def h_vector_pg23(rectas13, a):
    n = sum(a)
    num = [0] * (n + 1)
    num[0] = 1
    deg = [0] * 13
    for R in rectas13:
        num[n - sum(a[p] for p in R)] -= 1
        for p in R:
            deg[p] += 1
    for p in range(13):
        num[n - a[p]] += deg[p] - 1
    num[n] += 13 - 1 - sum(deg[p] - 1 for p in range(13))
    cur = num[:]
    for _ in range(3):
        nxt = [0] * (n - 2)
        s = 0
        for i in range(n - 2):
            s += cur[i]
            nxt[i] = s
        cur = nxt
    return cur


def m2s(m):
    return frozenset(p for p in range(11) if (m >> p) & 1)


def bajar_arbol(nodo, d):
    while 'h' in nodo:
        val = sum(x * y for x, y in zip(nodo['h'], d))
        nodo = nodo['mayor'] if val >= 0 else nodo['menor']
    return nodo


def construir_gamma(hoja, a):
    modo = hoja['modo']
    n11 = sum(a[:11])
    K0 = frozenset({0, 10})
    if modo == 'y':
        a1, a2 = a[12], a[11]
        n12 = n11 + a2
        gamma_pp = set()
        c_prev = 0
        for centro, ms in hoja['tipo']:
            c_cur = c_prev + a[centro]
            W = n11 - c_cur
            acc = 0
            Es = set()
            for m in ms[:-1]:
                acc += sum(a[p] for p in m2s(m))
                for z in range(W - acc):
                    for x in range(acc):
                        Es.add((z, x))
            for y in range(c_prev, c_cur):
                for (z, x) in Es:
                    gamma_pp.add((x, y, z))
            c_prev = c_cur
        E_j2 = set()
        acc = 0
        for m in hoja['A_ord']:
            acc += sum(a[p] for p in m2s(m))
            for y in range(acc):
                for z in range(n11 - acc):
                    E_j2.add((y, z))
        gamma_p = {(x, y, z) for x in range(a2) for (y, z) in E_j2} | {(x + a2, y, z) for (x, y, z) in gamma_pp}
        E_j1 = set()
        acc = 0
        for m in hoja['B_ord']:
            acc += sum(a[p] for p in m2s(m))
            for x in range(n12 - acc):
                for y in range(acc):
                    E_j1.add((x, y))
        return {(x, y, z) for (x, y) in E_j1 for z in range(a1)} | {(x, y, z + a1) for (x, y, z) in gamma_p}
    elif modo in ('x', 'z'):
        # modo 'x': j1 = 12, j2 = 11, W_ord = B_ord, S_ord = A_ord
        # modo 'z': j1 = 11, j2 = 12, W_ord = A_ord, S_ord = B_ord
        a1, a2 = (a[12], a[11]) if modo == 'x' else (a[11], a[12])
        W_ord = hoja['B_ord'] if modo == 'x' else hoja['A_ord']
        S_ord = hoja['A_ord'] if modo == 'x' else hoja['B_ord']
        n12 = n11 + a2
        gamma_pp = set()
        c_prev = 0
        for centro, ms in hoja['tipo']:
            c_cur = c_prev + a[centro]
            W = n11 - c_cur
            acc = 0
            Es = set()
            for m in ms[:-1]:
                acc += sum(a[p] for p in m2s(m))
                for y in range(W - acc):
                    for z in range(acc):
                        Es.add((y, z))
            for x in range(c_prev, c_cur):
                for (y, z) in Es:
                    gamma_pp.add((x, y, z))
            c_prev = c_cur
        E_j2 = set()
        acc = sum(a[p] for p in K0)
        for t in range(3):
            if t > 0:
                acc += sum(a[p] for p in m2s(S_ord[t - 1]))
            for y in range(n11 - acc):
                for z in range(acc):
                    E_j2.add((y, z))
        gamma_p = {(x, y, z) for x in range(a2) for (y, z) in E_j2} | {(x + a2, y, z) for (x, y, z) in gamma_pp}
        E_j1 = set()
        acc = a2 + sum(a[p] for p in K0)
        for r in range(3):
            if r > 0:
                acc += sum(a[p] for p in m2s(W_ord[r - 1]))
            for x in range(acc):
                for y in range(n12 - acc):
                    E_j1.add((x, y))
        return {(x, y, z) for (x, y) in E_j1 for z in range(a1)} | {(x, y, z + a1) for (x, y, z) in gamma_p}
    elif modo == 'g3':
        a1, a2 = a[12], a[11]
        n12 = n11 + a2
        gamma = set()
        # 1. E_12 x [0, a_12)
        acc = 0
        for m in hoja['B_ord']:
            acc += sum(a[p] for p in m2s(m))
            for x in range(n12 - acc):
                for y in range(acc):
                    for z in range(a1):
                        gamma.add((x, y, z))
        # 2. ([0, a_11) x E_11) + (0, 0, a_12)
        acc = 0
        for m in hoja['A_ord']:
            acc += sum(a[p] for p in m2s(m))
            for y in range(acc):
                for z in range(n11 - acc):
                    for x in range(a2):
                        gamma.add((x, y, z + a1))
        # 3. Slabs 3-ejes de P11 desplazados +(a_11, 0, a_12)
        cx, cy, cz = 0, 0, 0
        rem = n11
        for ax, centro, ms in hoja['etapas']:
            aj = a[centro]
            rem -= aj
            ox, oy, oz = a2 + cx, cy, a1 + cz
            Es = set()
            acc = 0
            for m in ms[:-1]:
                acc += sum(a[p] for p in m2s(m))
                for c1 in range(acc):
                    for c2 in range(rem - acc):
                        Es.add((c1, c2))
            if ax == 'x':
                for (y0, z0) in Es:
                    for dx in range(aj):
                        pt = (ox + dx, oy + y0, oz + z0)
                        assert pt not in gamma
                        gamma.add(pt)
                cx += aj
            elif ax == 'y':
                for (z0, x0) in Es:
                    for dy in range(aj):
                        pt = (ox + x0, oy + dy, oz + z0)
                        assert pt not in gamma
                        gamma.add(pt)
                cy += aj
            else:
                for (x0, y0) in Es:
                    for dz in range(aj):
                        pt = (ox + x0, oy + y0, oz + dz)
                        assert pt not in gamma
                        gamma.add(pt)
                cz += aj
        return gamma
    else:
        # modo 'wx': j1 = 12 (z), j2 = 11 (x), u (y), pila (x)
        # modo 'wz': simétrico 11 <-> 12
        a1, a2 = (a[12], a[11]) if modo == 'wx' else (a[11], a[12])
        W_ord = hoja['B_ord'] if modo == 'wx' else hoja['A_ord']
        S_ord = hoja['A_ord'] if modo == 'wx' else hoja['B_ord']
        u = hoja['u']
        au = a[u]
        n10 = n11 - au
        n12 = n11 + a2
        gamma_3 = set()
        c_prev = 0
        for centro, ms in hoja['tipo']:
            c_cur = c_prev + a[centro]
            W = n10 - c_cur
            acc = 0
            Es = set()
            for m in ms[:-1]:
                acc += sum(a[p] for p in m2s(m))
                for y in range(acc):
                    for z in range(W - acc):
                        Es.add((y, z))
            for x in range(c_prev, c_cur):
                for (y, z) in Es:
                    gamma_3.add((x, y, z))
            c_prev = c_cur
        E_u = set()
        acc = 0
        for m in hoja['u_cl'][:-1]:
            acc += sum(a[p] for p in m2s(m))
            for x in range(acc):
                for z in range(n10 - acc):
                    E_u.add((x, z))
        gamma_pp = {(x, y, z) for (x, z) in E_u for y in range(au)} | {(x, y + au, z) for (x, y, z) in gamma_3}
        E_j2 = set()
        acc = 0
        for m in S_ord:
            acc += sum(a[p] for p in m2s(m))
            for y in range(acc):
                for z in range(n11 - acc):
                    E_j2.add((y, z))
        gamma_p = {(x, y, z) for x in range(a2) for (y, z) in E_j2} | {(x + a2, y, z) for (x, y, z) in gamma_pp}
        E_j1 = set()
        acc = 0
        for m in W_ord:
            acc += sum(a[p] for p in m2s(m))
            for x in range(n12 - acc):
                for y in range(acc):
                    E_j1.add((x, y))
        return {(x, y, z) for (x, y) in E_j1 for z in range(a1)} | {(x, y, z + a1) for (x, y, z) in gamma_p}


def verificar_ideal_3d(gamma, a, rectas13):
    n = sum(a)
    for (x, y, z) in gamma:
        if x > 0 and (x - 1, y, z) not in gamma:
            raise AssertionError(f'no ideal -x en {(x,y,z)}')
        if y > 0 and (x, y - 1, z) not in gamma:
            raise AssertionError(f'no ideal -y en {(x,y,z)}')
        if z > 0 and (x, y, z - 1) not in gamma:
            raise AssertionError(f'no ideal -z en {(x,y,z)}')
        if (x + 1, y, z) not in gamma and (x, y + 1, z) not in gamma and (x, y, z + 1) not in gamma:
            if x + y + z != n - 3:
                raise AssertionError(f'no puro {(x,y,z)} grado {x+y+z} != {n-3}')
    h_got = [0] * (n - 2)
    for (x, y, z) in gamma:
        h_got[x + y + z] += 1
    if h_got != h_vector_pg23(rectas13, a):
        raise AssertionError('Hilbert distinto')


def main():
    ruta = sys.argv[1]
    muestras = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    max_arb = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    rectas13 = geometria_pg23()
    rng = random.Random(20261201)
    arb = 0
    cuentas = {'y': 0, 'x': 0, 'z': 0, 'wx': 0, 'wz': 0, 'g3': 0}
    with open(ruta) as fh:
        for linea in fh:
            if arb >= max_arb:
                break
            reg = json.loads(linea)
            orden = reg['orden']
            arbol = reg['arbol']
            for t in range(muestras):
                if t == 0:
                    d = [0] * 10 + [1]
                elif t == 1:
                    d = [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                elif t == 2:
                    d = [1, 1, 0, 0, 0, 0, 0, 3, 0, 0, 1]  # perfil 8 pesados + 3 livianos -> cae en W2-X / W3-X / g3
                elif t == 3:
                    d = [2, 0, 0, 0, 0, 0, 0, 5, 0, 0, 1]  # perfil 8 pesados + 3 livianos -> cae en W3-X / W3-Z / g3
                else:
                    d = [rng.randint(0, 2) for _ in range(10)] + [rng.randint(1, 2)]
                a = [0] * 13
                acc = 0
                for k in range(10, -1, -1):
                    acc += d[k]
                    a[orden[k]] = acc
                a[11] = rng.randint(1, 4)
                a[12] = rng.randint(1, 4)
                hoja = bajar_arbol(arbol, d)
                gamma = construir_gamma(hoja, a)
                verificar_ideal_3d(gamma, a, rectas13)
                cuentas[hoja['modo']] += 1
            arb += 1
    tot = sum(cuentas.values())
    print(f'ideales_3d OK arboles {arb} pruebas {tot} y {cuentas["y"]} x {cuentas["x"]} z {cuentas["z"]} wx {cuentas["wx"]} wz {cuentas["wz"]} g3 {cuentas["g3"]}')


if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    main()
