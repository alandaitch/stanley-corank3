"""Verifica el orden común de anclas mediante caminos en el retículo de subconjuntos."""
from itertools import combinations, permutations
from functools import cache

def factible(blocks,heaviest):
    for steps in permutations(range(4)):
        arr=[]
        for i,p in enumerate(steps):
            active=sum(1<<q for q in steps[i+1:])
            arr.append([next((line&active for line in block if line>>p&1),0) for block in blocks])
        @cache
        def sigue(selected):
            for i in range(1,4):
                low=sum(e for b,e in enumerate(arr[i-1]) if selected>>b&1)
                up=sum(e for b,e in enumerate(arr[i]) if selected>>b&1)
                for a in heaviest:
                    d=(low&a).bit_count()-(up&a).bit_count()
                    if not 0<=d<=bool(a>>steps[i]&1):return False
            if selected+1==1<<len(blocks):return True
            return any(sigue(selected|1<<j) for j in range(len(blocks)) if not selected>>j&1)
        if sigue(0):return True
    return False

def main():
    for mask in range(8):
        blocks=[]
        for j,other in enumerate((1,2,3)):
            left=1|1<<other;right=15^left
            if mask>>j&1:blocks.append((left,right))
            else:blocks.extend([(left,),(right,)])
        yes=0
        for p in permutations(range(4)):
            prefix=[sum(1<<a for a in p[:k]) for k in range(1,5)]
            yes+=factible(blocks,prefix)
        assert yes==(0 if mask==7 else 24)
        print('opuestas unidas',mask,'órdenes admitidos',yes)
    bins=[(7,),(9,),(10,),(12,)]
    bad=[]
    for p in permutations(range(4)):
        if not factible(bins,[sum(1<<a for a in p[:k]) for k in range(1,5)]):
            bad.append(p)
    assert len(bad)==6 and all(p[0]==3 for p in bad)
    print('triple exterior, órdenes parciales sin cadena',len(bad),'todos con punto exterior mayor')

if __name__=='__main__':main()
