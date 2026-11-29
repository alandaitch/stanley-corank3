# Control: espacios lineales de 8 puntos con beta = 8.
# beta = 1 - k + sum(|L|-1); sum C(|L|,2) = C(k,2). Busca rectas de 3+ puntos.
from itertools import combinations
k=8
def multisets(rest_x, rest_x2, maxx):
    if rest_x==0: 
        if rest_x2==0: yield []
        return
    for x in range(min(maxx,rest_x),0,-1):
        if x*x<=rest_x2:
            for r in multisets(rest_x-x,rest_x2-x*x,x): yield [x]+r
need_x=8-1+k  # sum(|L|-1)=beta-1+k
need_x2=k*(k-1)-need_x  # sum x^2 = k(k-1) - sum x
cands=[m for m in multisets(need_x,need_x2,k-2)]
print("multiconjuntos de |L|-1:",cands)
# busqueda: rectas grandes (x>=2) como conjuntos que se cortan en <=1 punto
def search(sizes, chosen):
    if not sizes: return chosen
    s=sizes[0]
    for L in combinations(range(k),s):
        if all(len(set(L)&set(M))<=1 for M in chosen):
            if chosen and len(chosen)>0 and sizes[0]==len(chosen[-1]) and L<chosen[-1]: continue
            r=search(sizes[1:],chosen+[L])
            if r: return r
    return None
for m in cands:
    big=[x+1 for x in m if x>=2]
    r=search(big,[])
    print(m, "existe" if r else "no existe", r)
