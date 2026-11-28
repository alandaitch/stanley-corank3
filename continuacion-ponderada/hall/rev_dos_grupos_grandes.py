"""Verifica las escaleras de extremos pesados sobre sistemas de triples y pesos independientes."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from disenos_y_caps import ranked

def completar(n, triples):
    pares=set(combinations(range(n),2));out=[]
    for lin in triples:
        p=set(combinations(sorted(lin),2));assert len(lin)==3 and pares>=p
        pares-=p;out.append(frozenset(lin))
    return out+[frozenset(p) for p in pares]

def geometria(r,S,N):
    pes=[1]*S+sorted(r.randrange(2,12) for p in range(N-S))
    usado=set()
    TS=[]
    def poner(t):
        p=set(combinations(sorted(t),2))
        if p&usado:return False
        TS.append(tuple(t));usado.update(p);return True
    for j in range(S):
        for p in range(4):
            if j<2 or r.randrange(3):continue
            x,y=r.sample(range(j),2);poner((x,y,j))
    for j in range(S,N):
        # Hasta dos triples con dos excepcionales ya insertados.
        disp=list(combinations(range(S,j),2))
        r.shuffle(disp);c=0
        for x,y in disp:
            if c==2:break
            c+=poner((x,y,j))
        disp=[pair for pair in combinations(range(j),2) if min(pair)<S]
        r.shuffle(disp)
        for x,y in disp:
            if r.randrange(3)==0:poner((x,y,j))
    return pes,completar(N,TS)

def ver(w,lineas,S,r,st):
    F=set(range(S));n=sum(w[:S]);old=None
    if S>=3 and not any(L>=F for L in lineas):
        tris=sum(len(F&L)==3 for L in lineas)
        d=n-3
        corners=[(x+1,y+1,d-x-y+1) for x in range(d+1) for y in range(d-x+1)]
        imp=[t for t in corners if t[2]%2==1];r.shuffle(imp)
        assert len(imp)>=tris
        rem=set(imp[:tris]);old=[p for p in corners if p not in rem]
        # Un sitio de grado d-1 obtiene un divisor superior retenido por paridad.
    prev=None
    for z in range(S,len(w)):
        if any(L>=F|{z} for L in lineas):
            F.add(z);n+=w[z];continue
        grupos=sorted((sum(w[p] for p in L&F) for L in lineas if z in L and F&L),reverse=True)
        assert len(grupos)>=2
        if prev:
            before,u=prev;assert all(M<=u+oldm for M,oldm in zip(grupos,before))
            assert all(M<=u for M in grupos[len(before):]) or len(grupos)<=len(before)
            assert len([x for x in grupos if x>u+1])<=2
            st['dos_excesivos']+=len(grupos)>=2 and grupos[1]>u+1
        mid=grupos[2:];r.shuffle(mid)
        parts=[grupos[0]]+mid+[grupos[1]]
        cuts=list(accumulate(parts))[:-1]
        if old:
            assert all(any(xx<=cut<=n-yy for cut in cuts) for xx,yy,zz in old)
        t=w[z]
        old=[(x,y,zz+t) for x,y,zz in (old or [])]+[(c,n-c,t) for c in cuts]
        F.add(z);n+=t;prev=grupos,t
        assert all(x+y+zz==n for x,y,zz in old)
        st['filas']+=1
    top={}
    for x,y,z in old:
        for i in range(x):
            for j in range(y):
                top[i,j]=max(z,top.get((i,j),0))
    hist=Counter()
    for (i,j),z in top.items():
        hist[i+j]+=1;hist[i+j+z]-=1
    h=list(accumulate(hist[i] for i in range(n-2)))
    assert h==ranked(lineas,dict(enumerate(w)),F)
    st['espacios']+=1;st['monomios']+=sum(h)

def main():
    r=Random(83790);st=Counter()
    for j in range(170):
        f=r.choice([0,0,4,5,7,8]);n=f+r.randint(7,16);w,L=geometria(r,f,n)
        ver(w,L,f,r,st)
    print(dict(st))

if __name__=='__main__':main()
