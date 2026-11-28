"""Reducción finita provisional al colapsar un arco impar ya elegido."""
from itertools import permutations
from collections import Counter

def le(a,b,w):
    return all(sum(w[x]>=v for x in a)<=sum(w[x]>=v for x in b) for v in w.values())

def check(p,q,l):
    # Unidad K entre dos fragmentos del arco largo N--M; el arco corto tiene q bajos.
    # K formal de masa cero. Cada punto de K ya ocurrió en tau.
    ring=['N',*range(l),'K',*range(l,p),'M',*range(p,p+q)]
    masks=list(range(p+q));groups=[]
    for j in range(2):
        es=[{ring[k],ring[(k+1)%len(ring)]} for k in range(j,len(ring),2)]
        start=next(s for s in es if 'K'in s)-{'K'}
        rem=[s for s in es if 'K'not in s]
        gs=[]
        for order in permutations(rem):
           queue=[set(start)]
           for e in order[:-1]:queue.append(queue[-1]|e)
           gs.append(queue)
        groups.append(gs)
    failed=[]
    for wo in permutations(masks):
        w=dict(zip(wo,range(1,len(wo)+1)));w.update(N=len(wo)+1,M=len(wo)+2)
        # Simbolizamos los dos márgenes y enumeramos las dos listas de cortes por separado.
        tests=[]
        for j in range(2):
          by=[]
          for g in ('N','M'):
            cand=[]
            for ss in groups[j]:
                ok=[]
                for u in masks:
                    if le({u},ss[0],w) and le(ss[0],{g},w):ok.append(u)
                if ok:cand.append((ss,set(ok)))
            by.append(cand)
          tests.append(by)
        def solve(pref=[],used=frozenset(),choices=None):
           if choices is None:
              return any(solve(choices=(tests[0][j],tests[1][1-j])) for j in range(2))
           if not choices[0] or not choices[1]:return False
           if len(used)==len(masks):return True
           s=len(pref);ids=range(len(masks))
           for a in ids:
            if a in used:continue
            nxt=used|{a};new=[]
            for c,cans in enumerate(choices):
             side_choices=[]
             for seq,opts in cans:
                level=(s+1)//2
                if s%2==0:
                    if le(nxt,seq[level],w):side_choices.append((seq,opts))
                else:
                    # El margen se obtiene de la llamada exterior, no de las opciones restantes.
                    if le(seq[level],nxt|{margin[c]},w):side_choices.append((seq,opts))
             new.append(side_choices)
            if solve(pref+[a],nxt,new):return True
           return False
        worked=False
        for margin in [('N','M'),('M','N')]:
          choices=[]
          for c,g in enumerate(margin):choices.append(tests[c][int(g=='M')])
          if solve(choices=choices):worked=True;break
        if not worked:failed.append(wo)
    print('p,q,l',p,q,l,'pendientes',len(failed),failed[:2],flush=True)
    return failed

if __name__=='__main__':
 for l in range(4):check(3,2,l)
