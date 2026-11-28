"""Verifica las 5.292 contradicciones y la parte infinita mediante aritmética entera."""
from itertools import product
from math import comb
from pathlib import Path
FASES=('012010123','012301201','010123012')


def triangular(word,k,n):
    return sum((n-i-1) for i in range(n-1) if int(word[i%len(word)])==k)


def main():
    word=FASES[0];inf=[]
    for j in (1,2,3):
        h=word.count(str(j))
        def t(n):
            return 81*triangular(word,j,n)-9*h*comb(n,2)
        den=t(9);D=[t(i)-i*(den//9) for i in range(18)]
        assert den%9==0 and D[:9]==D[9:];inf.append((min(D),max(D)))
    assert inf==[(-72,0),(-27,27),(0,90)]
    for sw in FASES:
        s=list(map(int,sw))
        assert s[0]==0 and all(b in (0,a+1) for a,b in zip(s,s[1:]+s[:1]))
    seen=set();lastW=-1
    path=Path(__file__).with_name('fase_nueve_0.cert')
    for line in path.read_text().splitlines():
        W,j1,j2,j3,*coeff=map(int,line.split());J=(j1,j2,j3);item=(W,J)
        assert 5<=W<=200 and item not in seen and J in set(product((1,2,3),repeat=3));seen.add(item)
        if W!=lastW:
            gs=tuple(range(1,W-3))
            sol=[[(triangular(w,j,W),tuple(triangular(w,j,g) for g in gs))
                  for j in (1,2,3)] for w in FASES]
            lastW=W
        assert len(coeff)==9
        a,b,c,d,u,v,w,mu,nu=coeff
        assert min(coeff[:7])>=0
        caps=[sol[k][j-1] for k,j in enumerate(J)];windows=(u,v,w)
        for pos,g in enumerate(gs):
            x=a-d+mu*g+nu*comb(g,2)+sum(m*tab[pos] for m,(_,tab) in zip(windows,caps))
            assert x<=0
        for l in range(2,6):
            x=(b if l==5 else 0)-c*(0,1,3,6)[l-2]+d+nu*comb(l,2)
            x+=sum(m*max(l-1-j,0) for m,j in zip(windows,J))
            assert x<=0
        rhs=5*a+b-(comb(W-5,2)+6)*c+mu*W+nu*comb(W,2)
        rhs+=sum(m*(cap+1) for m,(cap,tab) in zip(windows,caps))
        assert rhs>0
    assert len(seen)==196*27
    print('Cobertura entera',len(seen),'contradicciones; W entre 5 y 200; fases',FASES)
    print('Para cada W≥201, intervalos exactos de las correcciones',inf)

if __name__=='__main__':main()
