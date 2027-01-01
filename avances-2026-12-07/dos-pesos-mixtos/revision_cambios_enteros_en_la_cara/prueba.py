"""Prueba finita auxiliar de las operaciones y sus índices."""
from itertools import combinations
from math import gcd


def pattern(a,mode,r,v):
    if mode=='borrado':
        r,s=a//2,(a+1)//2
        area=a*a-r*s
        return lambda x,y: (a*x+r*y)%area==0 and (s*x+a*y)%area==0
    if mode=='rectángulo':
        return lambda x,y: x%a==0 and y%v==0
    w,h=2*a-1,a+1
    def check(x,y):
        k,t=divmod(y,h)
        i,z=divmod(x+k*r,w)
        second=v if i%2==0 else (1 if mode=='alto' else 2)
        return (z==0 and t==0) or (z==a-1 and t==second)
    return check


def test(a,B,mode,r,v):
    check=pattern(a,mode,r,v)
    sites={(i,j) for i in range(-B,2*B+1) for j in range(-B,2*B+1) if check(i,j)}
    assert (0,0) in sites
    moved=sites-{(0,0)}
    if mode!='borrado':
        moved.add((0,1))
    for p in (sites,moved):
        for (x,y),(s,t) in combinations(p,2):
            assert max(abs(x-s),abs(y-t),abs(x+y-s-t))>=a
    hist=[0]*(B+1)
    def age(p,x,y):
        return min(u+v-x-y for u,v in p if u>=x and v>=y)
    for x in range(-B,B+1):
        for y in range(-B,B+1):
            old,new=age(sites,x,y),age(moved,x,y)
            assert max(old,new)<=B
            hist[old]-=1
            hist[new]+=1
    assert sum(hist)==0 and all(hist[i]==(i+1)*hist[0] for i in range(a))
    if mode=='borrado':
        assert hist[0]==-1
    elif mode=='traslado':
        target=[0]*(B+1)
        target[a]=-1
        for size,start,sign in [(r-1,2*a-r,1),(2,2*a-r-1,1),(r,a+v-2,-1)]:
            for j in range(size):
                target[start+j]+=sign
        assert target==hist
    else:
        assert hist[-1]==1
    return hist


def determinant(rows):
    a=[row[:] for row in rows]
    n=len(a)
    previous=1
    for i in range(n):
        if not a[i][i]:
            for k in range(i+1,n):
                if a[k][i]:
                    a[i],a[k]=a[k],a[i]
                    break
            else:
                return 0
        for j in range(i+1,n):
            for k in range(i+1,n):
                top=a[i][i]*a[j][k]-a[i][k]*a[j][i]
                assert top%previous==0
                a[j][k]=top//previous
        previous=a[i][i]
    return abs(previous)


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    total=indices=0
    for a in range(3,15):
        B=2*a-2
        rows=[test(a,B,'borrado',0,0)]
        rows.extend(test(a,B,'traslado',2,v) for v in range(2,a))
        if a>=4:
            rows.append(test(a,B,'traslado',3,2))
        for b in range(B,B+6):
            if b==2*a-1:
                rows.append(test(a,b,'alto',2,2))
            if b>=2*a:
                rows.append(test(a,b,'rectángulo',0,b+1-a))
            n=b-a+1
            basis=[[v[0]]+(v[a:b]+[0]*n)[:n-1] for v in rows]
            assert gcd(*(determinant(m) for m in combinations(basis,n)))==1
            indices+=1
        total+=len(rows)
    print("Operaciones verificadas",total)
    print("Índices de valor uno",indices)


if __name__=='__main__':
    main()
