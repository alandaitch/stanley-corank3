"""Pisos etiquetados y distancias de la perforación total, orden impar."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random


def cadenas(k,K,pendiente):
    filas=Counter([k]*K+list(range(1,k)));dem=list(pendiente)
    salida=[]
    def quita(a):
        assert filas[a]>0;filas[a]-=1
    while any(dem):
        while not dem[-1]:dem.pop()
        p=len(dem);alt=sorted(filas.elements(),reverse=True)
        assert len(alt)>p
        reg=0;pagos=[]
        for i,v in enumerate(dem,1):
            oferta=min(k,alt[p]+p-i)
            if reg==i-1 and v>=oferta:reg+=1;pagos.append(oferta)
            elif v:pagos.append(v)
        if reg:
            for a in alt[:reg+1]:quita(a)
        for j in range(reg,p):
            for _ in range((1+(j==0)) if dem[j] else 0):
                quita(min(v for v,n in filas.items() if n and v>=dem[j]))
        dem=[x-y for x,y in zip(dem[:reg],pagos)]
        salida.append(pagos)
    return salida


def pisos(N,largas):
    K=max(largas);k=N-K;J=max((s for s in largas if largas[s]>(s==K)),default=2)-2
    if k==0:return {}
    restantes=largas.copy();restantes[K]-=1
    demandas=[sum(y*max(0,s-i-1) for s,y in restantes.items()) for i in range(1,J+1)]
    ch=cadenas(k,K,demandas)
    items=[(j,len(c)+1) for j,c in enumerate(ch)]
    items+= [(None,1)]*(N-1-sum(t for _,t in items))
    assert sum(b for _,b in items)==N-1
    tablas={}
    for piso in range(1,k+1):
        tabla=[b for _,b in items];w=N-piso
        assert sum(tabla)==w
        tablas[w]=tabla
        if piso==k:break
        bajan=[i for i,(j,v) in enumerate(items) if j is not None and piso in ch[j]]
        if bajan:
            nuevo=[]
            for i,(j,v) in enumerate(items):
                if i not in bajan:nuevo.append((j,v));continue
                nuevo.append((j if v>2 else None,v-1))
                if i!=bajan[-1]:nuevo.append((None,1))
            items=nuevo
        else:items.remove((None,1))
    for w in range(1,K):tablas[w]=[w]
    tablas[0]=[]
    return tablas


def candidatos(q,fn,inf):
    lineas=Counter();D=Counter()
    for a in range(q):
        c=Counter((f-a*x)%q for x,f in enumerate(fn))
        for b in range(q):
            t=c[b]+(a==inf);lineas[q+1-t]+=1
            if t>=2:D[t]+=1
    assert sum(n*s*(s-1)//2 for s,n in D.items())==(q+1)*q//2
    return lineas,D


def revisar(q,fn,inf):
    U,D=candidatos(q,fn,inf);K=max(D)
    f=Counter({j:sum(n for s,n in U.items() if s>j) for j in range(1,q+1)})
    for j in range(1,q):f[j]-=2*q-3
    assert min(f.values())>=0
    m=q//2;k=q+1-K;h=min(m+1,k)
    tabl=pisos(q+1,D);filas=[]
    for s in range(h):
        filas.append(tabl[s]+list(reversed(tabl[q-s])))
    esperado=Counter({j:f[j]-f[q-j] for j in range(1,m+1)})
    observado=Counter(j for row in filas for j in row)
    assert esperado==observado
    solicitado=Counter(d for j,N in observado.items() for _ in range(N) for d in range(j))
    arriba=[10*q]*(q+1);real=Counter()
    for row in filas:
        cortes=set(accumulate(row));assert max(cortes)==q
        previa=10*q;dist=[]
        for x in reversed(range(q)):
            previa=0 if x+1 in cortes else 1+min(previa,arriba[x]);dist.append(previa)
        arriba=list(reversed(dist));real.update(arriba)
    assert solicitado==real
    if filas:
        # La envoltura anterior termina en (q-1,1), sus dos extremos quedan cubiertos.
        cs=set(accumulate(filas[0]));assert q in cs and f[q-1]>0
    return K,h*q


def main():
    rng=Random(76621);st=Counter()
    for q in (5,7,11,13,17,19,23,29,31,43,61):
        for i in range(20):
            a,b,inf=(rng.randrange(q) for _ in range(3))
            z=rng.choice([0,q//2,q//2+1,q-1,q])
            f=[(a*x+b)%q if x<z else rng.randrange(q) for x in range(q)]
            K,area=revisar(q,f,a if i%2 else inf)
            st['grande' if K>(q+1)//2 else 'chica']+=1
            st['residuo']=st['residuo']+area
            if K==q+1:st['colineales']+=1
    print(dict(st))
if __name__=='__main__':main()
