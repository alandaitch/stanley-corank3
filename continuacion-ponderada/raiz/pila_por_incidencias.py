"""Reconstruye los tres muros de la pila y compara todos los coeficientes por incidencias."""
from itertools import accumulate,combinations,permutations
from random import Random
from collections import Counter
from tres_rectas_libres import verifica_vector

def cortes(w,grupos):
    return list(accumulate(sum(w[i] for i in g) for g in grupos))[:-1]

def conseguir(w,grupos):
    n=len(w);M,N,f=n-1,n-2,n-3
    for a in range(3):
        A=grupos[a]
        G=next(g for g in A if M in g);H=next(g for g in A if N in g)
        if G==H:continue
        A=[G,*[g for g in A if g not in (G,H)],H]
        place=next(i for i,g in enumerate(A) if f in g)
        pi=[v for i,g in enumerate(A) for v in sorted(g,reverse=i<place) if v!=f]
        assert pi[0]==M and pi[-1]==N
        for middle in permutations(range(n-3)):
            tau=(f,*middle,N,M);P=list(accumulate(w[i] for i in tau))[:-2]
            for b,c in [(j,k) for j,k in permutations(set(range(3))-{a})]:
                paredes=[]
                for j,D in [(b,N),(c,M)]:
                    v=None
                    for order in permutations(grupos[j]):
                        cuts=cortes(w,order)
                        if all(any(p<=q<=p+w[D] for q in cuts) for p in P):
                            v=cuts
                            break
                    if v is None:break
                    paredes.append(v)
                if len(paredes)==2:return pi,tau,cortes(w,A),*paredes,(a,b,c)
    raise RuntimeError('Falta un certificado para la incidencia')

def corrida(rng,n,entero):
    w=sorted(rng.randint(1,6 if entero else 10000) for _ in range(n));s=set();grupos=[];Ls=[]
    for i in range(3):
        while True:
            candidatos=list(range(n));rng.shuffle(candidatos)
            edges=[tuple(sorted(candidatos[t:t+2])) for t in range(0,n,2)]
            if not s.intersection(edges):break
        s.update(edges);grupos.append(edges)
        for u,v in edges:Ls.append({i,u+3,v+3})
    pi,tau,horiz,normaly,normalx,indices=conseguir(w,grupos)
    W=sum(w);rows=[];old=0;Q=pi.copy()
    for pos in tau[:-2]:
        if pos in Q:Q.remove(pos)
        old+=w[pos]
        rows.extend((c,W-old-c,old) for c in list(accumulate(w[x] for x in Q))[:-1])
    assert all(any(x<=c<=W-y for c in horiz) and any(z<=c<=W-x for c in normaly)
        and any(z<=c<=W-y for c in normalx) for x,y,z in rows)
    verify=verifica_vector(rows,w,[]) if entero else 0
    a,b,c=indices
    # Los centros de las paredes horizontal, XZ e YZ corresponden a Z,Y,X.
    axes=[c,b,a]
    weights=[rng.randint(1,12) for _ in range(3)]
    center=[weights[t] for t in axes]
    boxes=[tuple(x+y for x,y in zip(v,center)) for v in rows]
    for i,ss,first,last in [(2,horiz,0,1),(1,normaly,2,0),(0,normalx,2,1)]:
        for t in ss:
            v=center.copy();v[first]+=t;v[last]+=W-t;boxes.append(tuple(v))
        v=center.copy();v[i]+=W;boxes.append(tuple(v))
    if entero:verify+=verifica_vector(boxes,weights+w,Ls)
    return verify

def main():
    rng=Random(700361);s=Counter()
    for n in (4,6,8,10):
        for i in range(36):
            vol=corrida(rng,n,i<24)
            s['incidencias']+=1;s['monomios']+=vol
    print(dict(s))

if __name__=='__main__':main()
