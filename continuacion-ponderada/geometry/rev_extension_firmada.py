"""Completa el espectro exterior y construye cortes anidados en cada geometría ampliada."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random

def completar(puntos,rectas):
    usados=set();res=[]
    for linea in rectas:
        if len(linea)<2:continue
        pares=set(combinations(sorted(linea),2));assert not usados&pares
        usados.update(pares);res.append(frozenset(linea))
    res.extend(frozenset(z) for z in combinations(sorted(puntos),2) if z not in usados)
    return res

def controlar(A,exterior,lineas,ws,rng,st):
    n0=len(ws)
    lista=sorted(set(range(1,max(ws[p] for p in exterior)+1))-{ws[p] for p in exterior})
    futuros=set(range(n0,n0+len(lista)));ws.update(zip(sorted(futuros),lista))
    if lista:st['ampliación_exterior']+=1
    rectas=completar(set(ws),lineas)
    for L in lineas:
        if len(L)>=2:assert L in rectas
    ext=exterior|futuros;k=sum(ws[p] for p in ext)
    def degree(q):return sum(q in L for L in rectas)
    extlines=[sum(ws[q] for q in L) for L in rectas if not A&L]
    def hinge(m,i):return max(0,m-i-1)
    E0=[sum(hinge(m,i) for m in extlines)-sum((degree(q)-1)*hinge(ws[q],i) for q in ext) for i in range(1,k+1)]
    st['perfil_inicial_negativo']+=min(E0)<0
    v=[sum(ws[q]>i for q in ext) for i in range(1,k+1)]
    u=sum(ws[q]==1 for q in ext);assert sum(v)+v[0]==k-u and u>0
    ht={}
    for p in A:
        areas=[sum(ws[q] for q in L if q!=p) for L in rectas if p in L and L!=A]
        assert sum(areas)==k
        for s in range(1,k+1):
            ht[p,s]=sum(sum(max(0,q-z) for q in areas)>=s for z in range(1,max(areas)))
    # Hallar la cantidad exacta por duplicación, sin usar el umbral del autor.
    g=0
    while True:
        R=[r+g*z for r,z in zip(E0,v)];last=max([i+1 for i,r in enumerate(R) if r]+[0]);R=R[:last]
        if (not R or R[-1]>0) and all(i>j for i,j in zip(R,R[1:])):
            rows=[[min(k,a-t) for a in R if a>t] for t in range(0,max(R,default=0),k)]
            if all(sum(ht[p,s] for p in A)+sum(sum(z>=s for z in row)+(row[0]>=s) for row in rows)<=g+k-s for s in range(1,k+1)):break
        g=max(1,2*g)
        assert g<100000
    weights=ws.copy();qs=list(range(max(ws)+1,max(ws)+g+1));weights.update(dict.fromkeys(qs,1))
    allA=A|set(qs);geometry=[allA]+[L for L in rectas if L!=A]+[frozenset((p,q)) for p in ext for q in qs]
    if len(weights)<120:assert sum(len(L)*(len(L)-1)//2 for L in geometry)==len(weights)*(len(weights)-1)//2
    N=sum(weights.values());num=Counter();unit=None
    def piezas(s):
        dic={p:ws[p]+ht[p,s] for p in A}
        for j,row in enumerate(rows):
            h=sum(z>=s for z in row)
            if h:dic[-1-j]=h+1
        return dic
    stage=list(piezas(1).items())
    stage+= [(unit,1)]*(N-1-sum(w for _,w in stage))
    previous=None
    for s in range(1,k+1):
        M=N-s;val=[w for _,w in stage];assert sum(val)==M and min(val)>0 and len(val)>=2
        cuts=set(list(accumulate(val))[:-1]);assert len(cuts)==len(val)-1
        if previous is not None:assert all(q in previous or q+1 in previous for q in cuts)
        previous=cuts
        nextnum=Counter({0:1,M:len(val)-1})
        for w in val:nextnum[M-w]-=1
        for d,c in nextnum.items():num[s-1+d]+=c;num[s+d]-=c
        if s==k:break
        requested=piezas(s+1)
        decrease=[i for i,(tag,c) in enumerate(stage) if c>requested.get(tag,1)]
        pivot=rng.choice(decrease) if decrease else next(i for i,(tag,c) in enumerate(stage) if tag is None)
        nxt=[]
        for i,(tag,c) in enumerate(stage):
            w=requested.get(tag,1);assert c-w in (0,1)
            if i==pivot and c==w:continue
            if w<c and i>pivot:nxt.append((None,1))
            nxt.append((tag if tag in requested else None,w))
            if w<c and i<pivot:nxt.append((None,1))
        stage=nxt
    deg=Counter(q for L in geometry for q in L);correct=Counter({0:1})
    for L in geometry:correct[N-sum(weights[q] for q in L)]-=1
    for p,vv in weights.items():correct[N-vv]+=deg[p]-1
    correct[N]-=sum(correct.values())
    assert num==correct
    st['espacios']+=1;st['pisos']+=k;st['máximo_agregado_en_recta']=max(st['máximo_agregado_en_recta'],g)

def main():
    rng=Random(18077);st=Counter()
    for _ in range(100):
        h=rng.randint(2,5);b=rng.randint(1,6);A=set(range(h));Q=set(range(h,h+b));w={q:rng.randint(1,35) for q in A}
        w.update({q:rng.choice([1,2,4,6,7]) for q in Q});long=[frozenset(A)];used=set(combinations(sorted(A),2))
        for j in range(35):
            t=rng.randint(2,min(4,b)) if b>=2 else 1
            L=frozenset(rng.sample(sorted(Q),t)+([rng.choice(sorted(A))] if rng.randrange(3) else []))
            ps=set(combinations(sorted(L),2))
            if len(L)>=3 and not used&ps:long.append(L);used.update(ps)
        controlar(A,Q,long,w,rng,st)
    print(dict(st))
if __name__=='__main__':main()
