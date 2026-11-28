from itertools import combinations,permutations,product
from functools import cache
from collections import Counter
from exteriores_en_dos_listas import cuts,splits
@cache
def rows(s,nt):
    total=7-s
    if s<=nt:words=[[1]*place+[2]+[1]*(total-2-place) for place in range(total-1)]
    else:words=[[1]*total]
    return tuple(tuple(word[:i]+[0]+word[i:]) for word in words for i in range(1,len(word)))
@cache
def levels(word):
    flag=v=0;out=[]
    for j in word[:-1]:
        if not j:flag=1
        v+=j;out.append((flag,v))
    return tuple(out)
@cache
def applies(s,c1,c2,word):
    return all(any(s<=x<=7-v for x in (*c1,7)) and any(s<=x<=s+v for x in (*c2,7))
               for _,v in levels(word))
@cache
def compatible(before,after):
    return all((e,v) in levels(before) or (e,v+1) in levels(before) for e,v in levels(after))
@cache
def witness(nt,A,B):
    for c1,c2 in product(cuts(A),cuts(B)):
        lists=[[w for w in rows(s,nt) if applies(s,c1,c2,w)] for s in (1,2,3)]
        for path in product(*lists):
            if all(compatible(a,b) for a,b in zip(path,path[1:])):
                return c1,c2,path
def solve(nt,types):
    rem=sorted(set(p for p in types if max(p)<4),key=len)
    def rec(i,a,b):
        if i==len(rem):
            one=(1,)*7
            cert=witness(nt,a[0] if a else one,b[0] if b else one)
            return (a,b,cert) if cert else None
        c=rem[i]
        if not a or splits(c,a[-1]):
            v=rec(i+1,a+[c],b)
            if v:return v
        if a and (not b or splits(c,b[-1])):return rec(i+1,a,b+[c])
    return rec(0,[],[])
if __name__=='__main__':
    for nt in (1,2,3):
        types=[(4,1,1,1),(3,2,1,1),(2,2,2,1),(2,2,1,1,1),(2,1,1,1,1,1),(1,)*7]
        if nt>=2:types.append((3,1,1,1,1))
        print('Triples',nt,'testigo',solve(nt,types))
