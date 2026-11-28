"""Cuenta unidades iniciales y comprueba los prefijos en geometrías densas y racionales."""
from collections import Counter
from itertools import accumulate
from math import comb
from random import Random
from panales_genericos import lineas


class Filas:
    def __init__(self,k,K):
        self.k=k
        self.fen=[0]*(k+1)
        self.n=0
        for j in range(1,k+1):self.cambiar(j,K if j==k else 1)

    def cambiar(self,j,n):
        self.n+=n
        while j<=self.k:
            self.fen[j]+=n;j+=j&-j

    def antes(self,j):
        t=0;j-=1
        while j:
            t+=self.fen[j];j-=j&-j
        return t

    def orden(self,i):
        assert 1<=i<=self.n
        j=0
        for t in reversed(range(self.k.bit_length())):
            q=j+(1<<t)
            if q<=self.k and self.fen[q]<i:
                j=q;i-=self.fen[q]
        return j+1


def probar(N,hist,C=22):
    H=max(hist);k=N-H
    assert sum(comb(s,2)*c for s,c in hist.items())==comb(N,2)
    secundarias=hist.copy();secundarias[H]-=1
    J=max(s for s in secundarias if secundarias[s])-2
    R=[sum(max(0,s-j-1)*c for s,c in secundarias.items()) for j in range(1,J+1)]
    u=Filas(k,H);cadenas=[]
    while any(R):
        while R[-1]==0:R.pop()
        p=len(R);b=u.orden(u.n-p)
        of=[min(k,b+p-j) for j in range(1,p+1)]
        q=next((j for j,v in enumerate(R) if v<of[j]),p)
        cadenas.append(of[:q]+[v for v in R[q:] if v])
        if q:
            for j in range(q+1):u.cambiar(u.orden(u.n),-1)
        for j,v in enumerate(R[q:],q):
            for _ in range(1+(j==0)) if v else []:
                u.cambiar(u.orden(u.antes(v)+1),-1)
        R=[x-y for x,y in zip(R[:q],of)]
    libres=u.n
    assert libres==N-1-sum(1+len(c) for c in cadenas)
    assert (libres+2*H+3)*H*(H-1)>=N-1
    piso=[(None,1)]*libres+[(i,1+len(c)) for i,c in enumerate(cadenas)]
    maximo=0
    for s in range(1,min(k,C)+1):
        cortes=set(accumulate(v for _,v in piso))
        assert max(cortes)==N-s
        cortes.remove(N-s)
        ancho=max(0,libres-C)
        assert all(x+1 in cortes for x in range(ancho))
        maximo+=ancho
        if s==min(k,C):break
        bajan=[i for i,(j,v) in enumerate(piso) if j is not None and s in cadenas[j]]
        if bajan:
            ultimo=bajan[-1];db=set(bajan);res=[]
            for i,(j,v) in enumerate(piso):
                if i not in db:res.append((j,v));continue
                res.append((j if v>2 else None,v-1))
                if i!=ultimo:res.append((None,1))
            piso=res
        else:piso.remove((None,1))
    return libres,maximo


def main():
    rng=Random(3174);st=Counter()
    for q in [3,4,5,7,8,9,11,13]:
        for dim in range(2,11):
            n=q**dim
            if n>50000:break
            # Las rectas afines de F_q^dim constituyen un espacio lineal de rango tres.
            B=n*(n-1)//(q*(q-1))
            f,v=probar(n,Counter({q:B}))
            st['espacios afines']+=1;st['maximales verificados']+=v
            st['máximo N']=max(st['máximo N'],n)
            if n>20000:print('AG',dim,q,'N',n,'unidades iniciales',f)
    for rep in range(60):
        p=rng.sample([(x,y) for x in range(16) for y in range(12)],rng.randrange(12,90))
        h=Counter(len(l) for l in lineas(p))
        f,v=probar(len(p),h,C=4)
        st['espacios racionales']+=1;st['maximales verificados']+=v
    print(dict(st))


if __name__=='__main__':main()
