"""Construye una pared prescrita en la ampliación genérica de peso normalizado uno."""
from collections import Counter
from math import comb
from random import Random
from panales_genericos import lineas, construir_panal


def prueba(pts,pesos,r,b,w):
    # El último punto de las coordenadas es la excepción de masa original w.
    todos=lineas(pts);p=len(pts)-1
    Q=lineas(pts[:-1]);gr=[s-{p} for s in todos if p in s]
    assert sorted(i for g in gr for i in g)==list(range(p))
    pesos_l=[sum(pesos[i] for i in L) for L in Q]
    K=max(pesos_l);D=r+sum(pesos);d=D-3
    a=8*(K+1)
    plan={};c=0;t=len(gr)+1
    for j,g in enumerate(gr,1):
        c+=r*j//t-r*(j-1)//t
        s=sum(pesos[i] for i in g);plan[frozenset(g)]=(c,s);c+=s
    c+=r-r*(t-1)//t
    assert c==D
    origen=[]
    for L,s in zip(Q,pesos_l):
        if s>=3 and frozenset(L) in plan:
            c,_=plan[frozenset(L)]
            origen.append((s,{(c,0)},'pared'))
    preparadas=[];maxz=0
    for i,wi in enumerate(pesos):
        if wi<2:continue
        f=sum(i in g for g in Q)
        for j in range(2*t):
            # La primera pieza exige suficientes caras; repartimos las otras en ciclos.
            v=r*(j+1)//(2*t)-r*j//(2*t)
            G=construir_panal(v,f if j==0 else 1,a)
            zmin=min(y for x,y in G);xmin=min(x for x,y in G)
            zmax=max(y for x,y in G)-zmin
            if not j and frozenset([i]) in plan and wi>=3:
                c,_=plan[frozenset([i])]
                xx=min(x for x,y in G if y==zmin)
                S={(c+x-xx,y-zmin) for x,y in G}
                assert (c,0) in S
                origen.append((wi+1,S,'pared'))
                maxz=max(maxz,zmax)
            else:preparadas.append((wi+1,{(x-xmin,y-zmin) for x,y in G},zmax))
    zbase=maxz+4*K+1
    for s,S,alto in preparadas:
        origen.append((s,{(x,z+zbase) for x,z in S},'resto'));zbase+=alto+4*K+1
    for L,s in zip(Q,pesos_l):
        if s>=3 and frozenset(L) not in plan:
            origen.append((s,{(0,zbase)},'resto'));zbase+=4*K+1
    for s,S,_ in origen:
        assert min(x for x,z in S)>=0 and max(x+z for x,z in S)<=D-s
    ix=D+1;total=0;ant=None
    for j in range(K-1):
        F=set()
        for s,S,_ in origen:
            slack=s-3-j
            if slack<0:continue
            n0=len(F)
            for x,z in S:
                for i in range(slack+1):
                    for k in range(slack-i+1):F.add((x+i)*ix+z+k)
            assert len(F)-n0>0
        if ant is not None:assert F=={v for v in ant if v+1 in ant and v+ix in ant}
        ant=F;total+=len(F)
        pred=0
        def T(s):return comb(s-1-j,2) if s>=j+3 else 0
        for s in pesos_l:pred+=T(s)
        for i,s in enumerate(pesos):pred+=r*T(s+1)-(r+sum(i in g for g in Q)-1)*T(s)
        assert pred==len(F)
    for grupo,(c,s) in plan.items():
        if s<3:continue
        # Las esquinas ausentes siguen fuera a escala b.
        hay=any(z==0 and x<=c and D-m-x<=D-s-c for m,G,_ in origen for x,z in G)
        assert hay
        c2=b*c;lado=b*(D-s-c)
        assert any(z==0 and b*x<=c2 and b*(D-m-x)<=lado for m,G,_ in origen for x,z in G)
    # La incorporación final usa la identidad algebraica en t=1.
    # La anchura w en la normal suma exactamente w veces las bases de la contracción.
    grupos_q=[b*s for _,s in plan.values()]+[b]*r
    nuevo=w*(b*D* b*D-sum(z*z for z in grupos_q))//2
    assert nuevo==w*sum(z*(b*D-z) for z in grupos_q)//2
    return len(gr),sum(s>=3 for _,s in plan.values()),total


def main():
    rng=Random(8403);st=Counter()
    casos=[([(0,0),(1,0),(0,1),(2,2)],[4,1,2]),
           ([(0,0),(1,0),(0,1),(2,1),(3,0)],[3,2,1,4]),
           ([(1,0),(2,0),(0,1),(0,2),(1,1),(0,0)],[1,2,3,1,2])]
    for rep,(pts,ws) in enumerate(casos*2):
        r=70000
        a,g,n=prueba(pts,ws,r,[3,4,5,7,9,11][rep],1 if rep%2 else 8)
        st['geometrías']+=1;st['grupos antiguos']+=a;st['esquinas impuestas']+=g;st['monomios perdidos comprobados']+=n
    print(dict(st))


if __name__=='__main__':main()
