"""Ronda 9: control independiente de las tres configuraciones de m = 13.

Lo escribió un revisor (modelo de lenguaje). No usa código del repo: lee las listas con ast.
Controla el espacio lineal, los tipos de recta, el vector, Q pavimento y T sin tres alineados.

Uso: python3 revision_induccion/ronda9_realizables.py
"""
import ast, itertools, collections, os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos', 'realizables_m13.py')).read()
tree=ast.parse(src); L={}
for nd in tree.body:
    if isinstance(nd,ast.Assign) and isinstance(nd.targets[0],ast.Name):
        try: L[nd.targets[0].id]=ast.literal_eval(nd.value)
        except Exception: pass
claims={'A13':(12,13,9,32,0,0),'B13':(14,13,10,38,0,0),'C13':(16,13,12,43,0,0)}
for k in claims:
    mix=L['MIXTAS_'+k]; cl=claims[k]; n=cl[0]; m=13
    print('=====',k,'lines listed',len(mix))
    lines=[frozenset([('q',i) for i in qp]+[('t',j) for j in tp]) for qp,tp in mix]
    bad=[]
    for (a,la),(b,lb) in itertools.combinations(enumerate(lines),2):
        if len(la&lb)>1: bad.append((mix[a],mix[b]))
    small=[(i,l) for i,l in enumerate(lines) if len(l)<2]
    dup=len(set(lines))!=len(lines)
    # coverage
    cov=collections.Counter()
    for l in lines:
        for p in itertools.combinations(sorted(l),2): cov[p]+=1
    pts=[('q',i) for i in range(n)]+[('t',j) for j in range(m)]
    allp=list(itertools.combinations(sorted(pts),2))
    over=[p for p,c in cov.items() if c>1]
    twos=[p for p in allp if cov[p]==0]
    full=lines+[frozenset(p) for p in twos]
    ok=collections.Counter()
    for p in allp:
        ok[sum(1 for l in full if set(p)<=l)]+=1
    ptsused=set().union(*lines)
    print('1 pairwise<=1:',not bad,'bad',bad,'dups',dup,'small',small,'pairs-cover-counts',dict(ok),'pts outside',[p for p in ptsused if p not in set(pts)])
    types=collections.Counter((sum(1 for p in l if p[0]=='q'),sum(1 for p in l if p[0]=='t')) for l in full)
    print('2 types',dict(sorted(types.items())))
    allowed={(3,1),(2,2),(2,1),(1,2)}
    mixed3=[l for l in full if len(l)>=3 and any(p[0]=='q' for p in l) and any(p[0]=='t' for p in l)]
    mt=collections.Counter((sum(1 for p in l if p[0]=='q'),sum(1 for p in l if p[0]=='t')) for l in mixed3)
    print('  mixed>=3 types',dict(mt),'ok',set(mt)<=allowed)
    vec=(n,13,types[(3,1)],types[(2,2)],types[(2,1)],types[(1,2)])
    print('3 vec',vec,'claim',cl,vec==cl)
    mq=max(sum(1 for p in l if p[0]=='q') for l in full)
    print('4 max Q per line',mq,mq<=3)
    mtt=max(sum(1 for p in l if p[0]=='t') for l in full)
    print('5 max T per line',mtt,mtt<=2)
    load=3*vec[2]+4*vec[3]+2*vec[4]+2*vec[5]
    qt2=sum(1 for l in full if len(l)==2 and {p[0] for p in l}=={'q','t'})
    print('6 load',load,'n*m',n*m,'qt pairs on 2-pt lines',qt2,'check n*m-load',n*m-load)
    qi={i for l in lines for (a,i) in l if a=='q'}; tj={i for l in lines for (a,i) in l if a=='t'}
    print('7 Q used',sorted(qi)==list(range(n)),'missing',set(range(n))-qi,'T within',all(0<=j<=12 for j in tj),'T used',len(tj))
