"""Pilas simbólicas de Fano con desplazamiento unitario por fila, incluyendo los extremos."""
from functools import cache
from itertools import permutations,accumulate
from pathlib import Path
from rev_fano_fondo import variantes

@cache
def dom(x,y):
    s,a=divmod(x,4);t,b=divmod(y,4)
    return 2*(t.bit_count()-s.bit_count())+b>=a and all((s>>j).bit_count()<=(t>>j).bit_count() for j in range(7))

@cache
def ventana(c,u,D):
    if any(dom(c,d) and dom(d,c+u) for d in D):return True
    if not dom(D[0],c+u) or not dom(c,D[-1]):return False
    return all(dom(c,a) or dom(b,c+u) or dom(b-a,u+1) for a,b in zip(D,D[1:]))

def construir(lines):
    @cache
    def gs(S,q):
        l=[sum(1<<v for v in m if S>>v&1) for m in lines if q in m];l=[v for v in l if v]
        return [tuple([0]+list(accumulate(z))) for z in permutations(l)]
    solved=[]
    for pat in range(128):
        @cache
        def dfs(S,p,ant):
            if S==127:return ()
            for q in range(7):
                if S>>q&1:continue
                for parts in gs(S,q):
                    new=tuple(4*m+((pat>>q)&1) for m in parts)
                    if all(ventana(c,4*(1<<p),new) for c in ant):
                        after=dfs(S|(1<<q),q,new)
                        if after is not None:return ((q,parts),)+after
            return None
        z=dfs(0,0,())
        if z:solved.append((pat,z))
        else:print('NO',lines,pat,flush=True)
    return solved

def main():
    n=0;nf=0
    P=Path(__file__).with_name('fano_dos_anclas.cert')
    with P.open('w') as f:
        for l in variantes():
            cs=construir(l)
            for pat,z in cs:
                s=' '.join(str(sum(1<<i for i in L)) for L in l)+' : '+str(pat)
                for q,ns in z:s+=' / '+str(q)+' '+' '.join(map(str,ns))
                print(s,file=f)
            n+=len(cs);nf+=128-len(cs)
    print('Firmas',n,'pendientes',nf,flush=True)
if __name__=='__main__':main()
