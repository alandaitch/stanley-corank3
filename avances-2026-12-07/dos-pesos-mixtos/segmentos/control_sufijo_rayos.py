"""Control independiente de SUFIJO_RAYOS.md, con ejemplos de pesos desiguales.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Poner junto a control_rayos.py y ejecutar con python3 -B control_sufijo_rayos.py.
"""
from itertools import accumulate, chain, product
from signal import alarm

from control_rayos import rectas, serie, verificar


def extremos(P):
    return tuple(u for u, s in zip(accumulate(P), P) for _ in range(s))


def control(nombre, n, w, puras, primera, segunda=()):
    # Cada fila contiene peso en T, rayos no triviales y composición elegida.
    centros = primera + segunda
    T = tuple(range(n, n+len(centros)))
    assert len(T) >= 2 and primera
    largas = [T, *puras]
    for p, (a, rayos, P) in zip(T, centros):
        assert a > 0 and min(P) > 0 and sum(P) == n
        assert sorted(map(len, rayos)) == sorted(s for s in P if s > 1)
        assert set(chain(*rayos)) <= set(range(n))
        largas.extend((*r, p) for r in rayos)
    N = rectas(n+len(centros), largas)
    Q = [B-set(T) for B in N if len(B-set(T)) >= 2]
    # Solo en estos ejemplos hay a lo sumo tres rectas de Q de tamaño >2.
    # El símplice recortado se comprueba en todas sus unidades por separado.
    K = sorted((len(B) for B in Q if len(B)>2), reverse=True)
    assert len(K) <= 3
    K += [2]*(3-len(K))
    U = {p for p in product(*(range(n-k) for k in K)) if sum(p) <= n-3}
    verificar(U, serie([1]*n,Q))
    G = {tuple(x*w+j for x,j in zip(p,q)) for p in U
         for q in product(range(w), repeat=3)}
    verificar(G, serie([w]*n,Q))
    D, E = (sum(a for a,_,_ in lista) for lista in (primera, segunda))
    W = n*w
    H = set(product(range(W), range(E), range(D)))
    maximos = []
    for i, lista in enumerate((primera, segunda)):
        if not lista:
            continue
        F = lista[-1][2]
        if U:
            assert all(s<=2 or j>=n-K[0] for j,s in zip(accumulate((0,*F)),F))
        anterior = None
        base = 0
        for a,_,P in lista:
            e = extremos(P)
            if anterior:
                salto = max(x-y for x,y in zip(anterior,e))
                assert salto*w <= a
                maximos.append(salto)
            anterior = e
            g = (D,E)[i] - base - a
            for x in range(W):
                for h in range(w*(n-e[x//w])+g):
                    for t in range(base,base+a):
                        H.add((x,t,D+h) if i else (x,E+h,t))
            base += a
    H.update((x,E+y,D+z) for x,y,z in G)
    pesos = [w]*n + [a for a,_,_ in centros]
    verificar(H, serie(pesos,N))
    print(nombre, 'n', n, 'w', w, 'saltos', maximos, 'unidades Q', len(U),
          'monomios',len(H), 'grado',max(map(sum,H)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Requiere aserciones activas')
    alarm(20)
    A = (((0,1,2,3),(4,8),(5,9)),(2,2,1,1,4))
    B = (((0,4,5,6,7),),(1,1,1,1,1,5))
    X = (((1,4),(2,5),(3,6)),(2,2,2,1,1,1,1))
    Y = (((1,5),(2,6),(3,7),(0,9)),(2,2,2,1,2,1))
    Z = (((1,6,9),(0,8),(2,7),(3,5)),(2,2,2,1,3))
    control('livianos_y_pesados',10,4,(),
            ((1,*X),(3,*Y),(2,*Z)),((6,*A),(4,*B)))
    control('solo_pesados',10,4,(),((6,*A),(4,*B)))
    control('dos_cadenas_livianas',10,5,(),
            ((3,Y[0],(2,2,1,1,2,2)),(1,*A)),
            ((1,X[0][:2],(1,1,1,1,1,2,2,1)),(4,*B)))
    control('dos_ternas_y_K_seis',12,3,((0,1,2,3,4,5),),
            ((2,((0,6,7),(1,8,9)),(1,1,1,1,1,1,3,3)),),
            ((5,((2,6),(3,7),(4,8)),(1,2,1,2,1,2,1,1,1)),))
    control('colineales',5,2,(),
            ((1,((0,1,2,3,4),),(5,)),),((4,(),(1,)*5),))
    control('un_exterior',1,3,(),((1,(),(1,)),(4,(),(1,))))
    P, R = (1,1,1,3,1), (3,2,2)
    for esperado in (1,2):
        datos = tuple(x-y for x,y in zip(extremos(P),extremos(R)))
        print('diferencias de extremos', datos)
        assert max(datos)==esperado
        P,R = P[::-1],R[::-1]
    alarm(0)
