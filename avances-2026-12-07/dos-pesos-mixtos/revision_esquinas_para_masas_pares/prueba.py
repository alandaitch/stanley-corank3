from collections import Counter
from itertools import product
from pathlib import Path
import sys

folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
note=(folder/"ESQUINAS_PARA_MASAS_PARES.md").read_text()
counts=Counter()
rows={}
for line in note.splitlines():
    if not line or line.split()[0] not in ("a=1","a=2","I","II","III"):continue
    key,*table=line.split()
    if table and table[0]=="210":rows[key]=list(reversed(table))
assert len(rows)==5

def check(A):
    dist={}
    for x,y in sorted(A,reverse=True):
        dist[x,y]=0 if not A[x,y] else 1+min(dist.get((x+1,y),10),dist.get((x,y+1),10))
    assert A==dist, [(a,b,dist[a]) for a,b in A.items() if b!=dist[a]][:5]
    counts["tableros"]+=1
    counts["edades"]+=len(A)

def target(n):
    return Counter(i+j for i in range(n) for j in range(3))

def block(x,y,w,h):
    return {(x+i,y+j):w+h-i-j-2 for i,j in product(range(w),range(h))}

def insert(A,x,h,v,key=None):
    # h y v son las partes ordinarias, a la izquierda y arriba
    # de la esquina respectivamente.
    B={(i,j+3) if i<x else (i+3,j):d for (i,j),d in A.items()}
    want=Counter(A.values())
    left=0
    for c in h:
        B.update(block(left,0,c,3))
        left+=c
        want.update(target(c))
    z=0
    if key:
        a=1 if key in ("a=1","I") else 2
        assert left==x-a
        for y,row in enumerate(rows[key]):
            u,_,old=row.partition("|")
            for j,r in enumerate(old):
                assert B[x+3+j,y]==int(r)
            for j,r in enumerate(reversed(u)):
                assert (x+2-j,y) not in B
                B[x+2-j,y]=int(r)
        z=len(rows[key])
        for _ in range((z+a)//3):want.update(target(3))
    else:
        assert left==x
    for c in v:
        B.update(block(x,z,3,c))
        z+=c
        want.update(target(c))
    try:check(B)
    except AssertionError:
        print(x,h,v,key);raise
    assert Counter(B.values())==want
    return B

def corners():
    for key in rows:
        a=1 if key in ("a=1","I") else 2
        # Ensayos por cada tipo de esquina, dejando sin protección
        # toda entrada residual salvo las pedidas en la tabla.
        for X in range(2,25,2):
            for Y in range(8,31,2):
                R=X%3,Y%3
                if R not in ((1,2),(2,1),(1,1),(2,2)):continue
                if (R==(1,2))!=(a==1):continue
                for P in range(4):
                    x=X+3*P
                    h=[2] if R==(1,1) else []
                    v=[1] if R==(2,2) else []
                    h += [3]*((x-a-sum(h))//3)
                    v = [3]*((Y-len(rows[key])-sum(v))//3)+v
                    assert len(rows[key])+sum(v)==Y
                    for rep in (0,1,2):
                        if rep and not key.startswith("a="):continue
                        A={}
                        # La última columna izquierda puede alcanzar edad tres.
                        # Antes del primer corte no hace falta protegerla desde
                        # la pareja derecha. Verificamos el contacto al separar.
                        for j in range(0,Y+4,4):
                            for i in range(x%2,x,2):A.update(block(i,j,2,4))
                            if x%2:
                                A.update(block(0,j,1,2))
                                A.update(block(0,j+2,1,2))
                        for j in range(Y):
                            A[x,j]=A[x+1,j]=0
                        if rep:
                            for j in range(Y):
                                A.update(block(x,j,2,1))
                            # La V inmediatamente anterior comienza
                            # por un dos o tres.
                            for q in range(rep):
                                head=2+q%2
                                A=insert(A,x,[3]*(x//3)+[1]*(x%3),[head]+[1]*(Y-head))
                        else:
                            if key.startswith("a="):
                                A.update(block(x,0,2,4-a))
                            elif key=="II":
                                for j in range(2):A.update(block(x,j,2,1))
                            else:
                                for i in range(2):A.update(block(x+i,0,1,2))
                                for j in range(2,3+(key=="III")):A.update(block(x,j,2,1))
                            y0=len(rows[key])
                            for q in v:
                                if q==3:A.update(block(x,y0,2,1))
                                y0+=q
                        A=insert(A,x,h,v,key)
                        counts[key]+=1
                        # Insertar después otra H desde un rayo
                        # posterior, solo si toda la base está protegida.
                        end=x+3*(1+rep)+2
                        if all(A[i,0] for i in range(end)):
                            A=insert(A,end,[3]*(end//3)+[1]*(end%3),[])
                            counts["posteriores"]+=1

def split():
    for X in range(2,53,2):
        for Y in range(8,55,2):
            for n3 in range(1+(X+Y)//3):
                for n2 in range(1+(X+Y-3*n3)//2):
                    n1=X+Y-3*n3-2*n2
                    reachable=(1<<(n1+1))-1
                    for _ in range(n2):reachable|=reachable<<2
                    for _ in range(n3):reachable|=reachable<<3
                    e=(X%3,Y%3,n1,n2) in ((1,2,0,0),(2,1,0,0),(1,1,0,1),(2,2,1,0))
                    assert e==((reachable>>X)&1==0)
                    if e:
                        assert n3>=2
                        counts["repartos excepcionales"]+=1
                    counts["repartos"]+=1

def swaps():
    # Sustituir un tres por tres unos permite además adelantar un uno.
    for X in range(2,40,2):
        for Y in range(0,40,2):
            for n3 in range(1,1+(X+Y)//3):
                for n2 in range(1+(X+Y-3*n3)//2):
                    n1=X+Y-3*n3-2*n2
                    for r in range(max(0,X-3*(n3-1)-2*n2),X+1):
                        if 1<=r<=n1+3 and any(0<=X-r-3*j<=2*n2 and (X-r-3*j)%2==0
                                              for j in range(n3)):
                            break
                    else:raise AssertionError
                    counts["intercambios"]+=1

if __name__=="__main__":
    split()
    swaps()
    corners()
    print(sorted(counts.items()))
