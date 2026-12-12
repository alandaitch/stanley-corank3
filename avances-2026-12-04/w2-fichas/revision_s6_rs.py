from revision_s6_lib import *
def rs(rng,neg=False):
    k,pos,Lpts,lines=instancia(rng); R=R_(k); N=R+Lpts
    g=rng.randint(1,8)
    sig=R[:]; rng.shuffle(sig)
    a={}
    a[sig[0]]=rng.randint(1,60)
    for t in range(1,k): a[sig[t]]=g*(k-t)          # a(r_k)=g, diferencias exactas g
    if neg:
        t=rng.randint(1,k-1)                            # baja una diferencia (o a(r_k)) en 1
        for t2 in range(1,t+1): a[sig[t2]]-=1
        if g==1 and t==k-1: return 'skip'
    for u in Lpts: a[u]=rng.randint(1,g)
    a[rng.choice(Lpts)]=g
    if rng.random()<0.5:
        for u in Lpts: a[u]=g
    ords=[]
    for s,cl in enumerate(etapas(lines,N,sig)):
        if s<k-1: last=[cls_de(cl,sig[s+1])]
        else:
            u=pos.get(frozenset({sig[k-2][1],sig[k-1][1]}))
            last=[cls_de(cl,u)] if u is not None else []
        rest=[c for c in cl if c not in last]; rng.shuffle(rest)
        ords.append(rest+last)
    return chequear_pila(lines,N,a,sig,ords)
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); neg=sys.argv[3]=='1'
f=c=0
while c<n:
    r=rs(rng,neg)
    if r=='skip': continue
    c+=1; f+= r is not None
print("RS","negativo" if neg else "","fallas",f,"de",c)
