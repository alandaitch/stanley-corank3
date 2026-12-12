from revision_s6_lib import *
def h2(rng,neg=False):
    k,pos,Lpts,lines=instancia(rng); R=R_(k); N=R+Lpts
    a={x:rng.randint(1,8) for x in R}
    for u in Lpts: a[u]=1
    pes=rng.sample(Lpts,min(len(Lpts),rng.choice([0,1,2,2,2])))
    pes+= [None]*(2-len(pes)); rng.shuffle(pes); h1,h2_=pes
    for h in (h1,h2_):
        if h is not None: a[h]=rng.randint(1,30)
    medio=[u for u in Lpts if u not in (h1,h2_)]
    if neg:
        if not medio: return 'skip'
        a[rng.choice(medio)]=rng.randint(2,30)
    sig=ordenar_decr(rng,R,a)
    ords=[]
    for cl in etapas(lines,N,sig):
        first=[cls_de(cl,h1)] if h1 is not None else []
        last=[cls_de(cl,h2_)] if h2_ is not None else []
        mid=[c for c in cl if c not in first+last]; rng.shuffle(mid)
        ords.append(first+mid+last)
    return chequear_pila(lines,N,a,sig,ords)
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); neg=sys.argv[3]=='1'
f=0;c=0
while c<n:
    r=h2(rng,neg)
    if r=='skip': continue
    c+=1; f+= r is not None
print("H2", "negativo" if neg else "", "fallas",f,"de",c)
