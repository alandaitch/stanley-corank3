"""Separación auténtica de longitudes en subespacios de dos redes transversales."""
from itertools import combinations
from math import comb
from collections import Counter


def main():
    st=Counter()
    for q in (16,24,32,48,64):
        g=q//2;rays=[frozenset(x*q+v for v in range(r*g,(r+1)*g)) for x in range(q) for r in range(2)]
        ext=[frozenset(x*q+b for x in range(q)) for b in range(q)]
        ext.extend(frozenset(x*q+(x+b)%q for x in range(q)) for b in range(q-12))
        assert all(len(a&b)<=1 for a,b in combinations(rays+ext,2));W=q*q;T=(len(ext)-1)*(q-g+1);U=W-q
        assert T<=(g-1)*len(rays)-g-g
        assert U>=g+2*g-3+len(rays)-q
        # Las parejas de rayos distintos que no pagó ninguna transversal son rectas ordinarias.
        e2=comb(W,2)-sum(comb(len(x),2) for x in rays+ext)
        assert e2>=3*(len(rays)-1) and W<4*U
        st.update(geometrias=1,rectas_largas=len(ext),rayos=len(rays),ordinarias=e2)
    print(dict(st))
if __name__=='__main__':main()
