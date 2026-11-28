"""Paredes simultáneas para residuos independientes, incluidas las esquinas compartidas."""
from collections import Counter,defaultdict
from math import comb
from panales_genericos import lineas,construir_panal


def poner(pos,ij,local):
    i,j=ij;k=3-i-j
    for s,t in local:
        q=list(pos);q[i]+=s;q[j]+=t;q[k]-=s+t
        assert min(q)>=0
        yield tuple(q)


def control(Q,P,ws,r,b,aspec):
    t=len(P);ls=lineas(Q+P);n=len(Q);Qls=lineas(Q)
    assert all(sum(z>=n for z in L)<=2 for L in ls)
    total=sum(ws)+r;d=total-3
    M=lambda L:sum(ws[p] for p in L)
    K=max(M(l) for l in Qls);m=8*(K+1)
    req=defaultdict(set);paredes=[];gij={}
    for i in range(t):
        j,k=(h for h in range(3) if h!=i)
        ray=[(frozenset(q for q in L if q<n),{v-n for v in L if v>=n}) for L in ls if n+i in L]
        a=next((g for g,p in ray if j in p),frozenset());z=next((g for g,p in ray if k in p),frozenset())
        if j<t:gij[tuple(sorted((i,j)))]=M(a)
        if k<t:gij[tuple(sorted((i,k)))]=M(z)
        libres=[g for g,p in ray if len(p)==1 and g]
        partes=[];demandas=[]
        if a:partes.append(M(a));demandas.append((0,a))
        pos=sum(partes);ng=len(libres)+1
        for l,G in enumerate(libres,1):
            num=r*l//ng-r*(l-1)//ng;partes.extend([1]*num);pos+=num
            demandas.append((pos,G));partes.append(M(G));pos+=M(G)
        partes.extend([1]*(r-r*len(libres)//ng));pos=total-M(z)
        if z:partes.append(M(z));demandas.append((pos,z))
        assert sum(partes)==total
        for c,G in demandas:
            g=M(G)
            if g>=3:
                dest=[0]*3;dest[j]=c;dest[k]=total-c-g
                pos=tuple(dest);req[G].add(pos)
        paredes.append(partes)
    g0=construir_panal(6*m,1,m)
    g0={(x+3*m,y+4*m) for x,y in g0}
    g0.update((v,0) for v in range(3*m))
    g0.update((3*m,h) for h in range(4*m))
    assert len(g0)==13*m
    GS=[];solos=Counter();comp=Counter()
    for G,ubicaciones in req.items():
        g=M(G)
        if len(G)>1:
            assert G in Qls and len(ubicaciones)==1
            GS.append((g,set(ubicaciones)));continue
        p=next(iter(G))
        for loc in ubicaciones:
            zeros=[i for i in range(3) if loc[i]==0]
            ejes=zeros[:] if len(zeros)==2 else zeros+[next(i for i in range(3) if i not in zeros)]
            k=3-sum(ejes);loc0=list(loc);loc0[k]-=1
            GS.append((g+1,set(poner(loc0,ejes,g0))));comp[p]+=1
    ybase=r//4
    for p,a in enumerate(ws):
        if a<2:continue
        f=sum(p in L for L in Qls);G=construir_panal(r-comp[p]*len(g0),f,m)
        x0=r//8-min(x for x,y in G);y0=ybase-min(y for x,y in G)
        D=total-a-1
        S={(x+x0,y+y0,D-(x+x0)-(y+y0)) for x,y in G}
        assert min(min(v) for v in S)>=0;GS.append((a+1,S))
        ybase=max(y for x,y,z in S)+4*K+1
    for L in Qls:
        if M(L)<3 or frozenset(L) in req:continue
        x=r//8;y=ybase;z=total-M(L)-x-y;assert z>=0
        GS.append((M(L),{(x,y,z)}));ybase+=4*K+1
    for G,P0 in req.items():
        for v in P0:
            # Basta revisar los mínimos de cada cono sobre la cara del exponente cero.
            e=v.index(0)
            assert any(all(a<=b for a,b in zip(q,v)) for _,S in GS for q in S if q[e]==0)
    # Los ceros extremos sobre cada eje común controlan las caras de rango uno.
    for i in range(t):
        j,k=(h for h in range(3) if h!=i);pt=paredes[i]
        for ind,g in ((j,pt[0]),(k,pt[-1])):
            if ind<t:
                w=gij[tuple(sorted((i,ind)))]
                assert not w or w==g
    # Cálculo de numeradores del cubo evaluados en cuatro cuerpos primos.
    # Los puntos nuevos aportan exactamente r rayos simples y C(r,2) rectas nuevas.
    QW=[b*a for a in ws];spec=aspec
    def num(lin,weights):
        N=sum(weights)+r*b
        dat=Counter()
        for L in lin:dat[sum(weights[i] for i in L)]+=1
        for w in weights:dat[w+b]+=r
        dat[2*b]+=comb(r,2)
        co=Counter()
        for i,w in enumerate(weights):co[w]+=sum(i in l for l in lin)+r-1
        co[b]+=r*(len(weights)+r-2)
        # El término en grado N ajusta el valor en 1; el numerador se anula allí.
        co[0]=sum(dat.values())-sum(co.values())-1
        dat.subtract(co)
        return N,dat
    def valor(lin,weights,x,pr):
        N,dat=num(lin,weights)
        t=1-sum(c*pow(x,N-u,pr) for u,c in dat.items())
        return t*pow(pow(1-x,3,pr),-1,pr)%pr
    for x,pr in [(2,1000003),(3,1000033),(7,1000037),(11,1000039)]:
        F=valor(Qls,QW,x,pr)
        N=total*b
        def cor(a):return (1-pow(x,a,pr))*pow((1-x)%pr,-1,pr)%pr
        val=F*pow(x,sum(spec),pr)
        for i,parts in enumerate(paredes):
            # Escalera de rango dos.
            cnt=Counter(b*g for g in parts)
            num2=(1-sum(t*pow(x,N-u,pr) for u,t in cnt.items())+(len(parts)-1)*pow(x,N,pr))
            eh=num2*pow(pow(1-x,2,pr),-1,pr)%pr
            val+=cor(spec[i])*pow(x,sum(spec)-spec[i],pr)*eh
        for (i,j),g in gij.items():
            val+=cor(spec[i])*cor(spec[j])*pow(x,sum(spec)-spec[i]-spec[j],pr)*cor(N-b*g)
        if t==3:val+=cor(spec[0])*cor(spec[1])*cor(spec[2])
        assert val%pr==valor(ls,QW+spec,x,pr)
    return len(req),sum(len(p) for p in req.values()),sum(sum(z==0 for z in pos)==2 for pp in req.values() for pos in pp)


def main():
    P=[(0,0),(12,0),(0,12)]
    Q=[(1,0),(4,0),(0,3),(10,2),(7,5),(1,1),(4,4),(5,3)]
    st=Counter()
    for j in (1,2,3):
        for b in (3,7):
            pts=Q+[p for i,p in enumerate(P) if i>=j]
            ws=[2,3,5,1,2,1,3,2]+[2]*(3-j)
            g,n,c=control(pts,P[:j],ws,72000,b,[5,4,8][:j])
            st['espacios racionales']+=1;st['grupos prescritos']+=g
            st['paredes']+=j;st['huecos distintos']+=n;st['esquinas en un eje']+=c
    print(dict(st))


if __name__=='__main__':main()
