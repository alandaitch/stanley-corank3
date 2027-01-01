# Control de extremo a extremo: multicomplejos explícitos en pesos concretos.
# Generaliza diez-clases/control_coordinador_ideales.py a N puntos de PG(2,3).
# Para pesos chicos (muchos empates) toma la pila del certificado y arma el conjunto de monomios.
# Controla ideal de orden, pureza y función de Hilbert. No usa el Teorema 1 ni el Lema 4.
# Referencia de la función de Hilbert: h(M) con M = N* de dos maneras.
#   hvec: fórmula del numerador (la de punto-arriba/construye_arriba.py).
#   tutte: T_N(1,y) = sum_{S de rango 3} prod_{p en S} (y^{a_p} - 1) / (y - 1)^3, y h_i = t_{n-3-i}.
# La segunda corre en los primeros vectores y valida la primera.
# Modos:
#   2b archivo.jsonl     árboles de la fase 2b (baja por el árbol con d)
#   2a archivo.txt       tipos de la fase 2a (líneas "orden ... tipo ...")
#   1  prefijo           tipos de la fase 1 (prefijo.idx y prefijo.tipos)
# Uso: python3 control_ideales.py N modo archivo vectores_por_certificado max_certificados semilla
import json
import random
import struct
import sys
from itertools import combinations


def geometria(N):
    pts = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                v = (a, b, c)
                nz = [x for x in v if x]
                if nz and nz[0] == 1:
                    pts.append(v)
    rectas = set()
    for u in pts:
        R = frozenset(i for i in range(N) if sum(x * y for x, y in zip(u, pts[i])) % 3 == 0)
        if len(R) >= 2:
            rectas.add(R)
    return [tuple(sorted(R)) for R in rectas]


def Tn(j):
    return (j + 1) * (j + 2) // 2 if j >= 0 else 0


def hvec(m, L, a):
    n = sum(a)
    d = [sum(1 for x in L if q in x) for q in range(m)]
    return [Tn(t) - sum(Tn(t - n + sum(a[q] for q in x)) for x in L)
            + sum((d[q] - 1) * Tn(t - n + a[q]) for q in range(m)) for t in range(n - 2)]


def h_tutte(m, L, a):
    n = sum(a)
    Ls = [frozenset(x) for x in L]
    tot = [0] * (n + 1)
    for mask in range(1, 1 << m):
        S = [p for p in range(m) if mask >> p & 1]
        if len(S) < 3 or any(frozenset(S) <= R for R in Ls):
            continue
        poly = [1]
        for p in S:
            new = [0] * (len(poly) + a[p])
            for i, c in enumerate(poly):
                new[i + a[p]] += c
                new[i] -= c
            poly = new
        for i, c in enumerate(poly):
            tot[i] += c
    for _ in range(3):
        q = [0] * (len(tot) - 1)
        carry = 0
        for i in range(len(tot) - 1, 0, -1):
            carry += tot[i]
            q[i - 1] = carry
        assert tot[0] + carry == 0, 'división inexacta'
        tot = q
    t = tot + [0] * max(0, n - 2 - len(tot))
    assert all(x == 0 for x in t[n - 2:]), 'grado alto en T'
    return [t[n - 3 - i] for i in range(n - 2)]


def multicomplejo(capas):
    G = set()
    z0 = 0
    for comp, tau in capas:
        W = sum(comp)
        celdas = set()
        acc = 0
        for w in comp[:-1]:
            acc += w
            for u in range(W - acc):
                for v in range(acc):
                    celdas.add((u, v))
        for z in range(z0, z0 + tau):
            for (u, v) in celdas:
                G.add((u, v, z))
        z0 += tau
    return G


