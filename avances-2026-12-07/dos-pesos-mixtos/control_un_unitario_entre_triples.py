"""Comprobación de Un unitario entre dobles y triples de varios rayos."""
from collections import Counter
from itertools import combinations,product
from random import Random

cont=Counter()

def control(R,L):
    # Los puntos se indican por (rayo, posición).
    I=range(len(R))
    peso={(i,j):v for i,r in enumerate(R) for j,v in enumerate(r)}
    d=[r.count(2) for r in R]
    t=[r.count(3) for r in R]
    g=[sum(v for v in r if v<=2) for r in R]
    E=[i for i in I if g[i] and g[i]%2==0]
    U=[i for i in I if 1 in R[i]]
    altos=[i for i in I if max(R[i])>3]
    assert len(R)>=2 and min(map(len,R))>=1
    assert len(altos)<=1 and sum(r.count(1) for r in R)<=1
    restantes={(x,y) for x,y in combinations(sorted(peso),2) if x[0]!=y[0]}
    tipos={}
    for l in L:
        assert len(set(x[0] for x in l))==len(l)>=3
        for p in combinations(sorted(l),2):restantes.remove(p)
        tipos[tuple(l)]=tuple(sorted(peso[x] for x in l))
    for p in restantes:tipos[p]=tuple(sorted(peso[x] for x in p))
    # Recuento directo por transversales completas.
    meta=Counter()
    for l,v in tipos.items():
        assert sum(v)<=6
        for h in range(sum(v)-1):
            c=(len(l)-1)*(h+1)-sum(max(h+1-a,0) for a in v)
            meta[h]+=c
    b=Counter();activos=Counter()
    for l,v in tipos.items():
        if v==(1,2,2):b.update(i for i,j in l if peso[i,j]==2)
        if v==(1,2,3):activos.update(i for i,j in l if peso[i,j]==3)
    assert sum(activos[i] for i in E)<=sum(d[i]-b[i] for i in E)
    elegir=0
    if altos:
        if altos[0] in E:
            E.remove(altos[0])
            E.insert(0,altos[0])
    elif U and g[U[0]]==1 and len(E)>=2:
        a,j,i=max((activos[i],E[k-1],i) for k,i in enumerate(E)
                   if activos[i]<=d[E[k-1]]-b[E[k-1]])
        E=[l for l in E if l not in (i,j)]+[j,i]
    if U and g[U[0]]==1 and E:elegir=activos[E[-1]]
    orden=E+U
    W=[[],[]]
    for a,v in tipos.items():
        if v in ((2,2,2),(1,2,2)):
            x=min(a,key=lambda p:orden.index(p[0]))
            assert peso[x]==2
            W[1 in v].append(x)
    al,be=map(Counter,W)
    # Solo se guardan las marcas.
    marcas=set();x=0;libres=[]
    for pos,i in enumerate(orden):
        despues=orden[pos+1:]
        D=sum(d[k] for k in despues)
        eps=int(bool(U) and i!=U[0])
        for j,v in enumerate(R[i]):
            if v!=2:continue
            a=al[i,j];c=be[i,j]
            assert 2*a+c<=D and c<=eps
            y=0
            if eps:
                marcas.add((x+1,2*c));y=2*c+1
                if elegir and i==E[-2] and c==0:libres.append(x)
            for h in [4]*a+[2]*(D-2*a-c):
                y+=h;marcas.add((x+1,y-1))
            assert y==sum(g[k] for k in despues)
            x+=2
    assert len(libres)>=elegir
    P=0
    for pos,i in enumerate(orden):
        X=sum(g[k] for k in orden[:pos]);Y=sum(g[k] for k in orden[pos+1:])
        x=X+3*P
        if not t[i]:continue
        for j in range(t[i]):
            salvar=j==0 and any((3*p,0) in marcas for p in range(P))
            if salvar:
                assert i in U and X>=2
                cont['desplazamientos']+=1
            marcas={(u,v+3) if u<x else (u+3,v) for u,v in marcas}
            H=[2]*int(salvar)+[3]*P+[2]*(X//2-int(salvar))
            V=[2]*(Y//2)+[1]*(Y%2)
            if Y>=3 and j<activos[i]:V=[3]+[2]*((Y-3)//2)
            ajustar={k+3*P for k in libres[:elegir]} if j==0 and Y==1 else set()
            cont['rectángulos alargados']+=len(ajustar)
            if len(ajustar)>=2:cont['correcciones simultáneas']+=1
            u=0
            for h in H:
                if u in ajustar:
                    assert h==2 and (u+1,3) in marcas
                    ajustar.remove(u)
                else:marcas.add((u+h-1,2))
                u+=h
            assert u==x and not ajustar
            y=0
            for h in V:
                y+=h;marcas.add((x+2,y-1))
            assert y==Y
        P+=t[i]
    G=[g[i]+3*t[i] for i in orden]
    presentes=set(orden)
    def anteponer(i):
        presentes.add(i)
        G.insert(0,0)
        for j,v in enumerate(R[i]):
            if v==3:insertar((i,j))
    def insertar(p):
        nonlocal marcas
        a=peso[p]
        z=sorted((sum(peso[e] for e in l if e!=p and e[0] in presentes and peso[e]<4)
                  for l in tipos if p in l),reverse=True)
        assert sum(z)==sum(G[1:]) and max(z,default=0)<=6-a
        marcas={(u+a,b) for u,b in marcas}
        y=0
        for h in z:
            if h:
                y+=h
                marcas.add((a-1,y-1))
        G[0]+=a
    for i in I:
        if not g[i] and t[i]:anteponer(i)
    if altos:
        i=altos[0]
        if i in U:
            G.reverse();marcas={(v,u) for u,v in marcas}
            cont['trasposiciones']+=1
        if i not in presentes:
            presentes.add(i);G.insert(0,0)
        for j,v in enumerate(R[i]):
            if v>3:insertar((i,j))
    # Se recomputan las edades desde el borde superior y derecho.
    D={};x=sum(G)
    for i in reversed(range(len(G))):
        for _ in range(G[i]):
            x-=1
            for y in reversed(range(sum(G[i+1:]))):
                n=0 if (x,y) in marcas else 1+min(D.get((x,y+1),9),D.get((x+1,y),9))
                assert 0<=n<=4
                D[x,y]=n
    assert marcas<=set(D) and sum(peso.values())==sum(G)
    assert Counter(D.values())==meta
    cont['tableros']+=1;cont['celdas']+=len(D)
    if U:cont['con unitario']+=1
    if altos:cont['pesos altos']+=1

def largas(R,rng):
    # Selección con semilla fija de subconjuntos sin repetir parejas.
    P={(i,j):v for i,r in enumerate(R) for j,v in enumerate(r)}
    cubiertas=set()
    T=[l for l in combinations(sorted(P),3)
       if len(set(x[0] for x in l))==3 and sum(P[x] for x in l)<=6]
    rng.shuffle(T);L=[]
    for l in T:
        p=set(combinations(l,2))
        if p&cubiertas:continue
        L.append(l);cubiertas.update(p)
    return L

if __name__=='__main__':
    rng=Random(54)
    op=[[2],[3],[2,2],[2,3],[2,3,3]]
    for n in range(1,5):
        for bloque in product(op,repeat=n):
            for eje in ([],[1],[1,3],[1,2,3]):
                R=list(bloque)+([eje] if eje else [])
                if len(R)<2:continue
                control(R,largas(R,rng))
    print('Órdenes pequeños',sorted(cont.items()))
    for n in (1,2,3,8,15,31):
        # Empate exacto en (1), todos activos.
        for k in range(2,7):
            R=[[2]*n+[3]*n for _ in range(k)]+[[1,3]]
            L=[((k,0),(i,n+j),((i+1)%k,j)) for i in range(k) for j in range(n)]
            control(R,L)
    print('Con los empates',sorted(cont.items()))
    for n in range(1,8):
        for h in ([4],[4,3],[2,3,4],[1,3,4,4],[1,4]):
            R=[[2,2] for _ in range(n)]+[h]
            if 1 not in h:R+=[[1]]
            control(R,largas(R,rng))
        control([[1],[3,5]],[])
        control([[5],[1]],[])
    print('Con los pesos altos',sorted(cont.items()))
    for k in ('desplazamientos','rectángulos alargados','correcciones simultáneas','trasposiciones'):
        assert cont[k]>0
