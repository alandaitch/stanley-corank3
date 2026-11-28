"""Descarta todas las dilataciones separables de la única representación simple."""
from itertools import combinations_with_replacement,product
from prohibicion import h_uniform3
def opciones(weights):
    d=len(weights)-3
    n=sum(weights)
    h=h_uniform3(weights)
    nf=0
    volume_matches=0
    for step in range(1,(n-3)//d+1):
        rem=n-d*step
        for a,b,c in combinations_with_replacement(range(1,rem+1),3):
            if a+b+c!=rem: continue
            nf+=1
            gg=[0]*(n-2)
            for x,y,z in product(range(a+d*step),range(b+d*step),range(c+d*step)):
                level=sum(max(0,1+(t-l)//step) for t,l in [(x,a),(y,b),(z,c)])
                if level<=d: gg[x+y+z]+=1
            volume_matches+=sum(gg)==sum(h)
            if gg==h:
                return nf,volume_matches,(a,b,c,step)
    return nf,volume_matches,None
if __name__=='__main__':
    for w in [(1,2,3,4),(1,1,2,3),(2,3,4,5),(1,1,1,1,2),(1,1,2,2,3),(1,2,2,3,4),
              (1,2,3,4,5),(1,2,3,4,5,6),(3,3,3,1)]:
        print('pesos',w,'candidatos, volúmenes correctos, certificado',opciones(w))
