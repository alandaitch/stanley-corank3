"""Mosaico completo: compara los interiores con distancias y rectas de un TD definido sobre un cuerpo."""
from collections import Counter,defaultdict
from itertools import accumulate
from random import Random
from rev_perforacion_transversal import pisos


def campo(q):
    if q in (25,49):
        p=5 if q==25 else 7
        dis=next(v for v in range(1,p) if v not in {x*x%p for x in range(p)})
        def mult(a,b):
            x,y=divmod(a,p);u,v=divmod(b,p)
            return p*((x*v+y*u)%p)+(y*v+dis*x*u)%p
        def add(a,b):
            return p*((a//p+b//p)%p)+(a%p+b%p)%p
        return mult,add
    if q%2:return (lambda a,b:(a*b)%q),(lambda a,b:(a+b)%q)
    mod={8:11,16:19}[q]
    def mult(a,b):
        n=0
        while b:
            if b&1:n^=a
            a=a<<1
            if a&q:a^=mod
            b>>=1
        return n
    return mult,lambda a,b:a^b


def geometria(q,h,rng,alinear,Q):
    mult,add=campo(Q);A,B=rng.randrange(Q),rng.randrange(Q);sel=rng.sample(range(q+1),h)
    borrados={x:((add(mult(A,x),B) if x<q else A) if alinear or rng.random()<.6 else rng.randrange(Q)) for x in sel}
    D=Counter();dem=Counter();objetivo=Counter()
    for u in range(Q):
        for v in range(Q):
            t=sum((u if x==q else add(mult(u,x),v))==y for x,y in borrados.items())
            if t>=2:D[t]+=1
            l=q+1-t;dem.update(range(1,l))
            for j in range(l-1):objetivo[j]+=l-1-j
    return D,dem,objetivo


def especial(q,h,D,Q):
    m=q//2
    if h<=1:row={0:[]};K=h
    else:
        K=max(D)
        row=pisos(h,D) if K<h else {j:[j] for j in range(1,h)}
        row[0]=[]
    u=max(0,min(h-1,q-h));J=list(range(1,u+1))
    if not q%2 and h>m and K<=m:J.append(m)
    stock=Counter();V=[]
    for j in reversed(J):
        fin=set(accumulate(row[j]))
        stock.update(row[j]);stock[j]+=q-1
        for i in reversed(range(1,j+1)):
            M={q}
            if i==j:M.update(range(2,q-j+1))
            if i in fin:M.add(1)
            V.append(M)
        if j<=u:
            stock[j]+=q*(Q//q-1)
            for _ in range(Q//q-1):
                for i in reversed(range(1,j+1)):
                    M={q}
                    if i==j:M.update(range(1,q-j+1))
                    V.append(M)
    lo=q-h+1;hi=(q-1)//2
    if K<=(q+1)//2:filas=[row[i]+list(reversed(row[q-i])) for i in range(lo,hi+1)]
    else:filas=[row[q-i]+list(reversed(row[i])) for i in reversed(range(lo,q-K+1))]
    for f in filas:stock.update(f)
    return V,[set(accumulate(f)) for f in filas],stock


def evaluar(q,h,rng,alinear,Q=None):
    Q=Q or q
    D,dem,objetivo=geometria(q,h,rng,alinear,Q)
    g=[Q]*(q+1-h)+[Q-1]*h
    quedan=dem.copy()
    cintas=defaultdict(list);prev=0;top=0
    for z,alto in enumerate(g):
        if z:top+=g[z-1]
        for x in range(0,top,q):
            iz=max(0,min(q,prev-x));der=min(q,top-x);p=[]
            if 0<iz<q:
                for m in range(iz+1,der):p.append([m,der-m])
            p.extend(([der] if der<q else None) for _ in range(alto-len(p)))
            for fila in p:
                if fila:quedan.subtract(fila)
                cintas[x].append(None if fila is None else set(accumulate(fila)))
        prev=top
    V,H,precio=especial(q,h,D,Q);quedan.subtract(precio)
    assert all(n>=0 for n in quedan.values())
    formas=[(q,)];nstock=[quedan[q]]
    if not q%2:
        m=q//2;assert quedan[m]%2==0
        formas.append((m,q));nstock.append(quedan[m]//2)
    for b in range(q//2+1,q):
        assert quedan[b]==quedan[q-b]
        formas.append((b,q));nstock.append(quedan[b])
    largo=sorted(((f.count(None),x) for x,f in cintas.items() if None in f),reverse=True)
    bandas=[[largo[0]],[largo[1]],largo[2:]]
    colas=[V,H,[]];cupos=[sum(n for n,x in b)-len(v) for b,v in zip(bandas,colas)]
    assert min(cupos)>=0
    repartos=[[0]*len(formas) for _ in bandas]
    for cap,cuentas in zip(cupos,repartos):
        for j in range(max(1+int(not q%2),len(formas)-cap),len(formas)):
            assert nstock[j];cuentas[j]+=1;nstock[j]-=1
    for cap,cuentas in zip(cupos,repartos):
        deb=cap-sum(cuentas)
        for i,n in enumerate(nstock):
            uso=min(deb,n);cuentas[i]+=uso;nstock[i]-=uso;deb-=uso
        assert not deb
    assert not any(nstock)
    for banda,cuentas,cola in zip(bandas,repartos,colas):
        resto=iter([set(f) for n,f in zip(cuentas,formas) for _ in range(n)]+cola)
        for n,x in banda:
            cintas[x]=[next(resto) if fila is None else fila for fila in cintas[x]]
        assert next(resto,None) is None
    X=max(x+max(map(max,f)) for x,f in cintas.items())
    Y=max(map(len,cintas.values()));ant=[X+Y]*(X+1);hist=Counter()
    for z in reversed(range(Y)):
        ah=[X+Y]*(X+1)
        for x,filas in reversed(sorted(cintas.items())):
            if z>=len(filas):continue
            cortes=filas[-z-1]
            for i in reversed(range(max(cortes))):
                pos=x+i
                ah[pos]=0 if i+1 in cortes else 1+min(ant[pos],ah[pos+1]);hist[ah[pos]]+=1
        ant=ah
    assert hist==objetivo
    return sum(hist.values())


if __name__=='__main__':
    rng=Random(525742);est=Counter()
    for q in (5,7,8,11,13,16,17):
        for h in range(q+2):
            for modo in (True,False):
                est['sitios']+=evaluar(q,h,rng,modo)
                est['par' if not q%2 else 'impar']+=1
    for q,Q in ((8,16),(5,25),(7,49)):
        for h in range(q+2):
            est['sitios_multiplos']+=evaluar(q,h,rng,False,Q)
            est['disenos_multiplos']+=1
    print(dict(est))
