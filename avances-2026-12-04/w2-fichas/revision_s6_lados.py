# Lectura del Lema de lados: con H = L y todas las posiciones en H (N1), las desigualdades de lados equivalen a (F).
from revision_s6_lib import *
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2])
est={}
for _ in range(n):
    k,pos,Lpts,lines=instancia(rng,3,6,n1=True); R=R_(k); N=R+Lpts
    a={x:rng.randint(1,9) for x in N}
    sig=R[:]; rng.shuffle(sig); w=Lpts[:]; rng.shuffle(w)
    st=etapas(lines,N,sig)
    ords=[[cls_de(cl,h) for h in w] for cl in st]
    def izq(s,j): return sum(sum(a[y] for y in c) for c in ords[s][:j])
    def der(s,j): return sum(sum(a[y] for y in c) for c in ords[s][j+1:])
    lados=all(izq(s+1,j)<=izq(s,j) and der(s+1,j)<=der(s,j) for s in range(k-1) for j in range(len(w)))
    p=lambda s,t: pos[frozenset({sig[s][1],sig[t][1]})]
    F=True
    for s in range(k-1):
        for c in range(len(w)+1):
            P=set(w[:c])
            D=sum(a[sig[t]] for t in range(s+1,k) if p(s,t) in P)-sum(a[sig[t]] for t in range(s+2,k) if p(s+1,t) in P)
            if not 0<=D<=a[sig[s+1]]: F=False
    est[(lados,F)]=est.get((lados,F),0)+1
print("(lados, F):",est)
