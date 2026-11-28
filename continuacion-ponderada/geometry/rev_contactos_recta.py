"""Prueba por ideales completos los dos órdenes de las composiciones con anclas."""
from itertools import accumulate,combinations
from random import Random
from collections import Counter
from rev_dos_listas_y_cuotas import compare,complete

def check(Z,U,A,pairs,weights,rng,mode):
    B=Z+U;n=len(B+A);L=[A]
    for q,edges in zip(A,pairs):
        L.extend([(q,v,z) for v,z in edges])
    flats=complete(n,L);parts=[]
    for edges in pairs:
        matched={b:k for e in edges for b,k in [e,e[::-1]]};free=[u for u in U if u not in matched]
        row=[]
        for z in Z:
            if z in matched:row.append([z,matched[z]])
            else:
                row.append([z])
                if mode=='reserva':row.append([free.pop()])
        row.extend(([b,v] for b,v in edges if b in U and v in U))
        row.extend([u] for u in free);assert sorted(sum(row,[]))==B
        parts.append(row)
    word=sum(parts[0],[]);W=sum(weights[k] for k in B)
    P=list(accumulate(weights[k] for k in word))[:-1]
    boxes=[(u,W-v,v-u) for u,v in combinations(P,2)] # pared de base sobre los dos primeros ejes
    # En la disposición final XZ recibe los cortes. La coordenada y lleva la altura.
    boxes=[(x,z,y) for x,y,z in boxes]
    for i,(q,row) in enumerate(zip(A,parts)):
        if i:row=row+[A[:i]]
        cuts=list(accumulate(sum(weights[k] for k in b) for b in row))[:-1]
        assert all(any(c>=x and W-c>=z for c in cuts) for x,y,z in boxes)
        w=weights[q];boxes=[(x,y+w,z) for x,y,z in boxes]
        boxes.extend((c,w,W-c) for c in cuts);W+=w
    return compare(weights,flats,boxes)

def main():
    rng=Random(91373);s=Counter()
    for k in range(70):
        nz=2+k%2;nu=nz+2*(k%2);na=3
        Z=list(range(nz));U=list(range(nz,nz+nu));A=list(range(nz+nu,nz+nu+na))
        pairs=[];used=set()
        for q in A:
            cand=[(z,u) for z in Z for u in U if (z,u) not in used]
            rng.shuffle(cand); row=[];vertices=set()
            for t in cand:
                if rng.random()<.65 and not bool(vertices&set(t)):row.append(t);vertices.update(t);used.add(t)
            if nu>=nz+2:
                pot=[e for e in combinations(U,2) if not (vertices&set(e)) and e not in used]
                if pot:row.append(pot[0]);used.add(pot[0])
            pairs.append(row)
        weights=[rng.randrange(1,7) for z in Z]+[1]*nu+[rng.randrange(1,6) for q in A]
        s['monomios']+=check(Z,U,A,pairs,weights,rng,'reserva');s['matrices por reserva']+=1
    # Aristas de un árbol con orden BFS y sus repeticiones.
    for _ in range(17):
        Z=[0,1,2];U=[3,4,5];A=[6,7,8]
        pairs=[[(1,3),(2,4)],[(0,3),(2,5)],[(0,4),(1,5)]]
        weights=[rng.randrange(1,6) for _ in Z]+[1]*3+[rng.randrange(1,5) for _ in A]
        s['monomios']+=check(Z,U,A,pairs,weights,rng,'prefijos');s['cadenas de prefijos']+=1
    print(dict(s))
if __name__=='__main__':main()
