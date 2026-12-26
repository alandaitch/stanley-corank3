from revision_s6_lib import *
def lu(rng,neg=False):
    k,pos,Lpts,lines=instancia(rng,n1=True); R=R_(k); N=R+Lpts
    g=rng.randint(1,20)
    a={x:rng.randint(1,20) for x in R}
    for u in Lpts: a[u]=g
    if neg:
        u=rng.choice(Lpts); a[u]=g+rng.choice([-1,1])*rng.randint(1,g) if g>1 else g+rng.randint(1,20)
        if a[u]<1: a[u]=g+1
    sig=R[:]; rng.shuffle(sig)
    ords=[]
    for s,cl in enumerate(etapas(lines,N,sig)):
        fich=[cls_de(cl,sig[t]) for t in range(k-1,s,-1)]
        rest=[c for c in cl if c not in fich]; rng.shuffle(rest)
        ords.append(fich+rest)
    return chequear_pila(lines,N,a,sig,ords)
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); neg=sys.argv[3]=='1'
f=sum(lu(rng,neg) is not None for _ in range(n))
print("LU","negativo" if neg else "","fallas",f,"de",n)
