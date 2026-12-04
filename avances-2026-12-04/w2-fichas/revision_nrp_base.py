import random, itertools, sys
# Configuracion abstracta: R = ('r',i), L = ('L',j). Rectas de R = pares; posicion: punto de L o fantasma.
def config(k, rng, pfus=0.5, pfant=0.2, nfree=None):
    pares=[frozenset(p) for p in itertools.combinations(range(k),2)]
    rng.shuffle(pares)
    pos={}; grupos=[]
    for p in pares:
        if p in pos: continue
        if rng.random()<pfant: pos[p]=None; continue
        g=[p]
        if rng.random()<pfus:
            for q in pares:
                if q not in pos and q not in g and all(not(q&x) for x in g) and rng.random()<0.6:
                    g.append(q)
                    if rng.random()<0.5: break
        u=('L',len(grupos)); grupos.append(g)
        for q in g: pos[q]=u
    nf = rng.randint(0,2) if nfree is None else nfree
    Lpts=[('L',j) for j in range(len(grupos)+nf)]
    return pares,pos,grupos,Lpts
def rectas(k,pos,Lpts):
    R=[('r',i) for i in range(k)]
    lines=[frozenset(Lpts)]
    cubierto=set()
    for p,u in pos.items():
        a,b=sorted(p); s={('r',a),('r',b)}
        if u is not None: s.add(u)
        lines.append(frozenset(s))
    pts=R+Lpts
    for x,y in itertools.combinations(pts,2):
        if not any(x in l and y in l for l in lines): lines.append(frozenset({x,y}))
    return lines
def clases(lines,Ns,x):
    cl=[]
    for l in lines:
        if x in l:
            c=frozenset(l&Ns)-{x}
            if c: cl.append(c)
    return cl
def rango3(lines,Ns):
    return not any(Ns<=l for l in lines) and len(Ns)>=3
def chequear_pila(lines,N,a,borr,ords):
    Ns=set(N); cuts=[]; 
    for x,o in zip(borr,ords):
        assert rango3(lines,frozenset(Ns)), "rango"
        cl=clases(lines,frozenset(Ns),x)
        assert sorted(map(sorted,cl))==sorted(map(sorted,o)), ("clases",x)
        ws=[sum(a[y] for y in c) for c in o]
        c=set(itertools.accumulate(ws[:-1])); cuts.append(c); Ns.discard(x)
    assert len(Ns)<=2 or any(frozenset(Ns)<=l for l in lines), "resto"
    for s in range(len(borr)-1):
        w=a[borr[s+1]]
        for lp in cuts[s+1]:
            if not any(lp<=l<=lp+w for l in cuts[s]): return (s,lp)
    return None
