"""Audita semillas de ocho exteriores y cubre todos los inventarios sin cargar el buscador."""
from collections import Counter,defaultdict
from functools import cache
from gzip import open as gzopen
from itertools import accumulate,product
from json import loads
from math import comb
from pathlib import Path
import sys

k=8
def particiones(n,mayor):
    if not n:
        yield ()
    else:
        for a in range(min(n,mayor),0,-1):
            for resto in particiones(n-a,a):yield (a,)+resto
tipos=list(particiones(k,k-1))
code={pat:i for i,pat in enumerate(tipos)}
pieces=[Counter(x for x in p if x>=2) for p in tipos]
def nucleo(Q):
    orig=Counter(Q);orig[2]=comb(k,2)-sum(comb(x,2) for x in Q)
    return orig
def h_directo(Q):
    inv=nucleo(Q);out=[]
    for j in range(k-2):
        out.append(comb(j+2,2)-sum(n*comb(j-k+w+2,2) for w,n in inv.items() if w>=k-j))
    return out
def revisa_semilla(row,st):
    Q=tuple(row['Q']);P=tuple(map(tuple,row.get('cast',[])));cs=[tuple(row[h]) for h in 'AB']
    cab=[tuple(row[h]) for h in 'ab']
    for cuts,head in zip(cs,cab):
        assert all(0<x<k for x in cuts)
        assert sorted(b-a for a,b in zip((0,)+cuts,cuts+(k,)))==sorted(head)
    if 'generators' in row:
        allG=[tuple(v) for v in row['generators']];ideal=set()
        for x,y,z in allG:
            assert min(x,y,z)>0 and x+y+z==k
            assert any(z<=c<=k-x for c in cs[0]) and any(z<=c<=k-y for c in cs[1])
            ideal.update(product(range(x),range(y),range(z)))
        H=Counter(map(sum,ideal));assert [H[i] for i in range(k-2)]==h_directo(Q)
        st['ideales_unitarios']+=1
    else:
        # Exponentes bivariados: primer entero coeficiente de b; segundo, máscara de centros.
        full=(1<<len(P))-1;geom=Counter({(0,0):1});remaining=nucleo(Q)
        for S in P:remaining.subtract(v for v in S if v>=2)
        assert min(remaining.values())>=0
        for v,num in remaining.items():geom[k-v,full]-=num
        # Ficticia si queda un centro: su resta y su corrección adicional se cancelan.
        geom[k,0]-=1
        for i,S in enumerate(P):
            mask=full^(1<<i)
            for v in S:geom[k-v,mask]-=1
            geom[k,mask]+=len(S) # d_p−1, incluyendo la común.
        unit_degree=sum(v*num for v,num in remaining.items())+k*len(P)
        geom[k-1,full]+=unit_degree-k;geom[k,full]-=sum(geom.values())
        prev=None;observed=Counter();allrows=row['rows']
        assert len(allrows)==k-row['primary']
        for s,letter in enumerate(allrows,1):
            assert len(letter)>=2
            terms=[];cuts=set();mask=0;v=0
            for z in letter:
                if z<0:
                    # Los centros aparecen siempre en un orden, indicado por P.
                    t=1<<mask.bit_count();mask|=t;q=-z-1
                else:
                    assert z>0;q=z;t=0
                v+=q;terms.append((q,t));cuts.add((v,mask))
            assert (v,mask)==(k-s,full)
            cuts.remove((v,mask));assert len(cuts)==len(letter)-1
            for c,mask in cuts:
                assert prev is None or (c,mask) in prev or (c+1,mask) in prev
                assert any(s<=a<=k-c for a in (*cs[0],k))
                assert any(s<=a<=s+c for a in (*cs[1],k))
            prev=cuts
            # Numerador de la escalera plana, desplazada y con espesor b.
            stair=Counter({(0,0):1,(k-s,full):len(terms)-1})
            for q,tag in terms:stair[k-s-q,full^tag]-=1
            for (q,tag),mult in stair.items():
                observed[q+s-1,tag]+=mult;observed[q+s,tag]-=mult
            st['pisos']+=1;st['cortes_simbólicos']+=len(cuts)
        assert observed==geom,(Q,P,row,observed-geom,geom-observed)
        st['semillas_firmadas']+=1
    return Q,tuple(sorted(code[p] for p in P)),code[cab[0]],code[cab[1]]

def refinable(child,parent):
    def insert(i,res):
        if i==len(child):return not any(res)
        for j,capacity in enumerate(res):
            if capacity<child[i]:continue
            new=list(res);new[j]-=child[i]
            if insert(i+1,new):return True
        return False
    return len(child)>=len(parent) and insert(0,parent)
ref=[[refinable(a,b) for b in tipos] for a in tipos]
@cache
def can(mask,a,b):
    if not mask:return True
    i=min((j for j in range(len(tipos)) if mask>>j&1),key=lambda h:len(tipos[h]))
    sub=mask^(1<<i)
    return ref[i][a] and can(sub,i,b) or ref[i][b] and can(sub,a,i)

def perfiles():
    # Contar todas las familias por coste de parejas y dejar las ordinarias implícitas.
    for nr7,nr6,nr5,nr4,nr3 in product(range(2),range(2),range(3),range(5),range(10)):
        Q=(7,)*nr7+(6,)*nr6+(5,)*nr5+(4,)*nr4+(3,)*nr3
        inv=nucleo(Q)
        if inv[2]<0:continue
        if Q and sum(comb(v-1,2) for v in Q[1:])>comb(k-Q[0],2):continue
        if len(Q)>1 and Q[0]+Q[1]>k+1:continue
        yield Q,inv
def revisar_archivo(path):
    store=defaultdict(set);st=Counter()
    with gzopen(path,'rt') as src:
        for line in src:
            Q,P,a,b=revisa_semilla(loads(line),st);store[Q].add((P,a,b))
    for Q,inv in perfiles():
        opts=list(store[Q]);assert opts
        cs=[i for i,p in enumerate(tipos) if len(p)<k and all(inv[v]>=c for v,c in pieces[i].items()) and
            all(v<=len(p) or times<=pieces[i][v] for v,times in inv.items())]
        nums=[0]*len(tipos)
        def event(mask):
            for P,a,b in opts:
                remain=mask;valid=True
                for i,n in Counter(P).items():
                    if nums[i]<n:valid=False;break
                    if nums[i]==n:remain^=1<<i
                if valid and can(remain,a,b):return True
            return False
        def dfs(j,left,mask):
            if j==len(cs):
                assert event(mask),(Q,[(tipos[h],nn) for h,nn in enumerate(nums) if nn])
                st['inventarios']+=1;return
            i=cs[j];p=pieces[i];limit=min(left[v]//num for v,num in p.items())
            for n in range(limit+1):
                nums[i]=n;dfs(j+1,left,mask|((1<<i) if n else 0))
                for v,num in p.items():left[v]-=num
            for v,num in p.items():left[v]+=(limit+1)*num
            nums[i]=0
        dfs(0,dict(inv),0)
    print(dict(st))
if __name__=='__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]/'local/ocho_exteriores_testigos.jsonl.gz'
    revisar_archivo(path)
