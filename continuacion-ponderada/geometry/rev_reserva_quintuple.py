"""Audita el prefijo tras reservar una recta larga."""
from fractions import Fraction
from math import comb
from itertools import accumulate

WORDS=('01230120101230101201230101201','01012301201012301012012301012')
def universal(k,word):
    L=len(word);I=list(map(int,word));assert I[0]==0 and all(b in (0,a+1) for a,b in zip(I,I[1:]+I[:1]))
    for j,d in zip((1,2,3),(3,5,10)):
        n=I.count(j);r=Fraction(n,L)
        def T(g):return sum(g-i-1 for i in range(g-1) if I[i%L]==j)
        # Una derivada periódica con media cero tiene primitiva periódica.
        # Construir los pulsos a dos períodos verifica aquí su desplazamiento.
        linear=Fraction(L**2*T(L)-L*n*comb(L,2),L)
        def D(g):return L**2*T(g)-L*n*comb(g,2)-linear*g
        assert all(D(g)==D(g+L) for g in range(2*L))
        M=max(D(g) for g in range(L));delta=D(k%L+1)-D(k%L)
        # k≥k0+29z, s=5+u+v,K=5+v. Se verifica por tres coeficientes.
        eps=(r-Fraction(1,d))*L**2*k/2
        if min(eps-M,2*eps+delta-M,8*eps+D(k%L)+5*delta-5*M)<0:return False
    return True

def extra(seed,k):
    word=[int(seed[i%len(seed)]) for i in range(k)]
    vals=[]
    for j,d in enumerate((3,5,10),1):
        T=[sum((g-i-1) for i in range(g-1) if i<k and word[i]==j) for g in range(k+2)]
        w=[comb(g,2)-d*T[g] for g in range(2,k+2)]
        # Cada grupo consume g−1 puntos de los k exteriores a L, como mínimo.
        dp=[0]
        for i in range(1,k+1): dp.append(min(dp[i-1],*(cost+dp[i-exp] for exp,cost in enumerate(w[:i],1))))
        vals.append((d*T[k]-comb(k,2)+dp[k]+d-1,d*word.count(j)-k))
    return vals

def main():
    print('Umbral infinito 210; fases por residuo',end=' ')
    ans=[]
    for r in range(29):
        k=210+(r-210)%29
        opts=[i for i,w in enumerate(WORDS) if universal(k,w)]
        assert opts;ans.append(opts[0])
    print(''.join(map(str,ans)))
    from rev_cinco_columnas import SEMILLAS
    difficult=[]
    for k in range(4,210):
        coefs=[extra(w,k) for w in set(SEMILLAS)|set(WORDS)]
        missing=[K for K in range(5,k+6) if not any(all(a+K*b>=0 for a,b in tab) for tab in coefs)]
        if missing:difficult.append((k,len(missing)))
    print('Mochila separada: pares pendientes',sum(n for _,n in difficult),'distribución',difficult)
if __name__=='__main__':main()
