"""Verifica la alternativa combinatoria dentro de cada intervalo entre cortes."""
from pathlib import Path

def dom(x,y):
    a,r=divmod(x,16);b,s=divmod(y,16)
    return 2*(b.bit_count()-a.bit_count())+s>=r and all((a>>i).bit_count()<=(b>>i).bit_count() for i in range(9))

def check(path):
    old=();last=0;ans=0
    for q,ns in path:
        u=16*(1<<last)
        if ns:
            d=ns[-1]%16
            C=old[:-1]+tuple(range(old[-1],16*(old[-1]//16)+d)) if old else tuple(range(1,d))
            for c in C:
                if any(dom(c,z) and dom(z,c+u) for z in ns):continue
                assert dom(ns[0],c+u) and dom(c,ns[-1])
                for a,b in zip(ns,ns[1:]):
                    assert dom(c,a) or dom(b,c+u) or dom(b-a,u+1),(c,last,a,b)
                ans+=1
        old=ns;last=q
    return ans
def main():
    import sys
    p=Path(__file__).with_name(sys.argv[1])
    cnt=n=0
    for row in p.read_text().splitlines():
        if '/' not in row:continue
        parts=[list(map(int,s.split())) for s in row.split('/')]
        n+=1;cnt+=check([(q,tuple(ns)) for q,*ns in parts])
    print(n,'pilas completas;',cnt,'ventanas adaptativas verificadas sin solver.')
if __name__=='__main__':main()
