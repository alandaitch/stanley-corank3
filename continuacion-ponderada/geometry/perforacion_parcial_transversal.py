"""Una eliminación arbitraria por grupo en diseños transversales finitos."""
from collections import Counter
from itertools import accumulate
from random import Random
from perforacion_total_transversal import triangle
from techos_de_franjas import roof,quo

def small_plates(q,indices,rows,stats):
    bands=[]
    for j in sorted(indices,reverse=True):
        own=set(accumulate(rows[j]))
        for z in reversed(range(1,j+1)):
            marks=set(range(2,q-j+1)) if z==j else set()
            if z in own:marks.add(1)
            marks.add(q)
            bands.append(tuple(sorted(marks)))
        stats['placas mixtas']+=1
    return bands

def pack(q,h,hit,demand,trays,stat,mult=1):
    m=q//2
    if h<=1:K=h;row={0:[]}
    else:
        K,row=triangle(h,hit)
        if K==h:row={i:([i] if i else []) for i in range(h)}
    u=max(0,min(h-1,q-h))
    target_indices=list(range(1,u+1))
    extra=q%2==0 and h>=m+1 and K<=m
    if extra:target_indices.append(m);stat['placa media']+=1
    vertical=[]
    # Si los rayos tienen tamaño Q o Q−1, se agregan (Q/q−1) placas
    # de q tramos idénticos para cada j≤u. Las guardas conservan su orden.
    for j in sorted(target_indices,reverse=True):
        vertical.extend(small_plates(q,[j],row,stat))
        if j<=u:
            elementary={j:[j]}
            for _ in range(mult-1):vertical.extend(small_plates(q,[j],elementary,stat))
    vmin=q-h+1
    slots=(q-1)//2
    if K<=(q+1)//2:
        vr=range(vmin,slots+1)
        middle=[row[v]+row[q-v][::-1] for v in vr]
    else:
        vr=range(q-K,vmin-1,-1)
        middle=[row[q-v]+row[v][::-1] for v in vr]
    horizontal=[tuple(accumulate(v)) for v in middle]
    for a,b in zip(horizontal,horizontal[1:]):assert all(x in b or x+1 in b for x in a)
    # Las dos franjas más altas reciben, respectivamente, las dos familias especiales.
    ids=[j for j,height in sorted(trays,key=lambda t:-t[1])]
    baskets=[[ids[0]],[ids[1]],ids[2:]]
    heights=dict(trays)
    caps=[sum(heights[j] for j in group) for group in baskets]
    caps[0]-=len(vertical);caps[1]-=len(horizontal);assert min(caps)>=0
    stock=[demand[q]]
    patterns=[(q,)]
    if q%2==0:
        # Sólo la fila m especial y una secundaria excepcional podrían utilizar m.
        native_mid=sum(v==m for w in middle for v in w)
        if extra:native_mid+=sum(t==m for t in row[m])
        spare=demand[m]-native_mid-(q-1)*extra
        assert spare>=0 and spare%2==0
        patterns.append((m,q));stock.append(spare//2)
    patterns.extend((q-i,q) for i in reversed(range(1,slots+1)))
    stock.extend(demand[q-i] for i in reversed(range(1,slots+1)))
    distributions=[[0]*len(stock) for _ in caps]
    for b,cap in enumerate(caps):
        take=min(slots,cap)
        for j in range(len(stock)-take,len(stock)):
            assert stock[j]>0
            distributions[b][j]=1;stock[j]-=1
    for b,cap in enumerate(caps):
        free=cap-sum(distributions[b])
        for j,z in enumerate(stock):
            take=min(z,free);stock[j]-=take;distributions[b][j]+=take;free-=take
        assert not free
    assert not any(stock)
    full={}
    for b in range(3):
        groups=distributions[b]
        rr=[v for v,count in zip(patterns,groups) for _ in range(count)]
        if b==0:rr+=vertical
        if b==1:rr+=horizontal
        idx=0
        for j in baskets[b]:
            full[j]=rr[idx:idx+heights[j]];idx+=heights[j]
        assert idx==len(rr)
    if vertical and horizontal:stat['ambas piezas']+=1
    return [row for j,_ in trays for row in full[j]]

def main():
    rng=Random(299191);stat=Counter()
    for q in (5,7,8,11,13,16,17,19,23,29,31):
        trials=range(q+2) if q<=17 else (0,1,4,q//2,q//2+2,q-2,q,q+1)
        for h in trials:
            for seed in range(2):
                pick=set(rng.sample(range(q+1),h));a=rng.randrange(q);b=rng.randrange(q)
                value=(lambda a,x,b:quo(a,x,q)^b) if q in (8,16) else (lambda a,x,b:(a*x+b)%q)
                removed=[(rng.randrange(q) if seed else (value(a,x,b) if x<q else a)) if x in pick else None for x in range(q+1)]
                hit=[];rest=[]
                for A in range(q):
                    for B in range(q):
                        ls=[value(A,x,B) for x in range(q)]+[A]
                        d=[i for i in pick if removed[i]==ls[i]]
                        if len(d)>=2:hit.append(d)
                        if q+1-len(d)>=2:rest.append([i for i in range(q+1) if i not in d])
                gg=[q-(i in pick) for i in range(q+1)]
                area,_=roof(sorted(gg,reverse=True),rest,q,keep_order=True,packed_filler=lambda demand,tracks:pack(q,h,hit,demand,tracks,stat))
                assert area==(sum(gg)**2-sum(s*s for s in gg))//2
                stat['espacios']+=1;stat['casillas']+=area
    print(dict(stat))
if __name__=='__main__':main()
