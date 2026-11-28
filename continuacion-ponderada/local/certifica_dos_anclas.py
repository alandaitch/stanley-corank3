from dos_anclas_compartidas import blocks,core_case
from ctypes import CDLL,c_int,POINTER
from itertools import combinations
from functools import lru_cache
from pathlib import Path
from gzip import GzipFile
from collections import Counter
ROOT=Path(__file__).resolve().parent
so=CDLL(str(ROOT/'palabra_exacta.so'));so.word_certificate.argtypes=[c_int,c_int,POINTER(c_int),POINTER(c_int)]
def encoding(n,B):
    edges=list(combinations(range(n),2))
    return [tuple(edges.index(e) for e in b) for b in B]
@lru_cache(None)
def proof(n,B):
    edges=list(combinations(range(n),2));groups=list(B)+[(e,) for e in edges if not any(e in r for r in B)]
    how={e:i for i,g in enumerate(groups) for e in g}
    vec=(c_int*len(edges))(*[how[e] for e in edges]);out=(c_int*len(groups))()
    ok=so.word_certificate(n,len(edges),vec,out)
    if ok==1:return tuple(out)
    assert ok==0
def main():
    needed={};counts=Counter()
    for h in range(4,8):
        for a,b in combinations(blocks(h),2):
            if set(a)&set(b) or set(range(h))!={v for e in a+b for v in e}:continue
            for occ in range(1<<h):
                for f in range(h):
                    n,S=core_case(h,(a,b),occ,f);w=proof(n,S)
                    if w is not None:
                        needed[n,S]=w;break
                else:raise ValueError((h,a,b,occ))
                counts[h]+=1
    with GzipFile(ROOT/'cert_dos_anclas.txt.gz','wb',mtime=0) as out:
        for (n,S),w in sorted(needed.items()):
            a,b=encoding(n,S)
            out.write((' '.join(map(str,[n,*a,*b,*w]))+'\n').encode())
    print('Cobertura',sorted(counts.items()),'listas distintas',len(needed),'núcleo máximo',max(n for n,S in needed))
if __name__=='__main__':main()
