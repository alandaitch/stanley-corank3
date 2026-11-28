"""Búsqueda directa por secuencias enteras y propagación de cortes."""
from itertools import permutations,product,accumulate
w=(6,2,1,1,5,2,1,2,5)
groups=((0,1,2),(3,4,5),(6,7,8))
trans=[(i,3+j,6+(i+j)%3) for i,j in product(range(3),repeat=2)]
def run():
    total=fits=0
    for g1,g2,g3 in permutations(groups):
        for first,last in product(permutations(g1),permutations(g2)):
            total+=1
            profiles={()}
            for h,v in enumerate(first+last):
                later=g2+g3 if h<3 else g3
                parts=[sum(w[pt] for pt in L if pt in later) for L in trans if v in L]
                cuts={tuple(accumulate(xs))[:-1] for xs in permutations(parts)}
                profiles={cs for cs in cuts if any(not prev or
                    all(any(x<=y<=x+w[v] for y in prev) for x in cs) for prev in profiles)}
            fits+=bool(profiles)
    print('secuencias completas:',total,'con perfil compatible:',fits)
    assert not fits
if __name__=='__main__':run()
