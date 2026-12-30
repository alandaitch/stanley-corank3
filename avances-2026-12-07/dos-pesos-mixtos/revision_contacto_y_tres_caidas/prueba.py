"""Comprobaciones independientes de Contacto y tres caídas. Python 3.10+."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb


def contactos():
    total = especiales = 0
    for d, u in product(range(10), repeat=2):
        if d + u == 0:
            continue
        s = 2 * d + u
        for q in range(d+1):
            for r, b, a in product(range(6), repeat=3):
                if 3*r + 2*b + a + 4*q <= s:
                    continue
                if u and r+b+a == 0:
                    continue
                sal = [1]*a + [2]*b + [3]*r
                # Prueba con el menor elemento inicial de las partes cortas.
                h = int(s % 4 == 1)
                if h:
                    assert sal
                    especiales += 1
                sal[h:h] = [4]*q
                evita = {sum(sal[:j])+1 for j, x in enumerate(sal) if x == 4}
                par = 1 if not h else (sal[0]+1) % 2
                assert s not in evita
                evita &= set(range(1, s))
                huecos = sorted(set(range(1, s)) - evita, reverse=True)
                evita.update([x for x in huecos if x % 2 == par][:d-len(evita)])
                cs = [0] + [x for x in range(1, s+1) if x not in evita]
                assert Counter(y-x for x,y in zip(cs,cs[1:])) == Counter([1]*u+[2]*d)
                cuts = list(accumulate(sal))
                for t in cs[1:]:
                    assert any(t <= z <= t+2 for z in cuts)
                total += 1
    print('Contactos con dos rayos finales',total,'con inicio especial',especiales)


def edades(tab,marcas):
    # Distancia calculada fila por fila, sin usar la edad propuesta.
    d = {}
    for i,j in sorted(tab, reverse=True):
        d[i,j] = 0 if (i,j) in marcas else 1+min(d.get((i+1,j),999),d.get((i,j+1),999))
    assert max(d.values()) < 999
    return d


tabla = {
(4,0,0,1): '1010 2121 0210 1321',
(4,0,0,2): '1010 2121 3210 0321',
(6,0,0,3): '1010 2121 3210 0321 1210 0321',
(6,0,0,4): '0010 1121 2210 3321 3210 0321',
(7,-2,0,2): '1010 2121 3210 1021 2110 3221',
(7,-2,0,3): '1010 2121 3210 0321 1210 2321',
(2,0,1,1): '100 210 321',
}
usadas=set()


def pieza(estado,x=0,y=0):
    filas=tabla[estado].split()[::-1]
    return {(x+i,y+j):int(z) for j,row in enumerate(filas) for i,z in enumerate(row)}


def revisar_piezas():
    for estado in tabla:
        e=pieza(estado)
        m={p for p,t in e.items() if not t}
        ext={(i+a,j+b) for i,j in e for a,b in [(0,1),(1,0)]}-set(e)
        assert edades(set(e),m)==e
        con=edades(set(e)|ext,m|ext)
        assert all(c==con[p] for p,c in e.items())
        C,M,S,t=estado
        assert Counter(e.values()) == Counter({0:C+M+S,1:2*C+M-t,2:C,3:t})
    print('Piezas comparadas con y sin marcas exteriores',len(tabla))


def geometria(d=0,rotos=0,extra=0,ap=6):
    # Punto 0 y tres rayos con un unitario y d dobles cada uno.
    # Cuando d es cero se pasa a cinco rayos de unitarios.
    w=[ap]
    ray=[]
    for _ in range(3 if d else 5):
        v=[1]+[2]*d if d else [1]*21
        ray.append(list(range(len(w),len(w)+len(v))))
        w += v
    trans=[]
    if d:
        for i in range(3):
            a,b,c=ray[i],ray[i-1],ray[i-2]
            for j in range(d):
                if rotos:
                    rotos-=1
                else:
                    trans.append((a[0],b[j+1],c[j+1]))
    else:
        trans.append(tuple(a[0] for a in ray))
        if extra:
            trans.append(tuple(a[1] for a in ray[:4]))
    lines=[[0]+a for a in ray]+trans
    pendiente=set(combinations(range(len(w)),2))
    for l in lines:
        for ab in combinations(sorted(l),2):
            pendiente.remove(ab)
    trans=trans+sorted(pendiente)
    lines=lines+sorted(pendiente)
    incid=Counter(x for l in lines for x in l)
    n=sum(w)
    num=Counter({0:1})
    for l in lines:
        num[n-sum(w[i] for i in l)]-=1
    for x,c in incid.items():
        num[n-w[x]]+=c-1
    target=[sum(val*comb(j-i+2,2) for i,val in num.items() if i<=j) for j in range(n-2)]
    return ray,w,trans,target


def objetivo(tr,w):
    # Numerador de rango dos de cada recta, agrupado por monomios.
    z=Counter()
    for l in tr:
        a=[w[i] for i in l]
        z[0]+=len(a)-1
        z[sum(a)]+=1
        for t in a:
            z[t]-=1
    h=Counter({j:sum((j-k+1)*v for k,v in z.items() if k<=j) for j in range(4)})
    C,N=h[2],h[3]
    M=h[1]+N-2*C
    S=h[0]-C-M
    return h,C,M,S,N


def control(d,rotos,extra,ap):
    rays,w,tr,h=geometria(d,rotos,extra,ap)
    g=[sum(w[i] for i in r) for r in rays]
    G=sum(g)
    assert G-max(g)>=82 and len(set(g))==1
    hist,C,M,S,N=objetivo(tr,w)
    alturas=[]
    for i,t in enumerate(g):
        alturas+=[sum(g[i+1:])]*t
    T={(i,j) for i,k in enumerate(alturas) for j in range(k)}
    cajas=sorted((i,j) for i,j in T if not(i%4 or j%6) and (i+3,j+5) in T)
    cuadrados=sorted((i,j) for i,j in T if not(i%2 or j%2) and (i+1,j+1) in T)
    q=len(cuadrados)
    x=max(0,C-q)
    assert 2*x<=N
    plan=[]
    if N==1 and C<=3:
        plan=[(2,0,1,1)]
    else:
        exceso=min(N-2*x,x)
        plan=[(7,-2,0,3)]*exceso+[(7,-2,0,2)]*(x-exceso)
        r=max(0,N-3*x)
        plan += [(6,0,0,4)]*(r//4)
        if r%4:
            plan.append((6 if r%4==3 else 4,0,0,r%4))
    visit=set()
    marcas=set()
    dom=[]
    suel=[]
    for (a,b),p in zip(cajas,plan,strict=False):
        usadas.add(p)
        e=pieza(p,a,b)
        visit.update(e)
        marcas.update(v for v,z in e.items() if z==0)
        if p==(2,0,1,1):
            # Franja derecha de cuatro y tres celdas sueltas arriba.
            dom.extend([((a+3,b),(a+3,b+1)),((a+3,b+2),(a+3,b+3)),((a,b+3),(a+1,b+3))])
            suel.append((a+2,b+3))
            visit.update((a+i,b+j) for i,j in product(range(4),repeat=2))
        C-=p[0]
        M-=p[1]
    assert len(plan)<=len(cajas) and C>=0
    for a,b in cuadrados:
        if (a,b) in visit:
            continue
        visit.update((a+i,b+j) for i,j in product(range(2),repeat=2))
        if C:
            marcas.add((a+1,b+1))
            C-=1
        else:
            dom.extend([((a,b),(a+1,b)),((a,b+1),(a+1,b+1))])
    assert not C
    # Todas las celdas no cubiertas en columnas consecutivas.
    for i in range(0,G-1,2):
        if alturas[i+1]%2:
            dom.append(((i,alturas[i+1]-1),(i+1,alturas[i+1]-1)))
        for y in range(alturas[i+1]+1,alturas[i],2):
            dom.append(((i,y-1),(i,y)))
        if (alturas[i]-alturas[i+1])%2:
            suel.append((i,alturas[i]-1))
    assert len(suel)==len(rays)//2+(plan==[(2,0,1,1)])
    assert len(dom)>=M
    assert len(suel)+2*(len(dom)-M)+sum(p[2] for p in plan)==S
    marcas.update(suel)
    for j,(u,v) in enumerate(dom):
        marcas.add(v)
        if j>=M:
            marcas.add(u)
    age=edades(T,marcas)
    assert Counter(age.values())==hist
    # Recuperación por suma de columnas. Comparar todos los grados.
    delta=Counter()
    for (i,j),v in age.items():
        delta[i+j]+=1
        delta[G+ap-2-v]-=1
    hh=list(accumulate(delta[i] for i in range(len(h))))
    assert hh==h
    return len(h),len(marcas),x


if __name__=='__main__':
    contactos();revisar_piezas()
    casos=[(20,j,0) for j in [0,1,2,3,5,7,11,20,21,23,25]]
    casos.extend([(0,0,0),(0,0,1)])
    out=[control(*par,a) for par in casos for a in [1,7]]
    print('Geometrías con vértice de peso uno o siete',len(out),'coeficientes',sum(v[0] for v in out),'maximales',sum(v[1] for v in out),'máximo x',max(v[2] for v in out))
    print('Piezas usadas en geometrías',len(usadas))
