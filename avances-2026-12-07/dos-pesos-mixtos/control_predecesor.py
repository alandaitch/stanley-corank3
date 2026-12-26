"""Control local del cierre de PREDECESOR_UNICO, §3. Codex, 19 de diciembre de 2026.
Ningún humano revisó este texto. No hay prueba general. Ejecutar con aserciones.
Se prueban listas sintéticas en el régimen de promedios, sin construir geometrías.
"""
from collections import Counter
from random import Random
r=Random(20261219)
cnt=Counter()
for m in range(2,13):
    for _ in range(800):
        K=10
        B=112*K
        t=sorted([B]+[B+r.randrange(K+1) for _ in range(m-1)])
        v=[K]+[r.randint(0,B+K-u) for u in t[1:]]
        d=4*(max(t)-B)+12*K
        p=2*(max(t)-B)+3*K
        D=r.randint(sum(v),m*d+p-1)
        rem=D-sum(v)
        blocks=[]
        while rem:
            a=r.randint(1,min(K,rem))
            blocks.append((a,0))
            rem-=a
        cs=[(a+b,1) for a,b in zip(t,v)]
        Q=m-1
        num=sum(t[:-1])+D-v[-1]
        def val(pair):
            return Q*pair[0]-num*pair[1]
        P=[]; N=[]; Z=[]
        for x in blocks+cs[1:-1]:
            (P if val(x)>0 else N if val(x)<0 else Z).append(x)
        used=[cs[0]]; acc=val(used[0])
        cnt['inicio negativo' if acc<0 else 'inicio no negativo']+=1
        def take(A):
            global acc
            x=A.pop(); used.append(x); acc+=val(x)
        while acc<0:
            assert P and not P[-1][1]
            take(P)
        while P and N:
            take(P if acc<num-Q*B else N)
        for group in [P,N,Z]:
            while group: take(group)
        assert acc==0
        used.append(cs[-1])
        total=n=0
        for a,c in used:
            if a>t[-1]:
                assert 0<=Q*total-num*n<=Q*(3*d-K)
                cnt['zonas']+=1
            total+=a; n+=c
        assert total==D+sum(t) and n==m and max(a for a,c in used)==used[0][0]
print(cnt)
