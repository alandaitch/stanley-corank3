"""Auditoría independiente de D′. No importa implementaciones del repositorio."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from incidence import arrangement,complete

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

def audit(K,k,B,stats):
    J=len(B)-1
    R=[sum(B[i:]) for i in range(1,J+1)]
    free=list(range(1,k))+[k]*K
    needs=R.copy()
    area=sum(free)
    waste=0
    tax=0
    reserves=[]
    bill=[]
    seen=[]
    chains=[]
    counts=[0]*J
    while any(needs):
        p=len(needs)
        assert area==sum(needs)+needs[0]+B[0]-waste
        for i in range(1,p):
            assert needs[i-1]-needs[i]==B[i]-counts[i]
            assert needs[i]==0 or needs[i]<needs[i-1]
        assert waste==tax+sum(bill)
        assert tax<=k//2 and len(reserves)<=J-p
        for l,r in enumerate(reserves):
            remain=sum(v>r for v in free)
            # Anticipa el evento de pocos mayores, aunque todavía sobren filas libres.
            if seen[l] or remain<=p:
                assert bill[l]+remain<=J-l-1
            else:
                assert bill[l]<=len(reserves)-l-1
        assert len(free)>p
        f=list(reversed(free[-p-1:]))
        offer=[min(k,f[-1]+p-i) for i in range(p+1)]
        assert all(v>=h for v,h in zip(f,offer))
        seen=[s or f[-1]<rr<f[0] for s,rr in zip(seen,reserves)]
        q=next((i for i in range(p) if needs[i]<offer[i+1]),p)
        labels=offer[1:q+1]+needs[q:]
        assert all(a>b or a==b in [0,k] for a,b in zip(labels,labels[1:]))
        assert all(labels[i]<offer[i+1] for i in range(q,p))
        chains.append(tuple(v for v in labels if v))
        if q:
            tax+=offer[0]-offer[1]
            old=sum(f[:q+1])
            extra=old-offer[1]-sum(labels[:q])
            waste+=extra
            area-=old
            del free[-q-1:]
            for top,note in zip(f[:q+1],offer[:q+1]):
                gap=top-note
                if not gap:
                    continue
                # Cobramos con prioridad a la reserva más reciente.
                eligible=[i for i,r in enumerate(reserves) if f[-1]<r<top]
                assert len(eligible)>=gap
                for l in eligible[-gap:]:
                    bill[l]+=1
                stats['unidades_compresion']+=gap
            for i in range(q):
                if offer[i+1]<k:
                    counts[i]+=1
                    c=counts[i]
                    assert c+(i+2)*comb(c,2)<=R[i]-k
        for i in range(q,p):
            lab=labels[i]
            if not lab:
                continue
            for _ in range(2 if i==0 else 1):
                rr=next(v for v in free if v>=lab)
                waste+=rr-lab
                area-=rr
                for t in range(lab,rr):
                    l=reserves.index(t)
                    bill[l]+=1
                free.remove(rr)
                reserves.append(rr)
                seen.append(False)
                bill.append(0)
        stats['rondas']+=1
        needs=[needs[i]-labels[i] for i in range(q)]
    assert tuple(map(sum,zip(*[c+(0,)*(J-len(c)) for c in chains])))==tuple(R)
    return chains

def exact_multicomplex(n,K,blocks,chains):
    """Desprende unidades cuando disminuyen las cadenas de tamaños. Enumera cada monomio."""
    k=n-K
    chains=[tuple(c) for c in chains if c]
    # Un bloque está marcado con su cadena. Una unidad común lleva marca None.
    tagged=[(len(c)+1,i) for i,c in enumerate(chains)]
    tagged.extend([(1,None)]*(n-1-sum(t for t,i in tagged)))
    assert sum(t for t,i in tagged)==n-1
    cells=set()
    for s in range(1,k+1):
        w=n-s
        cut=0
        for size,identity in tagged[:-1]:
            cut+=size
            for x in range(w-cut):
                cells.update((x,y,s-1) for y in range(cut))
        if s==k:
            break
        shrink=[t for t,(_,i) in enumerate(tagged) if i is not None and s in chains[i]]
        if shrink:
            nxt=[]
            for t,(size,identity) in enumerate(tagged):
                if t not in shrink:
                    nxt.append((size,identity))
                else:
                    delta=chains[identity].count(s)
                    assert delta==1
                    nxt.append((size-1,identity if size>2 else None))
                    if t!=shrink[-1]:
                        nxt.append((1,None))
            tagged=nxt
        else:
            tagged.remove((1,None))
        assert sum(t for t,i in tagged)==n-s-1 and len(tagged)>=2
    deg=Counter(map(sum,cells))
    for u in cells:
        bigger=False
        for i in range(3):
            v=list(u)
            if v[i]:
                v[i]-=1
                assert tuple(v) in cells
            v[i]=u[i]+1
            bigger |= tuple(v) in cells
        assert bigger or sum(u)==n-3
    for i in range(n-2):
        # Complementos de tamaño >=3 sin rango tres caben en una única recta.
        f=[choose(n,d)-sum(choose(len(l),n-d) for l in blocks) for d in range(i+1)]
        h=sum(v*(-1)**(i-d)*comb(n-3-d,i-d) for d,v in enumerate(f))
        assert deg[i]==h

def conform(K,k,J,tail):
    B=[K*k+comb(k,2)-sum((i+2)*v for i,v in enumerate(tail))]+list(tail)
    if B[0]<max(B[1],k//2+(J-1)*(J+2)//2):
        return
    # Relajación: la prueba usa sólo R_i-k <= C(B_i,2), para i>=2.
    if any(sum(B[i:])-k>comb(B[i],2) for i in range(2,J+1)):
        return
    return B

def run():
    rng=Random(595251)
    st=Counter()
    for K in range(3,11):
        for k in range(2,17):
            for J in range(1,min(K-2,k-1,5)+1):
                maxb=min(14,(K*k+comb(k,2))//3)
                # Todas las particiones positivas con esta caja de extremos.
                def each(prev,values):
                    if len(values)==J:
                        B=conform(K,k,J,values)
                        if B:
                            audit(K,k,B,st)
                            st['perfiles_relajados']+=1
                    else:
                        for t in range(1,prev+1):
                            each(t,values+[t])
                each(maxb,[])
    for _ in range(1150):
        s=rng.randrange(3,11)
        sizes=[rng.randrange(3,13) for _ in range(s)]
        n,L=arrangement(sizes,{pair:rng.random()<0.85 for pair in combinations(range(s),2)})
        lengths=sorted(map(len,L),reverse=True)
        K=lengths[0]; J=lengths[1]-2
        b=[sum(v>=j+2 for v in lengths[1:]) for j in range(J+1)]
        if not J:
            continue
        chains=audit(K,n-K,b,st)
        st['espacios']+=1
        if n<=25:
            exact_multicomplex(n,K,L,chains)
            st['multicomplejos']+=1
    for q in [2,3,5,7,11,13,17,19,23,29]:
        # Planos afines sobre cuerpos primos. Incluye restricciones aleatorias.
        ls=[[q*x+y for x in range(q) for y in range(q) if (y-h*x)%q==v]
            for h in range(q) for v in range(q)]+[[q*x+y for y in range(q)] for x in range(q)]
        for keep_rate in [0.73,0.85,1]:
            keep={i for i in range(q*q) if rng.random()<keep_rate}
            lengths=sorted([len(keep.intersection(l)) for l in ls if len(keep.intersection(l))>=2],reverse=True)
            if len(lengths)<2 or lengths[1]<3:
                continue
            K=lengths[0];J=lengths[1]-2
            b=[sum(v>=j+2 for v in lengths[1:]) for j in range(J+1)]
            audit(K,len(keep)-K,b,st)
            st['planos_y_restricciones']+=1
    print(dict(st))

if __name__=='__main__':
    run()
