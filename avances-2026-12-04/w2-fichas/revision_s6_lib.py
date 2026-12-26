# Segunda revision, seccion 6. Codigo propio. Usa revision_nrp_base.
import random, itertools, sys
from revision_nrp_base import config, rectas, clases, chequear_pila
R_ = lambda k: [('r',i) for i in range(k)]
def instancia(rng, kmin=3, kmax=7, n1=False):
    k=rng.randint(kmin,kmax)
    pares,pos,grupos,Lpts=config(k,rng,pfus=rng.random(),pfant=0.0 if n1 else rng.random()*0.5,nfree=rng.randint(0,2))
    while len(Lpts)<2: Lpts=Lpts+[('L',len(Lpts))]
    return k,pos,Lpts,rectas(k,pos,Lpts)
def etapas(lines,N,sig):
    Ns=set(N); out=[]
    for x in sig:
        out.append(clases(lines,frozenset(Ns),x)); Ns.discard(x)
    return out
def cls_de(cl,y): return [c for c in cl if y in c][0]
def ordenar_decr(rng,R,a):
    r1=rng.choice(R); resto=[x for x in R if x!=r1]; rng.shuffle(resto)
    resto.sort(key=lambda x:-a[x]); return [r1]+resto
