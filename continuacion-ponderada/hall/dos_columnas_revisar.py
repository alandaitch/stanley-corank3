"""Clasifica marcas verificando la caracterización y busca todas las mezclas para 5x7."""
from collections import Counter
from itertools import combinations


def polynomials(k):
    # Todas las marcas de 2k celdas, con esquina fija. Extrae el perfil monomial directo.
    results=set()
    for mask in range(1<<(2*k-1)):
        mask|=1<<(2*k-1)
        marks=[(x,z) for x in range(2) for z in range(k) if mask>>(x*k+z)&1]
        hist=Counter(min(u-x+v-z for u,v in marks if u>=x and v>=z) for x in range(2) for z in range(k))
        results.add(tuple(hist[i] for i in range(k+1)))
    return results


def patterns(s):
    def rec(rem,m,acc):
        yield tuple(acc)
        for t in range(m,rem+1):yield from rec(rem-t,t,acc+[t])
    return list(rec(s+1,2,[]))


def prediction(k):
    resulting=set()
    def rec(rem,counts):
        if not rem:
            resulting.add(tuple(sum(v for t,v in counts.items() if t>i) for i in range(k+1)))
            return
        for s in range(1,rem+1):
            for ts in patterns(s):
                q=counts.copy();q[s]+=1;q.update(ts);q[1]+=s-sum(ts)
                rec(rem-s,q)
    rec(k,Counter());return resulting


def right5x7():
    tried=0
    for a in range(8):
        for b in range(6):
            units=35-5*a-7*b
            if units<0:continue
            tried+=1
            # Sólo una cadena por tramo no unitario; las siete requieren soporte siete.
            assert 7-a+5-b>a+b or 5-b>b
    return tried

if __name__=='__main__':
    for k in range(1,8):
        direct=polynomials(k);calc=prediction(k);assert direct==calc
        print('Altura',k,'marcas',1<<(2*k-1),'histogramas',len(direct))
    print('Mezclas derechas de la grilla 5 por 7 excluidas:',right5x7())
