from random import Random
from collections import Counter
from franjas_de_anchos_variables import actual_space
from techos_de_franjas import quo, roof

def check(q,ubs):
  g=[q-(e is not None) for e in ubs]
  ls=[]
  for x in range(q):
    for y in range(q):
      orig=[x^quo(y,j,q) for j in range(q)]+[y]
      line=[(i,t-int(ubs[i] is not None and t>ubs[i])) for i,t in enumerate(orig) if t!=ubs[i]]
      if len(line)>=3:ls.append(line)
  ls=actual_space(g,ls)
  if max(map(len,ls))<=q:
    # width reduced; try alternative dyadic d next anyway
    pass
  return [((mode,rev),roof(g,ls,q,mode,rev)[0] is not None) for mode in (False,True) for rev in (False,True)]

def main():
  rng=Random(995)
  for q in (4,8,16):
    for n in range(1,q+2):
      stats=Counter()
      first=None
      for t in range(40 if q<16 else 8):
        pts=[rng.randrange(q) if j<n else None for j in range(q+1)]
        rng.shuffle(pts)
        st=check(q,pts)
        stats['positivo']+=any(b for mode,b in st)
        if not any(b for mode,b in st) and first is None:first=pts
      print(q,n,dict(stats),'primer fallo',first,flush=True)
if __name__=='__main__':main()
