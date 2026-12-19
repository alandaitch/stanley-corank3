from revision_nrp_base import *
def rp(k,rng,margen=0,lightfirst=True):
    pares,pos,grupos,Lpts=config(k,rng,pfus=rng.random(),pfant=rng.random()*0.5)
    if len(Lpts)<2: Lpts=Lpts+[('L',len(Lpts))]
    lines=rectas(k,pos,Lpts)
    R=[('r',i) for i in range(k)]; N=R+Lpts
    a={x:rng.randint(1,6) for x in R}
    j1=max(R,key=lambda x:(a[x],rng.random()))
    aR=sum(a[x] for x in R)
    nolib=[u for u in Lpts if any(u in l and len(l&set(R))>=2 for l in lines)]
    lib=[u for u in Lpts if u not in nolib]
    rng.shuffle(nolib); rng.shuffle(lib)
    for i,u in enumerate(nolib):
        a[u]= rng.randint(1,30) if i==0 else max(1,aR-a[j1]+margen+(rng.choice([0,0,1,5]) if margen>=0 else 0))
    for u in lib: a[u]=rng.randint(1,30)
    def rayos(u):
        rs=[frozenset(l&set(R)) for l in lines if u in l and l&set(R)]
        b1=[r for r in rs if j1 in r][0]; resto=[r for r in rs if r!=b1]; rng.shuffle(resto)
        return [b1]+resto
    borr=[];ords=[]
    m=len(nolib)
    if m>=1:
        B=rayos(nolib[0]); tau=[j1]+[x for x in B[0] if x!=j1]+[x for r in B[1:] for x in r]
    else:
        tau=[j1]+rng.sample([x for x in R if x!=j1],k-1)
    Lrest=list(lib)+list(nolib)
    for v in lib:
        Lrest.remove(v); o=[frozenset({x}) for x in tau]+([frozenset(Lrest)] if Lrest else [])
        borr.append(v); ords.append(o)
    for i,u in enumerate(nolib):
        Lrest.remove(u); B=rayos(u) if i>0 else rayos(u)
        if i==0 and m>=1:
            # mismo orden de rayos que tau
            B=[]; seen=set()
            for x in tau:
                r=[frozenset(l&set(R)) for l in lines if u in l and x in l][0]
                if r not in seen: seen.add(r); B.append(r)
        o=B+([frozenset(Lrest)] if Lrest else [])
        borr.append(u); ords.append(o)
        if i==m-1: Bm=B
    if m>=1:
        js=[j1]+[x for x in Bm[0] if x!=j1]
        for r in Bm[1:]:
            js+= sorted(r,key=lambda x:a[x]) if lightfirst else sorted(r,key=lambda x:-a[x])
    else: js=tau
    for s in range(k-2):
        borr.append(js[s]); ords.append([frozenset({x}) for x in js[s+1:]])
    return chequear_pila(lines,N,a,borr,ords),(k,m,len(lib))
import sys
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); marg=int(sys.argv[3]); lf=sys.argv[4]=='1'
fallas=0; casos={}
for it in range(n):
    k=rng.randint(3,7)
    r,info=rp(k,rng,marg,lf)
    casos[(info[1]>0,info[2]>0)]=casos.get((info[1]>0,info[2]>0),0)+1
    if r: fallas+=1
print("fallas",fallas,"de",n,casos)
