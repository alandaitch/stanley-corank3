"""OCREX1. Control independiente de franjas, raíz y obstrucción."""
from collections import Counter
from math import gcd
from functools import lru_cache

cuenta=Counter()


@lru_cache(None)
def arbol(n):
    if n==1:
        return {()}
    out=set()
    for k in range(1,n):
        for U in arbol(k):
            for V in arbol(n-k):
                out.add(tuple(sorted([(k,n-k),*U,*V])))
    return out


def esc(q,h):
    return [(q-1-i//h)*h for i in range((q-1)*h)]


def revisar(q,p,r,rects):
    # Todas las posiciones físicas se miden en la escala multiplicada por r.
    s=p+r
    lados={i*p+j*r:(i,j) for i in range(q) for j in range(q)}
    assert len(lados)==q*q
    virtual=[]
    def lados_ok(x,w):
        i,j=lados[x]
        h,k=lados[x+w]
        assert (h-i,k-j)==((1,0) if w==p else (0,w//r))
    for x,y,w,h in rects:
        lados_ok(x,w)
        lados_ok(y,h)
        if w!=p and h!=p:
            a,u=lados[x]
            b,v=lados[y]
            virtual.append((u,v,w//r,h//r,a,b))
    cells=Counter()
    for x,y,w,h,A,B in virtual:
        assert x+y+w+h==q
        for i in range(x,x+w):
            for j in range(y,y+h):
                cells[i,j]+=1
    assert cells==Counter((i,j) for i,h in enumerate(esc(q,1)) for j in range(h))
    (_,_,k,l,A,B),=[R for R in virtual if R[0]==R[1]==0]
    assert k+l==q and q-1<=A+B<=q
    if A+B==q:
        assert max(k,l)*r<=s
    else:
        assert k in (A,A+1)
    if k*r>s:
        assert (0,l,k-1,1,A,B) in virtual
        cuenta['vecina_superior']+=1
    if l*r>s:
        assert (k,0,1,l-1,A,B) in virtual
        cuenta['vecina_derecha']+=1
    assert q<=2*(p//r)+3
    cuenta['teselaciones']+=1


def recorrer(q,p,r):
    lower=esc(q,p)
    upper=esc(q,p+r)
    start=lower+[0]*(len(upper)-len(lower))
    def rec(f,hist,rects,left,resto):
        cuenta['prefijos']+=1
        if not left and not resto:
            assert f==upper
            revisar(q,p,r,rects)
            return
        # Llenar de abajo hacia arriba, con desempate a la izquierda.
        y,x=min((a,i) for i,(a,b) in enumerate(zip(f,upper)) if a<b)
        cand=set(resto)
        if left:
            cand.update([(r,p),(p,r)])
        for w,h in cand:
            if x+w>len(f) or y+h>upper[x+w-1] or any(k!=y for k in f[x:x+w]):continue
            peso=x+y+w+h
            if any(k>peso for k in hist[x:x+w]):continue
            if any(L+a==x and Y<y+h and y<Y+b and L+Y+a+b>peso
                   for L,Y,a,b in rects): continue
            # Si el vecino de la derecha ya está, controlar también su etiqueta.
            if any(L==x+w and Y<y+h and y<Y+b and L+Y+a+b<peso
                   for L,Y,a,b in rects): continue
            u=left
            t=list(resto)
            if p in (w,h):u-=1
            else:t.remove((w,h))
            rec(f[:x]+[y+h]*w+f[x+w:],hist[:x]+[peso]*w+hist[x+w:],
                rects+[(x,y,w,h)],u,t)
    for A in arbol(q):
        rec(start,[0]*len(start),[],q*(q-1),[(r*i,r*j) for i,j in A])


for q,p,r in [(2,3,2),(3,4,3),(3,5,2),(4,5,4),(4,5,3),(4,7,2)]:
    recorrer(q,p,r)
for q in range(2,19):
    for p in range(q+1,44):
        for r in range(2,p):
            if gcd(p,r)!=1:continue
            cuenta['parametros']+=1
            s=p+r
            for h in range(q):
                for u in range((h*s)//p+1):
                    if (h*s-u*p)%r==0:
                        assert u<=h
                    cuenta['anchos']+=1
            for a in range(q):
                b=q-1-a
                for k in {a,a+1}:
                    if not 1<=k<q or k*r<=s: continue
                    l=q-k
                    y=(q-a*p//s-1)*s
                    assert y>b*p+l*r
                    # Para que otra raíz desplazada encaje arriba,
                    # solo es posible perder una unidad de abscisa.
                    v=[i for i in (a,a+1) if i<k and i>0]
                    if v:
                        assert v==[k-1]
                        if (k-1)*r>s:
                            assert y>b*p+(l+1)*r
                            assert not [i for i in (a,a+1) if 0<i<k-1]
                    cuenta['raices_largas']+=1
for key,num in sorted(cuenta.items()):
    print(key,num)
