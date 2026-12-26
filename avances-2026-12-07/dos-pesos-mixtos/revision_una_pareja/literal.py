# Definicion literal con pesos y orden de Gale. Contraste con la decision por clases.
import sys, random, itertools, subprocess
NM='0a1b2e3f4g'
def leer(t):
    bl=[];i=0
    while i<len(t):
        if t[i]=='[': bl.append([NM.index(t[i+1]),NM.index(t[i+2])]); i+=4
        else: bl.append([NM.index(t[i])]); i+=1
    return bl
def pesar(bl,rnd):
    ls=[(r,rnd.random(),i,j) for i,b in enumerate(bl) for j,r in enumerate(b)]
    ls.sort(); out=[[0]*len(b) for b in bl]; sp={}
    for p,(r,_,i,j) in enumerate(ls):
        out[i][j]=p+1
        if r%2: sp[r]=p+1
    return out,sp,len(ls)
def gale(A,B): return all(x<=y for x,y in zip(sorted(A),sorted(B)))
def pref(bl):
    o=[];c=[]
    for b in bl[:-1]: c=c+b; o.append(c)
    return o
def tiene(bl,sp,N):
    g=N+1; P=[[sp[1],sp[3]],[sp[5],sp[7]]]; u=set(sum(P,[]))
    items=P+[[x] for x in range(1,N+2) if x not in u]
    ps={len(p):p for p in pref(bl)}
    def rec(V,rest):
        v=len(V)
        if not rest: return True
        okI= v not in ps or gale(ps[v],V)
        for i,b in enumerate(rest):
            V2=V+b
            if len(b)==1: ok= okI or gale(V2,ps[v]+[g])
            else: ok= okI and (v+1 not in ps or gale(V2,ps[v+1]+[g]))
            if ok and rec(V2,rest[:i]+rest[i+1:]): return True
        return False
    return rec([],items)
def red(bl):
    for i,b in enumerate(bl):
        if len(b)==2:
            yield bl[:i]+[[b[0]],[b[1]]]+bl[i+1:]; yield bl[:i]+[[b[1]],[b[0]]]+bl[i+1:]
        elif b[0]%2==0: yield bl[:i]+bl[i+1:]
if __name__=='__main__':
    rnd=random.Random(5)
    if sys.argv[1]=='minimos':
        n=m=q=0
        for l in open(sys.argv[2]):
            bl=leer(l.strip()); n+=1; a=tiene(*pesar(bl,rnd)); rs=[tiene(*pesar(r,rnd)) for r in red(bl)]; q+=len(rs); m+= a and not any(rs)
        print('palabras',n,'minimos literales',m,'reducciones',q)
    else: # lista "palabra 0/1"
        n=d=0
        for l in open(sys.argv[2]):
            t,x=l.split(); n+=1; d+= tiene(*pesar(leer(t),rnd))!=(x=='1')
        print('palabras',n,'diferencias',d)
