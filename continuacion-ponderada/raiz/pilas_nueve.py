"""Verificador directo de la sección 6 para nueve puntos, sin separación de pesos."""
from collections import Counter
from itertools import combinations,permutations,accumulate
from functools import cache
from pathlib import Path
P=set(range(9))
L=[{5,6,7,8},{5,0,1,2},{6,0,4},{6,1,3},{7,0,3},{7,1,4},{8,2,3,4}]
for a,b in combinations(sorted(P),2):
    z=sum(a in l and b in l for l in L);assert z<=1
    if not z:L.append({a,b})
L=list(map(frozenset,L))
orden=(1,2,3,4,0)
axes=tuple(tuple(i for i in range(3) if i!=a) for a in range(3))

def patrones(seq=(0,)):
    if len(seq)==len(orden):yield seq
    else:
        for a in range(min(3,2+max(seq))):yield from patrones(seq+(a,))

def filas(w):
    R=P.copy();rows=[]
    for p in orden:
        R.remove(p);groups=[sum(w[j] for j in r&R) for r in L if p in r and r&R]
        assert sum(groups)==sum(w[i] for i in R)
        W=sum(groups)
        rows.append(tuple(sorted({tuple((W-c-1,c-1) for c in tuple(accumulate(g))[:-1]) for g in permutations(groups)})))
    assert any(R<=l for l in L)
    return rows

def decision(w,completo=True):
    rows=filas(w)
    @cache
    def compatibles(s,ds,t,dt,ex,ey,r):
        es,fs=axes[ds];et,ft=axes[dt]
        old=rows[s][r];res=0
        for j,nueva in enumerate(rows[t]):
            for x,y in nueva:
                pt=[0]*3;pt[dt]=w[orden[t]]-1;pt[et]=x;pt[ft]=y
                if not any(a>=pt[es]+ex and b>=pt[fs]+ey for a,b in old):break
            else:res|=1<<j
        return res
    stats=Counter()
    for ds in patrones():
        tras=[[0]*3]
        for p,d in zip(orden,ds):
            u=tras[-1].copy();u[d]+=w[p];tras.append(u)
        @cache
        def rec(s,dom):
            if not dom:return True
            poss=dom[0]
            while poss:
                bit=poss&-poss;r=bit.bit_length()-1;poss-=bit
                new=[];a,b=axes[ds[s]]
                for t,op in enumerate(dom[1:],s+1):
                    valid=op&compatibles(s,ds[s],t,ds[t],tras[t][a]-tras[s+1][a],tras[t][b]-tras[s+1][b],r)
                    if not valid:break
                    new.append(valid)
                else:
                    if rec(s+1,tuple(new)):return True
            return False
        ok=rec(0,tuple((1<<len(row))-1 for row in rows));stats[ok]+=1
        if ok and not completo:return True
    return dict(stats)
if __name__=='__main__':
    for weights in ((2,1,1,1,1,7,3,5,1),(2,1,1,1,1,56,14,28,7)):
        out=decision(weights)
        print('pesos',weights,'orden',orden,'patrones factibles',out.get(True,0),'imposibles',out.get(False,0),flush=True)
        assert out=={False:41}
    assert decision((1,)*9,False)
    print('con pesos unitarios hay pila para el mismo orden')
    from concatenar import local,verificar
    weights=(2,1,1,1,1,7,3,5,1)
    pila=local(P,L,weights)
    assert pila
    print('orden alternativo',[p for p,c in pila], 'monomios',verificar(P,L,weights,pila))
    print('grupos de cada fila',[(p,list(map(sorted,c))) for p,c in pila])
