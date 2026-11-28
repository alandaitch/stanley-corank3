"""Certifica bloques binarios cortos por desigualdades válidas para toda razón A/b."""
from itertools import permutations,product,combinations_with_replacement
from functools import lru_cache
from collections import Counter
import json
from pathlib import Path

# H=el pesado, L=el liviano, O=el auxiliar nulo.
ORIENT={'HH':('HH',),'LL':('LL',),'HL':('HL','LH'),'HO':('HO','OH'),'LO':('LO','OL')}
def perfiles(h,l):
    for s in ('H','L'):
        for x in range(min(h-(s=='H'),l-(s=='L'))+1):
            a=h-(s=='H')-x;b=l-(s=='L')-x
            if a%2==0 and b%2==0:
                yield tuple(sorted(['HH']*(a//2)+['LL']*(b//2)+['HL']*x+[s+'O']))
def num(g):
    return (g.count('H')+g.count('L'), g.count('H'))
def adherente(x,y):return x[0]<=y[0] and x[1]<=y[1]
def dif(x,y):return (x[0]-y[0],x[1]-y[1])
def sum_(x,y):return (x[0]+y[0],x[1]+y[1])
@lru_cache(None)
def orders(T):return sorted(set(permutations(T)))
@lru_cache(None)
def paredes(T):
    out=[]
    for w in orders(T):
        cuts=[];p=(0,0)
        for g in w[:-1]:p=sum_(p,num(g));cuts.append(p)
        out.append((w,cuts))
    return out
def busca(a,b,c,exterior=True):
    for groups in orders(a):
        for z in product(*(ORIENT[g] for g in groups)):
            if exterior and (z[0][0]!='H' or z[-1][-1]!='H'):continue
            cut=(0,0);B=[];C=[]
            for g,g2 in zip(z,z[1:]):
                cut=sum_(cut,num(g))
                B.append((cut,sum_(cut,dif((1,1),num(g[1])))))
                C.append((dif(cut,dif((1,1),num(g2[0]))),cut))
            def match(T,r):
                for w,cs in paredes(T):
                    if all(adherente(lo,t) and adherente(t,hi) for t,(lo,hi) in zip(cs,r)):return w
            wb=match(b,B)
            if wb is not None:
                wc=match(c,C)
                if wc is not None:return [z,wb,wc]
    return None

if __name__=='__main__':
    records=[];fail=[];stat=Counter()
    for h in range(3,6):
        for l in range(1,6):
            if (h+l)%2==0:continue
            profiles=list(perfiles(h,l))
            for o in combinations_with_replacement(profiles,3):
                options=[]
                for a,b,c in permutations(o):
                    if a.count('HL')==max(v.count('HL') for v in o):
                        options.append((a,b,c))
                sol=None
                for a,b,c in options:
                    v=busca(a,b,c)
                    if v is not None:sol=(a,b,c,v);break
                if sol is None:fail.append((h,l,o))
                else:records.append((h,l,sol))
                stat['ternas']+=1
    d=Path(__file__).parent
    (d/'impar_binario.cert.json').write_text(json.dumps(records,separators=(',',':')))
    print('certificados',len(records),'fallas',len(fail))
    for f in fail:print(f)
