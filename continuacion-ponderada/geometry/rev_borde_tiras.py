"""Comprueba los cambios de guardia contra todos los intervalos dominados."""
from itertools import accumulate
from random import Random

def caso(h,l,X,Y,A,b):
    u=h//3;v,s=divmod(l,3)
    free=min(s*u,X)
    widths=[min(s,max(0,free-s*i))+min(3*v,max(0,X-free-3*v*i)) for i in range(u)]
    assert sum(widths)==X
    mask={}
    hf=set();lf=set();nonempty=[]
    for i,d in enumerate(widths):
        if d:hf.add((3*i,h-2))
        for j in range(h-1,h-1+d):
            mask[3*i,j]=2*A;mask[3*i+1,j]=A
    left=Y
    for col in reversed(range(s,l,3)):
        stop=3*sum(d>col for d in widths)
        load=min(left,h-stop);left-=load
        if load:
            lf.add((h,h+1+col));nonempty.append(col)
            for i in range(h-load,h):
                for z in (1,2):mask[i,h-1+col+z]=z*b
    if left<1 or left>3 or len(nonempty)<2*left+1:return 0
    nonempty.sort()
    for idx,col in enumerate(nonempty[-2*left:]):
        mask[h-1,h-1+col]=b*(1+idx%2)
        if idx%2:lf.add((h,h-1+col))
    w=[A]*h+[b]*l;P=list(accumulate(w));m=h+l-1
    # Guarda extremos de todos los núcleos permitidos. Una sola capa
    # liviana exacta y la cara libre vecina bastan en ambos.
    mix={(i,j) for i in range(h) for j in range(h-1,m) if i<j and (i,j) not in mask}
    inner={(i,j) for i in range(m) for j in range(i+1,m) if j<h-1 or i>=h}
    front={p for p in inner if p[0] in (h,h+1)}
    for allowed in (mix|(front-lf),mix|(inner-lf-hf)):
        # Máximo peso de un intervalo retenido, entre todos los comienzos.
        # Por cada comienzo basta mantener el último extremo alcanzado.
        lasts=[[] for _ in range(m)]
        for a,z in sorted(allowed):lasts[a].append(z)
        from bisect import bisect_right
        for (i,j),want in mask.items():
            if i>=j:continue
            mx=0
            for a in range(i,j):
                it=bisect_right(lasts[a],j)-1
                if it>=0:mx=max(mx,P[lasts[a][it]]-P[a])
            assert P[j]-P[i]-mx==want,(h,l,X,Y,A,b,i,j,want,mx)
    return left

def main():
    R=Random(179912);st=[0]*4;by=[]
    # Geometrías saturadas del diseño Fano por ternas de columnas:
    # cada una prolonga sus siete rectas en columnas distintas.
    for l in (21,27,39,45):
        for A,b in ((1,5),(5,2),(11,11)):
            d=caso(7,l,7,7*(l-3)//3,A,b);assert d;by.append(d)
    for _ in range(1800):
        h=R.randrange(6,48);l=R.randrange(21,52);X=R.randrange(1,h*l//3)
        Y=h*l//3-X
        if X>l*(h//3) or Y>h*(l//3):continue
        d=caso(h,l,X,Y,R.randrange(1,15),R.randrange(1,15))
        if d:st[d]+=1
    print('incidencias saturadas',len(by),'otros perfiles por reparación',st[1:])
if __name__=='__main__':main()
