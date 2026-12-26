"""Perfiles binarios por cantidades de parejas. Ningún humano revisó este código."""
from collections import Counter
from itertools import product
import signal


def fila(na,nb,aa,ab,bb,suelto):
    U,V = ('A','B') if na>=nb else ('B','A')
    m,d = min(na,nb),abs(na-nb)//2
    f = [U+U]*d
    pares = Counter(AA=aa,AB=ab,BB=bb)
    pares[U+U] -= d
    assert min(pares.values())>=0
    fin = []
    excepcional = False
    if suelto==V:
        fin=[V,U+U]
        pares[U+U]-=1
    elif suelto==U:
        if ab:
            fin=[V+U,U]
            pares['AB']-=1
        else:
            fin=[U]
            excepcional=True
    assert pares['AA']==pares['BB']>=0
    if not excepcional and suelto:
        assert sum(pares.values())==m-1
    f+=['AA','BB']*pares['AA']+['AB']*pares['AB']+fin
    assert Counter(''.join(f))==Counter(A=na,B=nb)
    assert Counter(''.join(sorted(p)) for p in f if len(p)==2)==Counter(AA=aa,AB=ab,BB=bb)
    assert ''.join(p for p in f if len(p)==1)==suelto
    # Para A>=B>=0 registramos coeficientes en B y en A-B.
    n=h=0
    cortes=[]
    pedidos=[]
    for p in f:
        for letra in p:
            n+=1
            h+=int(letra=='A')
            pedidos.append((n,h))
        cortes.append((n,h))
    return (int(excepcional),pares['AA']),cortes,pedidos


def comprobar(nmax):
    perfiles=pasos=pruebas=0
    for n in range(3,nmax+1):
        for a in range(1,n):
            b=n-a
            ls=[]
            for s in ('A','B') if n%2 else ('',):
                na,nb=a-(s=='A'),b-(s=='B')
                for mixtos in range(na%2,min(na,nb)+1,2):
                    ls.append(fila(a,b,(na-mixtos)//2,mixtos,(nb-mixtos)//2,s))
            perfiles+=len(ls)
            for (k,c,_),(l,_,p) in product(ls,repeat=2):
                if k<l:
                    continue
                pasos+=1
                # Todas las parejas de la primera fila se tratan como reales.
                # En la segunda se pide incluso cada interior de pareja.
                C=set(c)
                for i,j in p:
                    assert any((i+u,j+v) in C for u in (0,1) for v in (0,1)), (a,b,k,l,c,p,i,j)
                    pruebas+=1
    print('Máximo de exteriores:',nmax,'perfiles:',perfiles,'pasos:',pasos,'pedidos:',pruebas)


if __name__=='__main__':
    signal.alarm(45)
    comprobar(30)
