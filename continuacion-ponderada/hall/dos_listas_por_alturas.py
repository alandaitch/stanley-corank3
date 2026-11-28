"""Certificados por dos órdenes. Determina alturas desde soportes, luego revisa todos los monomios."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from disenos_y_caps import ranked
from una_septuple_por_doble import completo
from rev_nucleo_comun import volumeboxes


def interval(line,seq):
    ids=[i for i,x in enumerate(seq) if x in line]
    return not ids or ids==list(range(ids[0],ids[-1]+1))


def check(w,lines,A,B,stats,allow_failure=False):
    if len(lines)==1:return None  # El único plano generado tiene rango dos.
    mass=lambda S: sum(w[x] for x in S)
    order=[A,B];T=list(map(mass,order));C=[list(accumulate(w[x] for x in seq)) for seq in order]
    W=sum(w);height={};boxes=[];simple=True
    pairs={tuple(sorted(e)):s for s in lines for e in combinations(s,2)}
    assert len(pairs)==len(w)*(len(w)-1)//2
    for L in lines:
        if len(L)<3:continue
        assert interval(L,A) and interval(L,B)
        if L&set(A) and L&set(B):
            for seq,opp in ((A,B),(B,A)):
                last=max(seq.index(x) for x in L&set(seq))
                rem=[x for x in opp if x in L][1:]
                if last+1<len(seq) and w[seq[last+1]]<mass(rem):simple=False
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            L=pairs[tuple(sorted((a,b)))]
            allowed=(set(A[i+1:])|set(B[j+1:]))-L
            h=mass(allowed);height[i,j]=h
            if h and (not L&set(A[i+1:])) and (not L&set(B[j+1:])):
                boxes.append((C[0][i],C[1][j],h))
    exact=all(height[i,j]>=height.get((i+1,j),0) and height[i,j]>=height.get((i,j+1),0)
              for i,j in height)
    if not exact:
        assert not simple
        if allow_failure:return False
        return None
    # Las paredes nativas, orientadas hacia el tercer eje.
    for axis,seq in enumerate(order):
        for i,a in enumerate(seq):
            tail=seq[i+1:];seen=set();groups=[]
            for y in tail:
                L=pairs[tuple(sorted((a,y)))]
                if id(L) not in seen:
                    seen.add(id(L));groups.append(mass(L&set(tail)))
            total=mass(tail)
            for cut in list(accumulate(groups))[:-1]:
                widths=[0,0,total-cut];widths[axis]=C[axis][i];widths[1-axis]=T[1-axis]+cut
                boxes.append(tuple(widths))
    assert boxes and all(sum(b)==W for b in boxes)
    h=volumeboxes(boxes,W);assert h==ranked(lines,w,set(range(len(w))))
    # Calculamos nuevamente el tamaño de cada columna mixta desde todas las cajas maximales.
    for i in range(len(A)):
        for j in range(len(B)):
            x=C[0][i]-1;y=C[1][j]-1
            assert max((z for a,b,z in boxes if a>x and b>y),default=0)==height[i,j]
    stats['espacios']+=1;stats['solo_criterio_exacto']+=not simple;stats['monomios']+=sum(h)
    stats['rectas_cruzadas']+=sum(len(l)>=3 and bool(l&set(A)) and bool(l&set(B)) for l in lines)
    stats['maximo_peso_lineal']=max(stats['maximo_peso_lineal'],*(mass(l) for l in lines))
    return True


def random(r,mode):
    m=r.randint(3,9);n=r.randint(3,9);A=list(range(m));B=list(range(m,m+n))
    w=[r.randrange(1,12) for _ in A+B];active=set();lines=[]
    def add(L):
        E=set(combinations(sorted(L),2))
        if len(L)>=3 and not E&active:active.update(E);lines.append(set(L))
    def piece(S):
        i=r.randrange(len(S));return S[i:r.randrange(i+1,min(i+4,len(S))+1)]
    for _ in range(10):
        if mode==0:
            seq,opp=(A,B) if r.randrange(2) else (B,A);add(piece(seq)+[opp[-1]])
        else:add(piece(A)+piece(B))
    for seq in (A,B):
        for _ in range(7):add(piece(seq))
    return w,completo(w,lines),A,B


def main():
    r=Random(721177);stats=Counter()
    W=[6,5,4,2,7];L=completo(W,[{0,1,2}])
    assert check(W,L,[0,1],[2,3,4],Counter(),True) is False
    print('Ejemplo racional: primera altura 9, próxima 12.')
    for i in range(1800):
        data=random(r,i%3>0);check(*data,stats)
    print(dict(stats))
if __name__=='__main__':main()
