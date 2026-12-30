"""Control propio de Promover un centro. Activar aserciones."""
from collections import Counter
from itertools import combinations
from random import Random

def incidentes(s,U,V,P,libres,rng):
    # Asignamos puntos exteriores, sin repetir parejas.
    lotes=[P]+U+V+[[k] for k in libres]
    for _ in range(120):
        pares=set()
        salida=[[] for _ in lotes]
        lista=[(i,k) for i,p in enumerate(lotes) for k in p if k>1]
        disponibles=[set(range(s)) for _ in lotes]
        for i,k in sorted(lista,key=lambda v:-v[1]):
            puntos=disponibles[i]
            for _ in range(120):
                if len(puntos)<k:break
                x=sorted(rng.sample(sorted(puntos),k))
                p=set(combinations(x,2))
                if p&pares:continue
                puntos.difference_update(x)
                pares.update(p)
                salida[i].append(x)
                break
            else:break
        else:
            for i in range(len(U)+len(V)+1):
                salida[i].extend([j] for j in sorted(disponibles[i]))
                assert sorted(map(len,salida[i]))==sorted(lotes[i])
            return salida
    return None

def numerador(s,g,U,V,rectas,a,b):
    pesos=[b]*(s+g)+[2*b]+[a]*len(U)+[a+b]*len(V)
    n=sum(pesos)
    lineas=[list(range(s,len(pesos)))]
    for j,f in enumerate(rectas):
        c=s+g+j
        for l in f:lineas.append(l+([c] if c<len(pesos) else []))
    pares=set(combinations(range(len(pesos)),2))
    for l in lineas:
        for e in combinations(l,2):pares.remove(e)
    lineas+=sorted(pares)
    p=[0]*(n+1)
    p[0]=1
    grado=Counter()
    for l in lineas:
        p[n-sum(pesos[i] for i in l)]-=1
        grado.update(l)
    for i,w in enumerate(pesos):p[n-w]+=grado[i]-1
    p[n]-=1-len(pesos)+sum(len(l)-1 for l in lineas)
    return p

def composiciones(s,U,V,P,libres,g):
    d=s+g+1
    q=[k-2 for f in U for k in f if k>=3]+[k-1 for f in V for k in f if k>=2]
    B=sum(k-1 for f in U for k in f)
    assert B>=s and len(q)>=2 and (s%2==0 or sum(a%2 for a in q)>len(U))
    assert s-len(P)+2*sum(q)+sum(k-2 for k in libres)<=s
    U2=[]
    falta=B-s
    for _ in U[1:]:
        t=min(falta,s//2)
        U2.append([2]*t+[1]*(s-2*t))
        falta-=t
    assert falta==0
    V2=[[k+1 for k in q]+[1]*(s-sum(q)-len(q))]+[[1]*s for _ in V]
    assert all(sum(f)==s for f in U2+V2)
    conos=[]
    c=0
    for k in [g+1]+V2[0]:
        if k>=3:conos.append((c,0,d-c-k))
        c+=k
    assert c==d
    r=max(q)-1
    M=max(P)
    c=g+r
    pp=sorted(P,reverse=True)
    while pp and c+pp[0]<=d-2:
        k=pp.pop(0)
        conos.append((0,c,d-c-k-2))
        c+=k
    assert pp and len(pp)<len(P)
    c=M+1
    for k in pp+[v-2 for v in libres]:
        conos.append((c,d-c-k-2,0))
        c+=k
    assert c<=d-2-r
    assert all(min(v)>=0 for v in conos)
    assert all(sum(map(max,v,w))>=d-2 for v,w in combinations(conos,2))
    return conos,U2,V2,d-2-r-c

def puro(I,r):
    for (x,z),h in I.items():
        assert h>0 and (x==0 or I[x-1,z]>=h) and (z==0 or I[x,z-1]>=h)
        if max(I.get((x+1,z),0),I.get((x,z+1),0))<h:assert x+z+h==r+1

def ideal(s,g,U,V,conos,a,b):
    d=s+g+1
    # Altura exclusiva en Y por cada posición del plano XZ.
    H={}
    for x in range(d-2):
        for z in range(d-2-x):
            alto=d-2-x-z
            for i,j,k in conos:
                if x>=i and z>=k:alto=min(alto,j)
            if alto:H[x,z]=alto
    puro(H,d-3)
    H={(b*x+i,b*z+j):b*h for (x,z),h in H.items() for i in range(b) for j in range(b)}
    masa=b*d
    for coste,lista in [(a+b,V),(a,U)]:
        for f in lista:
            c=masa-b*s
            perfil=[b*s]*c
            for k in f[:-1]:
                c+=b*k
                perfil.extend([masa-c]*(b*k))
            assert c+b*f[-1]==masa
            assert all(x<len(perfil) and z<perfil[x] for x,z in H)
            H={(x,z):coste+H.get((x,z),0) for x,alto in enumerate(perfil) for z in range(alto)}
            masa+=coste
            puro(H,masa-3)
    # De las columnas a (1-t)^3 H(t).
    result=[0]*(masa+1)
    for (x,z),h in H.items():
        result[x+z]+=1;result[x+z+h]-=1
    for _ in range(2):
        for i in reversed(range(1,len(result))):result[i]-=result[i-1]
    return result

def perfiles():
    def fila(s,largas,rellenar):
        r=s-sum(largas)
        k=r//2 if rellenar else 0
        return largas+[2]*k+[1]*(r-2*k)
    for s in range(6,20):
        for u,t in ((2,0),(2,2),(3,1),(4,0)):
            U=[fila(s,[3],True),fila(s,[3]*(1+s%2),True)]
            for j in range(u-2):U.append(fila(s,[3] if s%2 else [2],False))
            V=[[1]*s for _ in range(t)]
            margen=s-2*(2+s%2+(u-2)*(s%2))
            if margen<0:continue
            perfiles=[(U,V,[1]*s,[])]
            if margen>=1:perfiles.append((U,V,[2]+[1]*(s-2),[]))
            if margen>=4:
                perfiles.append((U,V,[3]+[1]*(s-3),[3,3]))
            if t and margen>=4:
                perfiles.append((U,[fila(s,[3],False)]+V[1:],[1]*s,[]))
            if s>=12 and margen>=4:
                perfiles.append(([fila(s,[5],True)]+U[1:],V,[1]*s,[]))
            for U1,V1,P,F in perfiles:yield s,U1,V1,P,F

rng=Random(18)
conteo=Counter();curvas=0
for s,U,V,P,F in perfiles():
    rectas=incidentes(s,U,V,P,F,rng)
    if rectas is None:
        raise ValueError((s,U,V,P,F))
    for g in (0,1,3):
        conos,W,Z,margen=composiciones(s,U,V,P,F,g)
        for a,b in ((1,2),(2,2),(1,3),(4,2)):
            p=numerador(s,g,U,V,rectas,a,b)
            q=ideal(s,g,W,Z,conos,a,b)
            assert p==q
            curvas+=len(p)
            conteo[len(U),len(V),s%2]+=1
print('Casos por u, t y paridad de s')
for clave,valor in sorted(conteo.items()):print(*clave,valor)
print('Ideales',sum(conteo.values()),'coeficientes',curvas)
