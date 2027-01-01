"""Control independiente. Python 3.10 o posterior, sin bibliotecas externas."""
from collections import Counter
from itertools import combinations
from math import comb
import platform

def techo(n,d):
    return (n+d-1)//d

def cotas(q):
    m=q*q+q+1
    k0=min(m,(3*m-6)//q)
    k1=3*q+2
    while q*k1+3*techo(k1,q+1)>3*m:
        k1-=1
    assert q*k1+3*techo(k1,q+1)<=3*m<q*(k1+1)+3*techo(k1+1,q+1)
    assert q+1<=min(k0,k1)<=max(k0,k1)<=3*q+2
    if q==2:assert (k0,k1)==(7,6)
    if q>=3:assert k0<m
    return k0,k1

def grupos(q):
    # Conjuntos de diferencias cíclicos de órdenes dos y tres.
    m=q*q+q+1
    A={2:(0,1,3),3:(0,1,3,9)}[q]
    assert sorted((a-b)%m for a in A for b in A if a!=b)==list(range(1,m))
    return [frozenset((a+i)%m for a in A) for i in range(m)]

def subconjuntos(q):
    lineas=grupos(q);m=len(lineas)
    k0,k1=cotas(q)
    cuenta=Counter()
    top=[0,0]
    for u in range(1<<m):
        S=frozenset(x for x in range(m) if (u>>x)&1)
        if any(S<=L for L in lineas):continue
        # La restricción se reconstruye generando rectas desde sus parejas.
        R=set()
        for a,b in combinations(S,2):
            L,=[L for L in lineas if a in L and b in L]
            R.add(L&S)
        k=len(S);v=len(R)
        e=sum(sum(i in L for L in R)-1 for i in S)
        v1=sum(len(H&S)==1 for H in lineas)
        assert e==q*k-v1 and v<=m-v1
        # Cobertura mínima por búsqueda en anchura, usando solo rectas de R.
        fr={frozenset()};rho=0
        while S not in fr:
            fr={D|H for D in fr for H in R}
            rho+=1
        assert rho>=techo(k,q+1)
        if e<=3*v-6:
            assert q*k<=3*m-6-2*v1 and k<=k0
            cuenta["sin borde"]+=1;top[0]=max(top[0],k)
        if e<=3*(v-rho):
            assert q*k+3*techo(k,q+1)<=3*m-2*v1 and k<=k1
            cuenta["con borde"]+=1;top[1]=max(top[1],k)
        cuenta["rango tres"]+=1
    assert cuenta["rango tres"]=={2:92,3:8035}[q]
    print("Orden",q,dict(cuenta),"máximos por desigualdad",top)

def verificar_grafo():
    # Las filas de FLUJOS_DEBILES.md §7 se etiquetan X,BC,DEF,GH,IJK,LMN.
    # Se unen D-G, F-H e I-L, con nombres finales D,F,L.
    masa=dict.fromkeys("XBCE",2)|dict.fromkeys("DFJK",3)|dict.fromkeys("LMN",1002)
    pesos=dict.fromkeys("XB XC BC BD CE CF DE EF DF DL LJ JK".split(),1)
    pesos.update(dict.fromkeys("DJ FK JM KN".split(),2))
    pesos["LM"]=pesos["MN"]=1000
    arcos=[list(zip("XCFFKN",[2,1,1,1,1,1000])),
           list(zip("NML",[1002,2,2])),
           list(zip("LLDDBX",[1000,1,1,1,1,2]))]
    # Certificado plano. Caras interiores del grafo de nodos, sin el vértice exterior.
    caras="XCB BCED CFE DEF DFKJ DJL LJM JKNM".split()
    exterior="XCFKNMLDB"
    assert len(masa)-len(pesos)+len(caras)+1==2
    for arco in arcos:assert sum(d for _,d in arco)==1006
    assert all(w<min(masa[i],masa[j]) for (i,j),w in pesos.items())
    contar=Counter()
    sucesor={i:{} for i in masa}
    for ciclo in caras+[exterior[::-1]]:
        assert len(set(ciclo))==len(ciclo)
        for j,i in enumerate(ciclo):
            x=ciclo[j-1];y=ciclo[(j+1)%len(ciclo)]
            contar[x+i]+=1
            sucesor[i][x]=y
    assert contar==Counter(list(pesos)+[e[::-1] for e in pesos])
    for i,d in sucesor.items():
        ini=next(iter(d));x=ini;c=0
        while True:
            x=d[x];c+=1
            if x==ini:break
            assert c<len(d)
        assert c==len(d)
    paseo="".join(i for arco in arcos for i,_ in arco)
    assert "".join(i for l,i in enumerate(paseo)if i!=paseo[l-1])==exterior[1:]+exterior[:1]
    # Todos los conjuntos de vértices sin el exterior: cortes y pesos.
    n=0;minimo=100
    for b in range(1<<len(masa)):
        U={p for i,p in enumerate(masa) if b>>i&1}
        valor=sum(masa[i] for i in U)-sum(d for (i,j),d in pesos.items() if i in U and j in U)
        assert valor>=max((masa[i] for i in U),default=0)
        assert all(sum(d for i,d in arco if i in U)<=valor for arco in arcos)
        if U:
            corte=sum((i in U)!=(j in U) for i,j in pesos)+sum(i in U for i in paseo)
            minimo=min(minimo,corte);assert corte>=3
        n+=1
    # Marcados explícitos en los siete ensayos.
    T=[];marcas=[];L=grupos(2)
    for p in range(7):
        lineas=sorted(L,key=lambda l: (p not in l,sorted(l)))
        mapa=dict(zip(lineas,"LMNDFJK"))
        puntos=[p,p]+[i for i in range(7) if i!=p for _ in range(2)]
        aristas="LM MN XB XC BC BD CE CF DE EF DF DL LJ JK".split()
        cancel=dict(zip("XBCE","DJ FK JM KN".split()))
        a=[1000 if i==p else 1 for i in range(7)]
        assert 1000>len(masa)*sum(a[i] for i in range(7) if i!=p)
        assert all(masa[x]==sum(a[i]for i in l) for l,x in mapa.items())
        assert all(pesos[e]==a[i] for e,i in zip(aristas,puntos))
        assert all(masa[x]==pesos[e]for x,e in cancel.items())
        assert set(mapa.values()).isdisjoint(cancel) and set(mapa.values())|set(cancel)==set(masa)
        assert set(aristas).isdisjoint(cancel.values()) and set(aristas)|set(cancel.values())==set(pesos)
        etiquetas={x:l for l,x in mapa.items()}|cancel
        T.append({i for i,w in masa.items()if w>=a[p]})
        assert T[-1]==set("LMN")
        assert {e for e,d in pesos.items()if d>=a[p]}=={"LM","MN"}
        assert all(any(i in T[-1] for i,_ in arco)for arco in arcos)
        marcas.append((mapa,etiquetas))
    cambios=[]
    for p,q in combinations(range(7),2):
        l,=[l for l in L if p in l and q in l]
        cambio1=marcas[p][0][l]!=marcas[q][0][l]
        cambio2=any(marcas[p][1][i]!=marcas[q][1][i]for i in T[p]&T[q])
        assert cambio2 and (cambio1 or cambio2)
        cambios.append(cambio1)
    assert len(cambios)==21
    print("Fano, controles por subconjunto",n,"corte mínimo con exterior",minimo,
          "conflictos",len(cambios),"también con cambio de nodo de pq",sum(cambios))

def numericas():
    for q in range(2,10001):
        m=q*q+q+1
        for K in cotas(q):
            c=techo(m*(m-K),2*K)
            assert K*(m+2*c)>=m*m>K*(m+2*c-2)
            # El grafo unión de K cliques equilibrados es el extremal de Turán.
            a,r=divmod(m,K)
            assert c<=r*comb(a+1,2)+(K-r)*comb(a,2)
    print("Cotas K0 y K1 comprobadas para q entero de 2 a 10000")

if __name__=="__main__":
    assert __debug__
    print("Python",platform.python_version())
    numericas()
    verificar_grafo()
    for q in (2,3):subconjuntos(q)
