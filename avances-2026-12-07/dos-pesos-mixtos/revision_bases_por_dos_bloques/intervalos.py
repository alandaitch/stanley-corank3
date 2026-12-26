"""Control independiente de intervalos, masas unitarias y dilataciones."""
from control import Macaulay, T, p, rng
from itertools import product

def bola(r,w):
    return {(i,j,h) for i,j,h in product(range(w*(r-2)),repeat=3)
            if i//w+j//w+h//w<=r-3}

def ensayo(G,H,n,w):
    X=tuple(range(G))
    Y=tuple(range(G,G+H))
    lineas=[(2*m,2*m+1,G,G+1+m) for m in range(n)]
    piezas={}
    for i in X:
        if i//2<n:
            m=i//2
            orden=(0,m+1)+tuple(y for y in range(1,H) if y!=m+1)
        else:
            orden=tuple(range(H))
        for j,y in enumerate(orden):
            L=next((a for a in lineas if i in a and y+G in a),None)
            a=(i+1 if not L else (i//2+1)*2)
            b=(j+1 if not L else 2)
            piezas[i,j]=(G-a+H-b)*w
    L={(i,y,z) for y in range(w*H) for z in range(w*G)
       for i in range(piezas[z//w,y//w])}
    U=bola(G,w)
    V=bola(H,w)
    assert all(x<piezas[z//w,H-1] for x,y,z in U)
    assert all(x<piezas[G-1,y//w] for x,y,z in V)
    M=L|{(x,y+H*w,z) for x,y,z in U}|{(x,y,z+G*w) for x,y,z in V}
    F={h:[(1,rng.randrange(p),rng.randrange(p)) for _ in range(w)]
       for h in X+Y}
    Macaulay(X,F,lineas,U,'A')
    Macaulay(Y,F,lineas,V,'B')
    Macaulay(X+Y,F,lineas,M,'N')
    T['intervalos']+=1
    if n>=3:
        T['sin orden B']+=1

T.clear()
for g in range(3,8):
    for h in range(4,7):
        for n in range(1,min(g//2,h-1)+1):
            ensayo(g,h,n,1)
ensayo(4,4,1,2)
for k in sorted(T):
    print(k,T[k])
