# Lee las fallas publicadas y cuenta las que estan en una ventana apretada.
import sys,re,collections
D=sys.argv[1]
tot=0; apret=0; porc=collections.Counter(); tipo=collections.Counter()
for fn in ('dos_pasos_fallas.txt','dos_pasos_fallas_c10.txt'):
    for line in open(D+'/'+fn):
        m=re.search(r'c=(\d+) m1:(.*?)\| m2:(.*?)\| m3:(.*?)\| C',line)
        if not m: continue
        c=int(m.group(1))
        par=lambda s:[tuple(sorted(int(ch,16) for ch in t)) for t in s.split()]
        m1,m2,m3=par(m.group(2)),par(m.group(3)),par(m.group(4))
        tot+=1; porc[c]+=1
        if (c-3,c-2) in m2: apret+=1
        # (K1),(K2) y tipo
        assert len(m3)==2
        (u,v),(x,y)=sorted(m3)
        k1 = u<v<x<y<=c-4
        k2 = len(m2)==2 and all(max(pr)>y for pr in m2)
        n=c-2
        esp=set(a for pr in m2+m3 for a in pr)-{n}
        t='otro'
        if k1 and k2:
            comp=[pr for pr in m2 if n in pr]
            if comp:
                r=[a for a in comp[0] if a!=n][0]
                if r==max(esp): t='T'
                else:
                    # tipo F
                    otros=[pr for pr in m2 if n not in pr][0]
                    if r in (u,v) and set(otros)&{u,v} and max(otros)>y: t='F'
            else:
                a,b=sorted(m2, key=lambda pr:min(pr))
                if min(b)>max(a) or min(a)>max(b): t='L'
        tipo[(k1,k2,t)]+=1
print('fallas',tot,'por c',dict(porc),'en ventana apretada',apret)
print('por (K1,K2,tipo):',dict(tipo))
