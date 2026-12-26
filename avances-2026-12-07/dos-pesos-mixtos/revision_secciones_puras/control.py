"""Verificación independiente de pilas virtuales. Solo biblioteca estándar."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb


def geometrias(m):
    puntos = range(m)
    pares = frozenset(combinations(puntos,2))
    largas = [L for j in range(3,m) for L in combinations(puntos,j)]
    usados = [frozenset(combinations(L,2)) for L in largas]

    def recorrer(i,presentes,libres):
        yield presentes+tuple(sorted(libres))
        for j in range(i,len(largas)):
            if usados[j] <= libres:
                yield from recorrer(j+1,presentes+(largas[j],),libres-usados[j])

    yield from recorrer(0,(),pares)


def pila_real(orden,lineas,w):
    previos=set()
    filas=[]
    for i in orden:
        partes = [sum(w[j] for j in L if j in previos) for L in lineas if i in L]
        no_nulas = tuple(sorted((x for x in partes if x),reverse=True))
        if len(no_nulas)>=2:
            filas.append((w[i],no_nulas))
        previos.add(i)
    return tuple(filas)


def anidada(filas):
    antiguas = [()]
    desplazamiento = 0
    opciones = []
    for espesor,partes in filas:
        candidatas=[]
        for palabra in set(permutations(partes)):
            cortes=tuple(sum(palabra[:q]) for q in range(1,len(palabra)))
            if any(all(any(x<=z<=x+desplazamiento for z in cortes) for x in prev)
                   for prev in antiguas):
                candidatas.append(cortes)
        if not candidatas:
            return False
        antiguas,desplazamiento=candidatas,espesor
    return True


def explorar(w, comprobar_anidamiento=False):
    m,n=len(w),sum(w)
    maximo=comb(m-1,2)
    suma={0}
    for j in range(1,n+1):
        if any(j-t in suma for t in w):
            suma.add(j)
    # Cada parte, espesor o prefijo deja un complemento en el semigrupo.
    valores=sorted(j for j in suma if n-j in suma)
    pos=valores[1:]
    salto=(16*n*n).bit_length()
    U={x:1 << (i*salto) for i,x in enumerate(valores)}

    metas={}
    reales=0
    for L in geometrias(m):
        incidencia=Counter(i for l in L for i in l)
        beta=1-len(L)+sum(incidencia[i]-1 for i in range(m))
        assert 1<=beta<=maximo
        num=U[n]-sum(U[sum(w[i] for i in l)] for l in L)
        num+=sum((incidencia[i]-1)*U[w[i]] for i in range(m))-beta
        # Se guardan todas las pilas reales sin distinguir el orden interno de las partes.
        temp=metas.setdefault(num,set())
        for orden in permutations(range(m)):
            temp.add(pila_real(orden,L,w))
        reales+=1

    @lru_cache(None)
    def particiones(P,tope,cupo):
        if P==0:
            return [()]
        if not cupo:
            return []
        return [(x,)+resto for x in pos if x<=tope and x<=P and P-x in U
                for resto in particiones(P-x,x,cupo-1)]

    @lru_cache(None)
    def fila(P,cupo):
        resultado=[]
        for grosor in pos:
            if P+grosor not in U:
                continue
            for partes in particiones(P,P,cupo+1):
                if len(partes)<2:
                    continue
                coste=len(partes)-1
                if P+grosor<n and coste==cupo:
                    continue
                aporte=U[P+grosor]-U[P]+coste*(U[grosor]-1)
                aporte+=sum(U[x]-U[x+grosor] for x in partes)
                resultado.append((coste,aporte,(grosor,partes)))
        return resultado

    con_serie=set()
    ajenas=[]
    def extender(P,acum,cupo,filas):
        if P==n:
            if acum in metas:
                con_serie.add(filas)
                if filas not in metas[acum]:
                    ajenas.append(filas)
            return 1
        return sum(extender(P+j[0],acum+a,cupo-c,filas+(j,))
                   for c,a,j in fila(P,cupo))

    conteo=sum(extender(b,0,maximo,()) for b in pos if b<n)
    esperadas=set().union(*metas.values())
    assert esperadas<=con_serie
    print(w, reales,len(metas),conteo,len(con_serie),len(ajenas))
    if comprobar_anidamiento:
        soluciones=[r for r in ajenas if anidada(r)]
        print('Ajenas con anidamiento',len(soluciones),'ejemplo',soluciones[:1])
    else:
        assert len(metas)==reales and not ajenas


def verificar_levantamiento(a):
    q=1<<len(a)
    L=sum(a)*q
    w=tuple(L*t+q-(1<<i) for i,t in enumerate(a))
    n=sum(w)
    cuenta=[0]*(n+1)
    cuenta[0]=1
    for v in w:
        for x in range(v,n+1):
            cuenta[x]+=cuenta[x-v]
    assert cuenta[n]==1
    for mascara in range(q):
        I=[i for i in range(len(a)) if (mascara>>i)&1]
        assert sum(w[i] for i in I)//L==sum(a[i] for i in I)
    return w


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Ejecutar con las aserciones activas.')
    print('Pesos, geometrías, series, pilas probadas, coincidencias, ajenas')
    for m in range(3,7):
        M=m*(2**m)+1
        explorar(tuple(M+2**j for j in range(m)))
    for m in range(3,7):
        a=tuple(1+(i*i%3) for i in range(m))
        explorar(verificar_levantamiento(a))
    explorar((1,2,4,8),True)
    explorar((1,2,3,4),True)
