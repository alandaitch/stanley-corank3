"""Regiones exactas con cancelación de prefijos y signos conocidos.
Ningún humano revisó este código. Control: rapido.py --control CERT SEGUNDOS
Búsqueda: rapido.py TIPO CI SEGUNDOS CERT (mismo esquema con huecos.py).
"""
import functools,itertools,sys,signal,time,gzip,json,random
import huecos as H
C,CI,U=H.C,H.CI,H.U
z3=C.z3
original=CI.formula

@functools.lru_cache(maxsize=50000)
def leq(A,B):
    """a(A)<=a(B), con A y B disjuntos, R positivo y L no negativo."""
    if not A:return z3.BoolVal(True)
    if not B:
        if any(x.startswith('r') for x in A):return z3.BoolVal(False)
        return z3.And([z3.Real(x)==0 for x in A])
    return z3.Sum([z3.Real(x) for x in A])<=z3.Sum([z3.Real(x) for x in B])

def prefijos(fila):
    acc=frozenset();out=[]
    for cl in fila[:-1]:acc=acc|cl;out.append(acc)
    return out

@functools.lru_cache(maxsize=25000)
def local(fila,filan,q):
    A,B=prefijos(fila),prefijos(filan);conj=[]
    for lp in B:
        ops=[]
        for ll in A:
            # a(lp)<=a(ll)<=a(lp)+a(q). q no pertenece a la fila siguiente.
            p=ll-lp;m=lp-ll
            f=leq(tuple(sorted(m)),tuple(sorted(p)))
            if q in p:g=leq(tuple(sorted(p-{q})),tuple(sorted(m)))
            else:g=leq(tuple(sorted(p)),tuple(sorted(m|{q})))
            ops.append(z3.And(f,g))
        conj.append(z3.Or(ops))
    return z3.simplify(z3.And(conj))

def formula(g,c,V,a):
    if 'orden_completo' in c:
        n=len(c['orden']);orden=c['orden_completo'][:n]
        fc=U._filas_IR(U.etapas_IR(g,a,c['orden_completo'],H.regla(c)),{x:i for i,x in enumerate(c['omega'])})[:n]
    else:
        orden,filas=CI.etapas(g,c);fc=[[f] for f in filas]
        if c.get('opciones') is not None:
            fc=[[[frozenset(cl) for cl in fila] for fila in etapa] for etapa in c['opciones']]
        if c.get('variar_filas')=='adyacentes':fc=variantes(filas)
    # Hacia atrás: cada estado permite alguna fila de la próxima etapa.
    reach=[z3.BoolVal(True) for f in fc[-1]]
    for t in range(len(orden)-2,-1,-1):
        reach=[z3.Or([z3.And(local(tuple(f),tuple(fn),orden[t+1]),reach[j])
                         for j,fn in enumerate(fc[t+1])]) for f in fc[t]]
    return z3.simplify(z3.Or(reach))

def variantes(filas):
    out=[]
    for fila in filas:
        ops=[list(fila)]
        for i in range(len(fila)-1):
            ff=list(fila);ff[i],ff[i+1]=ff[i+1],ff[i];ops.append(ff)
        out.append(ops)
    return out

def control(cert,seg):
    d=json.load(gzip.open(cert,'rt'));g,_,_=U.geo(d['ci'],d['tipo']);V={p:z3.Real(p) for p in g.points}
    rng=random.Random(7);cs=d['construcciones'];indices=set(rng.sample(range(len(cs)),min(32,len(cs))))
    for fam in ('OM','LF','IR','P1','G1'):
        indices.update(i for i in range(max(0,len(cs)-20),len(cs)) if cs[i]['familia']==fam)
    t=time.process_time();cuenta=0
    for i in sorted(indices):
        if time.process_time()-t>seg:break
        c=C.medir.reconstruir(g,cs[i]);a=c['muestra']
        if c.get('opciones') is not None or c.get('variar_filas')=='adyacentes':
            ff=([[[frozenset(cl) for cl in fila] for fila in et] for et in c['opciones']]
                if c.get('opciones') is not None else variantes(c['filas']))
            reach=[z3.BoolVal(True) for _ in ff[0]]
            for t1 in range(1,len(c['orden'])):
                reach=[z3.Or([z3.And(reach[i],U._l4(ff[t1-1][i],fila,V[c['orden'][t1]],V))
                              for i in range(len(ff[t1-1]))]) for fila in ff[t1]]
            f1=z3.Or(reach)
        else:f1=original(g,c,V,a)
        f2=formula(g,c,V,a)
        s=z3.Solver();s.set(timeout=2000)
        s.add(*[V[p]>=1 if p in g.R else V[p]>=0 for p in g.points]);s.add(z3.Xor(f1,f2))
        rr=s.check();assert rr==z3.unsat,(i,str(rr))
        cuenta+=1
    print(json.dumps(dict(construcciones_comparadas=cuenta,xor='unsat',cpu=round(time.process_time()-t,3))),flush=True)

if __name__=='__main__':
    if sys.argv[1]=='--control':
        signal.alarm(int(float(sys.argv[3])*4+60));control(sys.argv[2],float(sys.argv[3]))
    else:
        CI.formula=formula
        tipo,ci,seg,out=sys.argv[1:5]
        def parar(*_):raise TimeoutError('tope de reloj')
        signal.signal(signal.SIGALRM,parar);signal.alarm(int(float(seg)*4+60))
        C.correr(tipo,int(ci),float(seg),out)
