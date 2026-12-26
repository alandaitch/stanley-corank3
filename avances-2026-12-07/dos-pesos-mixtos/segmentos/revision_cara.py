"""Control autónomo para correr desde la carpeta segmentos con python3 -B. Ningún humano revisó este texto."""
from itertools import combinations as comb, product
from collections import Counter
from pathlib import Path
import ast,signal
signal.alarm(15)
if not __debug__:
    raise SystemExit('Se requiere Python sin -O.')
D={l.targets[0].id:ast.literal_eval(l.value) for l in ast.parse(Path('realizables_m13.py').read_text()).body if type(l)==ast.Assign}
grids=[[list(map(int,r)) for r in s.strip().split(';')] for s in Path('intentos_z3_m13.log').read_text().splitlines() if ';' in s and s.strip()[0].isdigit()]
assert len(grids)==3

def checkgrid(G,n,m,H,C):
    assert len(G)==m and all(len(r)==n for r in G)
    assert Counter(x for r in G for x in r if x)=={1:C,2:H+C,3:C,4:H}
    assert all(r[-1] in (0,1) for r in G) and set(G[-1])<={0,2,4}
    S={j for j,x in enumerate(G[-1]) if x==4}
    assert all(j<=n-3 and j+1 not in S for j in S)
    # Alturas como coeficientes de (w-a, a).
    def height(j,i):
        p,q=((0,0),(0,1),(1,1),(1,2),(2,2))[G[i][j]]
        return (n-1-j-p,n+m-2-j-i-q)
    Q,T=set(),set()
    for i,j in product(range(m),range(n)):
        h=height(j,i)
        assert min(h)>=0
        succ=[height(j+1,i)] if j<n-1 else []
        if i<m-1:succ.append(height(j,i+1))
        assert all(a<=h[0] and b<=h[1] for a,b in succ)
        if G[i][j] and h!=(0,0) and h not in succ:
            if i==m-1 and G[i][j]==2 and j<=n-3:Q.add(j)
            elif j==n-1 and G[i][j]==1 and i<=m-3:T.add(i)
            else:raise ValueError((i,j,h))
    assert S.isdisjoint(Q)
    print('S, Q, T',sorted(S),sorted(Q),sorted(T))
    return S

def simplex(d):
    return {(i,j,k) for i in range(d+1) for j in range(d+1-i) for k in range(d+1-i-j)}

def face(v,longs,S):
    d=v-3
    if not longs:return simplex(d)
    K=max(longs)
    if len(longs)==1:
        # Ideal residual de un solo piso recortado en z.
        return {(x,y,z) for x,y,z in simplex(d) if z<=v-1-K}
    L=list(longs)
    L.remove(K)
    for _ in S:L.remove(3)
    assert set(L)=={3} and len(L)<=v-1-K
    # Una sola cadena en el problema residual. Su etiqueta es len(L).
    # El ladrillo de tamaño 2 se ubica en el extremo de la composición.
    B={(x,d-x,0) for x in S}
    A={(x,y,0) for x in range(d+1) for y in range(d+1-x)}
    for s in range(1,v-K):
        W=v-1-s
        for cut in range(1+(s<=len(L)),W):
            A.update((x,y,s) for x in range(W-cut) for y in range(cut))
    return A-B

def verify(I,h):
    deg=max(h)
    assert Counter(map(sum,I))==h
    for x,y,z in I:
        assert (x==0 or (x-1,y,z) in I) and (y==0 or (x,y-1,z) in I) and (z==0 or (x,y,z-1) in I)
        assert sum((x,y,z))==deg or (x+1,y,z) in I or (x,y+1,z) in I or (x,y,z+1) in I

def hvec(weights,ls):
    M=sum(weights)
    num=Counter({0:1,M:-1})
    for p in weights:
        num[M-p]-=1
        num[M]+=1
    for L in ls:
        num[M-sum(weights[i] for i in L)]-=1
        num[M]+=1
        for i in L:
            num[M-weights[i]]+=1
            num[M]-=1
    h=[num[i] for i in range(M+1)]
    for _ in range(3):
        for i in range(1,M+1):h[i]+=h[i-1]
    assert h[-3:]==[0]*3 and min(h)>=0 and h[-4]>0
    return {i:t for i,t in enumerate(h) if t}

def stretch(I,b,dx,dz):
    return {(x*b+r+dx,y*b+s,z*b+t+dz) for x,y,z in I for r,s,t in product(range(b),repeat=3)}

for G,lab,qextra,textra in zip(grids,'ABC',[(),(),(0,2,3,4)],[(4,7,9,10,12),(0,8,9,11),(4,7,10,11)]):
    n,m,H,C,u,v=D['V_'+lab+'13']
    assert (m,u,v)==(13,0,0)
    S=checkgrid(G,n,m,H,C)
    source=D['MIXTAS_'+lab+'13']
    assert Counter((len(X),len(Y)) for X,Y in source)=={(3,1):H,(2,2):C}
    for extra in (False,True):
        lines=[X+tuple(n+k for k in Y) for X,Y in source]
        if extra:
            if qextra:lines.append(qextra)
            lines.append(tuple(n+k for k in textra))
        free=set(comb(range(n+m),2))
        for L in lines:
            for pair in comb(sorted(L),2):
                free.remove(pair)
        lines.extend(free)
        Q=face(n,[3]*H+([4] if extra and qextra else []),S)
        T={(z,y,x) for x,y,z in face(m,[len(textra)] if extra else [],set())}
        for w,a in [(1,1),(2,1),(3,2),(4,1)]:
            I=stretch(Q,w,0,m*a)|stretch(T,a,n*w,0)
            for i,j in product(range(m),range(n)):
                h=(n-j-1)*w+(m-i-1)*a-[0,a,w,w+a,2*w][G[i][j]]
                I.update(product(range(j*w,(j+1)*w),range(h),range(i*a,(i+1)*a)))
            verify(I,hvec([w]*n+[a]*m,lines))
            print(lab,extra,w,a,len(I))
