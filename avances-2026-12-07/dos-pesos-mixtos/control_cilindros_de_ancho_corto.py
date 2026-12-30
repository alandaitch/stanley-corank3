"""Control CACR1–3. Python 3.10 o posterior, sin -O."""
from collections import Counter
from pathlib import Path


def det(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]]) for j,x in enumerate(A[0]))


def multiplicar(v,A):
    return [sum(u*w for u,w in zip(v,c)) for c in zip(*A)]


def edades(W,H,marcas,D):
    assert all(1<=x<=W and 1<=y<=H for x,y in marcas)
    q=Counter()
    v=[D+1]*(W+1)
    for y in range(H,0,-1):
        for x in range(W,0,-1):
            z=0 if (x,y) in marcas else min(v[x-1],v[x])+1
            assert z<=D
            q[z]+=1
            v[x-1]=z
    assert all(q[j]==(j+1)*q[0] for j in range(4))
    return q,v[:-1]


def bloques(txt):
    inicial,final,datos=txt[1],txt[3],txt[5]
    R={}
    celdas=0
    for lin in datos.splitlines():
        if not lin:
            continue
        k=lin[0]
        filas=[int(s,16) for s in (inicial+lin[1:]+final).split()]
        H=len(filas)
        assert H%4==0 and filas[-4:]==[0,0,0,0x888]
        assert all(0<=m<4096 for m in filas)
        marcas={(i+1,j+1) for j,m in enumerate(filas) for i in range(12) if m>>i&1}
        q,v=edades(12,H,marcas,10)
        assert v==[6,5,4,3]*3
        celdas+=12*H
        assert k not in R
        R[k]=q
    assert set(R)==set('ABCDEFGHIJLPQST')

    def delta(k,D):
        q=R[k]
        assert max(q)<=D
        n=sum(q.values())//16
        return [q[i]-n*(4-abs(i-3)) for i in [0,4,5,6]]

    assert [delta(k,6)[:3] for k in 'ABCDE']==[
        [-1,1,6],[1,-1,-6],[0,0,2],[-2,2,10],[-1,2,4]]
    A=[delta(k,7) for k in 'FAGH']
    assert A==[[-2,2,4,7],[-1,1,6,3],[-2,1,5,7],[-2,1,4,7]]
    assert det(A)==1

    def altas(k,t):
        q=R[k]
        assert max(q)<=t+2
        return [sum(q.values())//4-q[0]-q[4]]+[q[j] for j in range(7,t+3)]

    B=[altas(k,7) for k in 'EIJL']
    C=[altas(k,8) for k in 'EPQST']
    assert B==[[-1,0,0,0],[10,24,8,0],[13,24,13,0],[6,8,6,4]]
    assert C==[[-1,0,0,0,0],[23,28,23,18,9],[15,27,13,7,0],
               [10,17,9,1,1],[15,26,18,5,1]]
    assert det(B)==-480 and det(C)==5119
    assert multiplicar([2,1,4,30],B)==[120*t for t in [2,3,2,1]]
    assert multiplicar([180,539,20,236,32],C)==[5119*t for t in [3,4,3,2,1]]
    print('bloques',len(R),'celdas',celdas)
    print('determinantes',det(A),det(B),det(C))


def cilindros(txt):
    metas={
        11:([7,14,21,28,23,18,10],1),
        21:([12,24,36,48,35,24,10],1),
        22:([14,28,42,56,46,36,20],2),
        24:([21,42,63,84,56,34,12],4)}
    finitos=0
    for lin in txt[7].splitlines():
        if not lin:
            continue
        w,p,*datos=lin.split()
        U,h=int(w),int(p)
        assert U in metas and h%2==1
        assert len(datos)==U-3
        M={(U-j,int(y)) for j,t in enumerate(datos) if t!='-' for y in t.split(',')}
        assert all(0<=v<h for u,v in M)
        # Distancia directa con ordenada reducida modulo el periodo.
        q=Counter(min(u-x+(v-y)%h for u,v in M if u>=x)
                  for x in range(1,U+1) for y in range(h))
        assert max(q)<=6 and all(q[i]==(i+1)*q[0] for i in range(4))
        vector,cuatro=metas.pop(U)
        assert [q[j] for j in range(7)]==vector
        assert U*h-4*(q[0]+q[4])==cuatro
        prev=None
        for n in range(4,10):
            H=n*h+7
            marcas={(x,4+y+r*h) for x,y in M for r in range(n)}
            marcas.update((x,H) for x in range(U,3,-4))
            f,_=edades(U,H,marcas,9)
            if prev is not None:
                assert f==prev+q
            prev=f
            finitos+=1
        print('cilindro',U,h,'cuatro V',cuatro)
    assert not metas
    print('cierres finitos',finitos)


def abreviar():
    numero=0
    for p in range(5,121):
        if p%4==0:
            continue
        if p%4==1:
            saltos=[p-1]*4
        if p%4==2:
            saltos=[p-2]*2
        if p%4==3:
            saltos=[p-3,p+1,p+1,p-3]
        n=len(saltos)
        T=n*p-4
        assert sum(saltos)==T and all(r%4==0 and r>=4 for r in saltos)
        derecha=sum([list(range(s)) for s in saltos],[])
        v=list(range(4,p))+list(range(p))*(n-1)
        for _ in range(15):
            assert Counter(v)+Counter(range(4))==Counter(list(range(p))*n)
            for i,t in enumerate(v):
                if t:
                    assert t==min(v[i-1]+1,derecha[i]+4)
                else:
                    assert all(v[i-j] for j in (1,2,3))
            derecha=v
            v=v[-(p-4):]+v[:-(p-4)]
        numero+=1
    print('periodos abreviados',numero)


def altos():
    n=0
    for t in range(8,101,4):
        for s in range(t+4,t+7):
            H=s+2
            M={(4,5),(8,5),(12,4),(12,H),(6,11),(7,H),
               (4,H+5),(8,H+5),(12,H+5)}
            q,_=edades(12,H+5,M,s)
            for j in range(t+3,s+1):
                assert q[j]==2*(s+1-j)-(s-j)
            n+=1
    print('recortes altos',n)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    nota=Path(__file__).with_name('CILINDROS_DE_ANCHO_CORTO.md')
    txt=nota.read_text(encoding='utf-8').split('~~~')
    bloques(txt)
    cilindros(txt)
    abreviar()
    altos()
    print('Sin diferencias.')
