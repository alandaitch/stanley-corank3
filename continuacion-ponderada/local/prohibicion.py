"""Obstrucción a obtener el vector como prefijo exacto de un dual simple."""
from math import comb
from itertools import product

def h_uniform3(weights):
    n=sum(weights)
    d=n-3
    f=[0]*(d+1)
    for taken in product(*(range(w+1) for w in weights)):
        if sum(v<w for v,w in zip(taken,weights))<3:
            continue
        count=1
        for a,s in zip(weights,taken):
            count*=comb(a,s)
        f[sum(taken)]+=count
    return [sum(f[j]*(-1)**(i-j)*comb(d-j,i-j) for j in range(i+1)) for i in range(d+1)]
def numerator(h):
    return [sum((-1)**j*comb(3,j)*h[i-j] for j in range(min(3,i)+1)) for i in range(len(h))]
if __name__=='__main__':
  for weights in [(3,3,3,3),(3,3,4,5),(3,3,3,1)]:
    h=h_uniform3(weights)
    print(weights,'h=',h,'numerador=',numerator(h))