def verifica(G, h, n):
    for (u, v, z) in G:
        for w in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
            if min(w) >= 0 and w not in G:
                return 'no es ideal'
    cnt = [0] * (n - 2)
    for (u, v, z) in G:
        d = u + v + z
        if d >= n - 2:
            return 'grado alto'
        cnt[d] += 1
    if cnt != h:
        return 'Hilbert'
    for (u, v, z) in G:
        if u + v + z < n - 3 and not any(w in G for w in ((u + 1, v, z), (u, v + 1, z), (u, v, z + 1))):
            return 'no puro'
    return 'ok'


def vector_d(rng, N):
    d = [rng.choice([0, 0, 0, 1, 1, 2]) for _ in range(N - 1)]
    d.append(rng.choice([1, 1, 2]))
    return d


def pesos(orden, d):
    a = [0] * len(orden)
    acc = 0
    for k in range(len(orden) - 1, -1, -1):
        acc += d[k]
        a[orden[k]] = acc
    return a


def bajar(nodo, d):
    while 'tipo' not in nodo:
        s = sum(x * y for x, y in zip(nodo['h'], d))
        nodo = nodo['mayor'] if s >= 0 else nodo['menor']
    return nodo['tipo']


def leer_tipo(tok):
    K = int(tok[0])
    i = 1
    tipo = []
    for _ in range(K):
        j, dd = int(tok[i]), int(tok[i + 1])
        tipo.append([j, [int(x) for x in tok[i + 2:i + 2 + dd]]])
        i += 2 + dd
    return tipo


def certificados(N, modo, ruta, maxc, rng):
    if modo == '2b':
        for k, linea in enumerate(open(ruta)):
            if k >= maxc:
                return
            c = json.loads(linea)
            yield c['orden'], (lambda d, c=c: bajar(c['arbol'], d))
    elif modo == '2a':
        k = 0
        for linea in open(ruta):
            if not linea.startswith('orden'):
                continue
            if k >= maxc:
                return
            k += 1
            tok = linea.split()
            orden = [int(x) for x in tok[1:1 + N]]
            fin = tok.index('cert')
            tipo = leer_tipo(tok[2 + N:fin])
            yield orden, (lambda d, t=tipo: t)
    else:
        lineas = open(ruta + '.tipos').read().split('\n')[1:]
        datos = open(ruta + '.idx', 'rb').read()
        R = N + 4
        nrec = len(datos) // R
        con_tipo = [r for r in range(nrec) if struct.unpack('<I', datos[r * R + N:(r + 1) * R])[0] != 0xFFFFFFFF]
        for r in sorted(rng.sample(con_tipo, min(maxc, len(con_tipo)))):
            rec = datos[r * R:(r + 1) * R]
            t = struct.unpack('<I', rec[N:])[0]
            tipo = leer_tipo(lineas[t].split())
            yield list(rec[:N]), (lambda d, tp=tipo: tp)


def main():
    N = int(sys.argv[1])
    modo, ruta = sys.argv[2], sys.argv[3]
    por, maxc, semilla = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    rng = random.Random(semilla)
    L = geometria(N)
    total = fallas = tutte_ok = tutte = 0
    for orden, tipo_en in certificados(N, modo, ruta, maxc, rng):
        for _ in range(por):
            d = vector_d(rng, N)
            a = pesos(orden, d)
            tipo = tipo_en(d)
            capas = [([sum(a[x] for x in range(N) if m >> x & 1) for m in ms], a[centro]) for centro, ms in tipo]
            n = sum(a)
            h = hvec(N, L, a)
            if tutte < 40:
                tutte += 1
                if h_tutte(N, L, a) == h:
                    tutte_ok += 1
                else:
                    print('FALLA hvec contra Tutte', orden, d)
            r = verifica(multicomplejo(capas), h, n)
            total += 1
            if r != 'ok':
                fallas += 1
                print('FALLA', orden, d, r)
    print('N', N, 'modo', modo, 'vectores controlados', total, 'fallas', fallas,
          'hvec igual a Tutte', tutte_ok, 'de', tutte)


if __name__ == '__main__':
    main()
