"""Agrega dos órdenes de las cajas uniformes a las 286 extensiones de sumas binarias."""
from seis_pares_orden import *
def admissible():
    return [u for u in permutations(range(6)) if all(sum(u.index(v)<u.index(i) for v in range(i+1,6))<=1 for i in range(6))]
def test():
    aux=admissible();missing={}; fixed=(len(sys.argv)>1 and sys.argv[1] in ("fijas","extremo","dos_extremos","orientado","cuatro","parciales","parciales_libres"))
    for line in Path(__file__).with_name('seis_pares_faltan.txt').read_text().splitlines():
        a,b,c,j=map(int,line.split());key=(a,b,c);missing[key]=missing.get(key,0)|1<<j
    if len(sys.argv)>1 and sys.argv[1]=="disjuntas":
        missing={g:bits for g,bits in missing.items() if len(set(sum((ALL[i] for i in g),())))==9}
    if fixed:
        missing={(i,j,k):FULL for i in range(15) for j,k in (permutations(range(15),2) if sys.argv[1] in ("orientado","cuatro","parciales","parciales_libres") else combinations(range(15),2)) if ((i!=j and i!=k and j!=k and not set(ALL[i])&set(ALL[j])&set(ALL[k])) if sys.argv[1] in ("parciales","parciales_libres") else len(set(ALL[i]+ALL[j]+ALL[k]))==9 if sys.argv[1]!="cuatro" else i!=j and i!=k and j!=k and all(3 in ALL[u] for u in (i,j,k)))}
    print('casos iniciales',sum(x.bit_count() for x in missing.values()),'ternas',len(missing),flush=True)
    tests=0;seen=set()
    for pi in permutations(range(6)):
        if len(sys.argv)>1 and sys.argv[1] in ("extremo","dos_extremos","orientado","cuatro","parciales") and pi[0]!=5:continue
        P=[sum(1<<i for i in pi[:k]) for k in range(7)]
        for v in aux:
            tau=tuple(pi[i] for i in v)
            if len(sys.argv)>1 and sys.argv[1]=="dos_extremos" and tau[-1]!=4:continue
            T=[sum(1<<i for i in tau[:k]) for k in range(7)]
            tA=tuple((P[k],T[k]) for k in (2,4))
            tB=tuple((P[k],P[k-1]|(1<<tau[-1])) for k in (2,4))
            tC=tuple((T[k+1]^(1<<pi[0]),T[k]) for k in (2,4))
            assert all(a.bit_count()==b.bit_count() for t in (tA,tB,tC) for a,b in t)
            sig=tA,tB,tC
            if sig in seen:continue
            seen.add(sig);tests+=1
            opts=[[wall(g,t) for g in ALL] for t in sig]
            for g,bits in list(missing.items()):
                for x,y,z in ((g,) if len(sys.argv)>1 and sys.argv[1] in ('orientado','cuatro','parciales','parciales_libres') else (g,(g[0],g[2],g[1])) if fixed else permutations(g)):
                    bits &= ~(opts[0][x]&opts[1][y]&opts[2][z])
                    if not bits:break
                if not bits:del missing[g]
                else:missing[g]=bits
            if not missing:break
        if not missing:break
    print('pares de órdenes procesados',tests,'casos abiertos',sum(b.bit_count() for b in missing.values()),'ternas',len(missing))
    for g,bs in list(missing.items())[:6]:print('ejemplo',g,'tipos',[i for i in range(len(R)) if bs>>i&1][:5])
    if len(sys.argv)==1:
        expected={g for g in combinations_with_replacement(range(len(ALL)),3) if all(48 in ALL[i] for i in g)}
        assert set(missing)==expected and all(bs==FULL for bs in missing.values())
        print('Las únicas excepciones al certificado sincronizado son las 10 ternas con (4,5) común.')
if __name__=='__main__':test()
