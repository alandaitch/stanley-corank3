"""Cotas de gasto para una historia hipotética larga de D′."""
def vida(k,K,J,U,lo,hi,verbose=False):
    paid=0
    used=0
    for r in range(1,U+1):
        future=2*(U-r+1)
        # Cada nivel i activo condiciona su pago y las reservas anteriores.
        def offer(i):
            return max(1,min(k,max(future-i,k+K-1-used-J)))
        qmax=0
        for i in range(1,J+1):
            if paid-(i-1)*(r-1)+offer(i)<=hi[i-1]:
                qmax=i
            else:
                break
        if not qmax:return False
        max_prior_pay=min((r-1)*k,hi[0])
        # Si el nivel i debe seguir pagando aun con todas las ofertas máximas, q alcanza i.
        qmin=max([1]+[i for i in range(1,J+1) if lo[i-1]>=max_prior_pay+k])
        cur_free=max(future,k+K-1-used-J+qmin)
        low1=max(1,min(k,cur_free-1))
        if paid+low1>hi[0]:return False
        paid+=low1;used+=qmax+1
        if verbose:print(r,qmin,qmax,low1,paid,used)
    return True

if __name__=='__main__':
    k,K,J=116,14,12
    lo=[1260,1076,949,827,703,580,457,334,210,88,2,1]
    hi=[1292,1156,1021,890,758,630,511,394,278,163,50,25]
    for t in range(22,32):print(t,vida(k,K,J,t,lo,hi,verbose=t==30))

def ida_y_vuelta(k,K,J,U,lo,hi,verbose=False):
    from itertools import accumulate
    n=k+K-1
    reglo=0;paid_hi=[0]*J;qlo=[];hi_rows=[]
    for r in range(U):
        high=[max(1,min(k,n-reglo-i)) for i in range(1,J+1)]
        paid_hi=[a+b for a,b in zip(paid_hi,high)]
        minq=1
        for i in range(J):
            if paid_hi[i]<=lo[i]:minq=i+1
            else:break
        if minq>1 and r and minq>qlo[-1]:raise AssertionError
        qlo.append(minq);reglo+=minq+1;hi_rows.append(high)
    if reglo>n:return False
    future=list(reversed(list(accumulate(q+1 for q in reversed(qlo)))))
    reghi=0;paid1=0;paid_lo=[0]*J
    for r,minq in enumerate(qlo):
        lim=1
        for i in range(1,J+1):
            p=max(minq,i)
            free=max(future[r],n-reghi-J+p)
            lowoffer=max(1,min(k,free-i))
            if paid_lo[i-1]+lowoffer<=hi[i-1]:lim=i
            else:
                if i<=minq:return False
                break
        # Si el nivel subsiste, todos los previos fueron regulares en él.
        for i in range(1,J+1):
            p=max(minq,i)
            free=max(future[r],n-reghi-J+p)
            paid_lo[i-1]+=max(1,min(k,free-i))
        reghi+=lim+1
        if verbose:print('fase',r+1,minq,lim,paid_lo[0],future[r])
    return True
if __name__=='__main__':
    for t in range(22,35):print('afinado',t,ida_y_vuelta(k,K,J,t,lo,hi,verbose=t==32))

def cronologia_dp(k,K,J,U,lo,hi,first_q,verbose=False):
    """Cada estado guarda el menor pago posible del primer nivel para esa historia resumida."""
    from itertools import accumulate
    if not U:return True
    n=k+K-1;reg=0;paid_hi=[0]*J;mandatory=[]
    for r in range(U):
        paid_hi=[v+max(1,min(k,n-reg-i)) for i,v in enumerate(paid_hi,1)]
        height=1
        for i in range(J):
            if paid_hi[i]<=lo[i]:height=i+1
            else:break
        if not r:height=first_q
        mandatory.append(height);reg+=height+1
    future=list(reversed(list(accumulate(q+1 for q in reversed(mandatory)))))+[0]
    states={(first_q+1,first_q):k}
    for r in range(2,U+1):
        new={}
        for (spent,last),lowpaid in states.items():
            for q in range(mandatory[r-1],last+1):
                # Las reservas iniciales siempre se materializan cuando first_q>0.
                if spent+q+1+future[r]+J-first_q>n:continue
                free=max(n-spent-(J-q), q+1+future[r])
                offer=max(1,min(k,free-1));pay=lowpaid+offer
                if q<J:pay=max(pay,lo[q])
                if any(pay>hi[i]+i*(r-1) for i in range(q)):continue
                state=(spent+q+1,q)
                new[state]=min(new.get(state,pay),pay)
        if verbose:print('dp',r,'estados',len(new),'pago', min(new.values(),default=None))
        if not new:return False
        states=new
    return bool(states)
