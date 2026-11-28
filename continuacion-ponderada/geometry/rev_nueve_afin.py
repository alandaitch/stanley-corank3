"""Genera todos los espacios por cubierta exacta de parejas y audita las costuras."""
from collections import Counter
from functools import cache
from gzip import open as zipped
from itertools import combinations
from pathlib import Path


def all_affines():
    edges=list(combinations(range(9),2));idx={edge:j for j,edge in enumerate(edges)}
    tris=[(sum(1<<p for p in tri),sum(1<<idx[e] for e in combinations(tri,2))) for tri in combinations(range(9),3)]
    fiber=[[z for z in tris if z[1]>>j&1] for j in range(36)]
    def cover(b,selected):
        if not b:yield tuple(sorted(selected));return
        i=(b&-b).bit_length()-1
        for t,e in fiber[i]:
            if b&e==e:yield from cover(b^e,selected+[t])
    return set(cover((1<<36)-1,[]))


@cache
def le(a,ra,b,rb):
    delta=[((b>>i)&1)-((a>>i)&1) for i in range(9)];d=sum(delta)
    if 2*d+rb-ra<0:return False
    for u in delta:
        if d<0:return False
        d-=u
    return True


def verify(rows,expect,scale,stats):
    seen=set()
    for row in rows:
        head,*steps=row.split(' / ');tri=tuple(map(int,head.split(' : ',1)[0].split()[1:]));assert tri in expect and tri not in seen;seen.add(tri)
        edges=set(combinations(range(9),2))
        for t in tri:edges.difference_update(combinations([j for j in range(9) if t>>j&1],2))
        pairs=sorted(edges);alive=0;prev=None;old=[]
        for step in steps:
            q,*raw=map(int,step.split());cuts=[v//scale for v in raw];assert all(v%scale==0 for v in raw)
            groups=[(a&alive) for a in tri if a>>q&1 and a&alive];other=alive-sum(groups)
            groups.extend(1<<i for i in range(9) if other>>i&1)
            assert sorted(groups)==sorted(v-u for u,v in zip([0]+cuts,cuts));assert not alive>>q&1
            for conf in range(1<<len(pairs)):
                active=[(u,v) for j,(u,v) in enumerate(pairs) if conf>>j&1]
                def bonus(mask,vertex):return sum(vertex in edge and bool(mask&(1<<(edge[0]+edge[1]-vertex))) for edge in active)
                inc=[bonus(mask,q) for mask in cuts]
                if prev is None:continue
                def chk(mask,add):
                    assert any(le(mask,add,d,v) and le(d,v,mask|1<<prev,add) for d,v in zip(cuts,inc))
                    stats['ventanas']+=1
                for mask in old[:-1]:chk(mask,bonus(mask,prev))
                last=old[-1] if old else 0;u=bonus(last,prev)
                for c in range(max(u,int(not last)),inc[-1] if inc else 0):chk(last,c);stats['costuras']+=1
            alive|=1<<q;prev=q;old=cuts
        assert alive==511;stats['firmas']+=1;stats['decoraciones']+=1<<len(pairs)
    assert seen==expect


def main():
    root=Path(__file__).resolve().parents[1]/'hall';full=all_affines();assert len(full)==840
    minus={tuple(x for x in s if x!=v) for s in full for v in s};assert len(minus)==10080
    stats=Counter()
    with (root/'nueve_afin_saturado.cert').open() as f:verify(f,full,16,stats)
    with zipped(root/'nueve_afin_menos_una.cert.gz','rt') as f:verify(f,minus,1,stats)
    print(dict(stats))
if __name__=='__main__':main()
