"""Control autónomo de la estabilización por extensiones puntuales unitarias."""
from bisect import bisect_left
from collections import Counter
from itertools import combinations
from math import comb, gcd
from random import Random


def recta(p, q):
    a, b = p[1] - q[1], q[0] - p[0]
    c = -a * p[0] - b * p[1]
    signo = 1 if (a, b) > (0, 0) else -1
    d = signo * gcd(gcd(a, b), c)
    return a // d, b // d, c // d


def rectas(puntos):
    rectas_por_clave = {}
    for i, j in combinations(range(len(puntos)), 2):
        clave = recta(puntos[i], puntos[j])
        rectas_por_clave.setdefault(clave, set()).update((i, j))
    return list(rectas_por_clave.values())


def agregar_libres(puntos, r):
    pts = list(puntos)
    clausuras = {recta(a, b) for a, b in combinations(pts, 2)}
    t = max(x for x, _ in pts) + 3
    while len(pts) != len(puntos) + r:
        candidato = (t, t*t + 7)
        t += 1
        if any(a*candidato[0] + b*candidato[1] + c == 0 for a,b,c in clausuras):
            continue
        clausuras.update(recta(p, candidato) for p in pts)
        pts.append(candidato)
    return pts


def inventario(puntos, pesos):
    geom = rectas(puntos)
    assert len(geom) >= 3
    return (Counter(sum(pesos[i] for i in l) for l in geom),
            Counter({i: sum(i in l for l in geom) for i in range(len(pesos))}))


def perfil(distribucion, correccion, W):
    K = max(distribucion)
    secundaria = distribucion.copy()
    secundaria[K] -= 1
    J = max(s for s in secundaria if secundaria[s]) - 2
    coef = secundaria.copy()
    coef.subtract(correccion)
    B = [sum(v for s, v in coef.items() if s >= i+2) for i in range(J+1)]
    R = [sum(B[i:]) for i in range(1, J+1)]
    k = W - K
    assert K*k + comb(k,2) == B[0] + sum(R) + (R[0] if R else 0)
    return K, J, k, B, R


def datos(puntos, pesos, r):
    distribucion, incidencias = inventario(puntos, pesos)
    n = len(pesos)
    distribucion[2] += comb(r, 2)
    correccion = Counter()
    for q, w in enumerate(pesos):
        distribucion[w+1] += r
        correccion[w] += incidencias[q] + r - 1
    correccion[1] += r * (n+r-2)
    return perfil(distribucion, correccion, sum(pesos) + r)


def verificar_pagos(K, k, R):
    p = len(R)
    filas = list(range(1,k)) + [k]*K
    demanda = list(R)
    cadenas = []
    regulares = [0]*p
    while any(demanda):
        while not demanda[-1]:
            demanda.pop()
        p_actual = len(demanda)
        umbral = filas[-p_actual-1]
        ofertas = [min(k,umbral+p_actual-i) for i in range(1,p_actual+1)]
        nreg = next((j for j,d in enumerate(demanda) if d<ofertas[j]),p_actual)
        cadena = ofertas[:nreg] + [d for d in demanda[nreg:] if d]
        assert all(a>b or a==b==k for a,b in zip(cadena,cadena[1:]))
        if nreg:
            del filas[-nreg-1:]
        for j in range(nreg,p_actual):
            if demanda[j]:
                for _ in range(1 + (j==0)):
                    t = bisect_left(filas,demanda[j])
                    assert t<len(filas)
                    filas.pop(t)
        for j in range(nreg):
            regulares[j] += 1
        demanda = [d-o for d,o in zip(demanda[:nreg],ofertas)]
        cadenas.append(cadena)
    assert [sum(c[j] for c in cadenas if j<len(c)) for j in range(p)]==R
    return cadenas, regulares


def main():
    rng = Random(410287)
    st = Counter()
    for caso in range(200):
        n = rng.randint(7,16)
        pts = rng.sample([(x,y) for x in range(10) for y in range(6)], n)
        if len(rectas(pts))<3:
            continue
        M = rng.randint(3,min(8,n-1))
        ws = list(range(2,M+1))
        if caso%2:
            ws.remove(rng.choice(ws[:-1]))
        ws += [rng.choice([1,*ws]) for _ in range(n-len(ws))]
        rng.shuffle(ws)
        K,J,k,B,R = datos(pts,ws,0)
        h = [sum(w>=i+1 for w in ws) for i in range(1,J+1)]
        huecos = [i for i in range(2,M+1) if i not in ws]
        cumple = all(B[i-1]>=h[i-1] for i in huecos)
        st['núcleos racionales'] += 1
        if caso%6==0:
            r=rng.randrange(1,22)
            ext = agregar_libres(pts,r)
            assert datos(ext,ws+[1]*r,0)==datos(pts,ws,r)
            st['inventarios verificados por determinantes'] += 1
        if not cumple:
            st['con huecos fuera del criterio'] += 1
            continue
        st['con huecos cubiertos' if huecos else 'pesos consecutivos'] += 1
        # El mayor valor fijo controla los restos constantes y todos los desplazamientos.
        # Los ensayos a una escala menor ayudan a detectar igualdades críticas.
        H = h[0]
        D = (J+2)*(H+2)
        r_grande = 4*(D*(H+2)+max(abs(d-hi*k) for d,hi in zip(R,h))+K+J+1)
        for r in [r_grande, r_grande+17]:
            K2,J2,k2,B2,R2 = datos(pts,ws,r)
            assert (K2,J2)==(K,J) and k2==k+r
            assert B2[0]==B[0]+ws.count(1)*r+comb(r,2)
            assert B2[1:]==[B[j]+r*ws.count(j+1) for j in range(1,J+1)]
            assert R2==[a+r*hi for a,hi in zip(R,h)]
            cadenas, pagos = verificar_pagos(K,k2,R2)
            assert len(cadenas)<=H+1
            assert all(p<=hi for p,hi in zip(pagos,h))
            st['extensiones grandes'] += 1
            st['rondas comprobadas'] += len(cadenas)
            st['cadenas con salida tras pagos del nivel ausente'] += sum(
                len(c)>i-1 and t==pagos[i-1] and c[i-1]<k2
                for i in huecos for t,c in enumerate(cadenas) if pagos[i-1]>0)
            st['mayor r'] = max(st['mayor r'],r)
    print(dict(st))


if __name__=='__main__':
    main()
