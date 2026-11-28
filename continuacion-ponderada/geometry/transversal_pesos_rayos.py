"""Ensayo de masas distintas por rayo. Compara todas las distancias con las líneas reales."""
from collections import Counter
from itertools import accumulate,product
from columnas_transversales import matrix

def delta(y,p):
    return p-1-y%p

def test(q,h,b,extra,stats):
    A=matrix(h-1,q);row=[j for j,qty in enumerate(A[-1],1) for _ in range(qty)]
    assert h-1 in row
    P=h*b;prev=[];hist=Counter();ws=[b]*h
    def scan(width,height,mark):
        nonlocal prev
        for x in reversed(range(width)):
            now=[0]*height
            for y in reversed(range(height)):
                if not mark(x,y):
                    east=prev[y] if y<len(prev) else 10**9
                    north=now[y+1] if y+1<height else 10**9
                    now[y]=min(east,north)+1
                hist[now[y]]+=1
            prev=now
    for t,vec in enumerate(A,1):
        vals=sorted([j for j,m in enumerate(vec,1) for _ in range(m)],reverse=True)
        ends={c*b-1 for c in accumulate(vals)}
        scan(q*b,t*q*b,lambda x,y:x in ends and y%b==b-1)
    previous_period=None
    for w in extra:
        if previous_period is not None:
            assert all(delta(y,P)<=ws[-1]+delta(y,previous_period) for y in range(q*previous_period))
        else:assert all(delta(y,P)<=(h-1)*b+delta(y,b) for y in range(q*(h-1)*b))
        scan(q*w,q*P,lambda x,y:x%w==w-1 and y%P==P-1)
        previous_period=P;P+=w;ws.append(w)
    # Verifica incidencias auténticas, incluidos pares de rayos con pendientes proyectivas.
    s=len(ws);assert s<=q+1
    for i in range(s):
        for j in range(i):
            pairs={((x*i+y)%q if i<q else x,(x*j+y)%q if j<q else x) for x,y in product(range(q),repeat=2)}
            assert len(pairs)==q*q
    target=Counter();prior=0
    for x in ws:
        z=Counter(i+j for i in range(x) for j in range(prior))
        target.update({k:q*q*m for k,m in z.items()});prior+=x
    assert hist==target
    stats.update(geometrias=1,muchas_masas=len(set(ws))>2,celdas=sum(hist.values()))
def main():
    st=Counter()
    for q,h in ((5,2),(5,3),(7,3),(7,4),(11,3)):
        for b in (1,2):
            for c in (1,3,5,9):test(q,h,b,[c],st)
            for c in (h*b,2*h*b):test(q,h,b,[c,7],st)
            if h+3<=q+1:test(q,h,b,[h*b,2*h*b,5],st)
    print(dict(st))
if __name__=='__main__':main()
