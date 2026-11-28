"""Reconstrucción entera de tandas mixtas y barrido monótono en tableros perforados."""
from collections import Counter
from math import comb
from random import Random

def tanda(ls,m,st):
    before=ls[:];a=min(ls)
    while len(ls)>1:
        b=max(ls)
        bad=[j for j in range(a,b) if sum(l>j for l in ls)<2*(b-j)-1]
        if not bad:break
        j=max(bad);ls=[l for l in ls if l<=j]
    drop=len(before)-len(ls);assert drop<=2*(max(before)-min(before))
    n=len(ls);N=n//2;b=max(ls);assert n>=30*m
    odd=list(range(a-2,0,-2))
    def c(v):return v*sum(max(0,j-v) for j in odd)+(v//2)*sum(j>=v for j in odd)
    dims=[(j,sum(l>j for l in ls)-N*(j<a)+3*j-2*b+1+c(j-1)-2*c(j)+c(j+1)) for j in range(2,b)]
    assert all(h>=w for w,h in dims)
    for v in range(1,b):
        target=sum(comb(l-v,2) for l in ls if l>=v+2)
        # La franja semiabierta usa 2N filas y una marca derecha en cada fila impar.
        semi=(2*N-v)*sum(max(0,j-v) for j in odd)+(N-v//2)*sum(j>=v for j in odd)
        solid=sum(max(0,j-v)*(h-v) for j,h in dims)
        assert semi+solid==target
    area=sum(2*N*j for j in odd)+sum(w*h for w,h in dims)
    base=sum(comb(l,2) for l in ls);savings=base-area
    B2=sum(j>=2 for j in odd)
    assert savings>=n+N*(len(odd)-1)-(2*b-4+B2), (n,a,b,savings,n+N*(len(odd)-1)-(2*b-4+B2))
    assert 4*savings>=n*(a-1)
    assert 2*m*(savings+16*m*(b-a))>=base
    st.update(grupos=1,lineas=n,residuos=drop)
    return drop

def barrido(m,r,st):
    X=r.randint(9,25);Y=r.randint(7,25)
    F={(x,y) for x in range(X) for y in range(Y)}
    for _ in range(4):
        a,b=r.randrange(X),r.randrange(Y);d=r.randrange(6)
        F.difference_update((a+i,b+j) for i in range(d+1) for j in range(d-i+1))
    R=2*m;expanded=set();used=set();x=y=0
    dims=sorted((r.randint(1,m),r.randint(1,2*m)) for _ in range(X*Y))
    prev=dims[0][0]
    for w,h in dims:
        if prev<w:expanded.update((i,j) for i in range(x+prev,x+w) for j in range(y))
        prev=w
        while x+w<=X:
            shape={(x+i,y+j) for i in range(w) for j in range(h)}
            if shape<=F:break
            y+=1
            if y>=Y:x+=w;y=0
        if x+w>X:break
        assert not used&shape;used|=shape;y+=h
        if y>=Y:x+=w;y=0
    assert len(expanded)<=m*Y
    safe={(i,j) for i,j in F if all((i+k,j+l) in F for k in range(-R,R+1) for l in range(-R,R+1))}
    assert safe<=used|expanded
    st.update(tableros=1,casillas_barrido=len(F),interiores_profundos=len(safe))

def main():
    r=Random(64359);st=Counter()
    for m in range(6,32,2):
        for trial in range(20):
            lens=[r.randint(3,m-1) for _ in range(8*32*m)]
            if trial%3==0:lens=([3]*(len(lens)-m))+[r.randint(3,m-1) for _ in range(m)]
            if trial%3==1:lens=r.choices(tuple(range(3,m)),weights=[1 if j%5 else 40 for j in range(3,m)],k=len(lens))
            lens.sort()
            assert sum(tanda(lens[i:i+32*m],m,st) for i in range(0,len(lens),32*m))<=2*m
    for _ in range(250):barrido(r.randint(1,4),r,st)
    print(dict(st))
if __name__=='__main__':main()
