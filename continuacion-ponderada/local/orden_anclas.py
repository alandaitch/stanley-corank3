from itertools import combinations,permutations
E=tuple(combinations(range(4),2))
def solve(blocks,h=tuple(range(4))):
    # Each edge must appear in a block.
    loc={e:i for i,v in enumerate(blocks) for e in v}
    def ok(o,c):
        before=None
        for r,i in enumerate(c):
            now=[set() for _ in blocks]
            for j in c[r+1:]:
                now[loc[tuple(sorted((i,j)))]].add(j)
            tape=[]; a=set()
            for ix in o[:-1]:
                a=a|now[ix]; tape.append(a)
            if before is not None:
                for p,q in zip(before,tape):
                    d=0
                    for j in h:
                        d+=(j in p)-(j in q)
                        if d<0 or d>int(h.index(j)>=h.index(i)):return False
            before=tape
        return True
    for c in permutations(range(4)):
        for o in permutations(range(len(blocks))):
            if ok(o,c):return o,c
    return None
if __name__=='__main__':
    for mask in range(8):
        blocks=[]; seen=set(); i=0
        for e in E:
            if e in seen:continue
            f=tuple(x for x in range(4) if x not in e)
            blocks.extend([(e,f)] if mask>>i&1 else [(e,),(f,)])
            i+=1;seen|={e,f}
        print('patron', mask, 'soluciones',sum(solve(blocks,h)!=None for h in permutations(range(4))), 'ordenes de 24',flush=True)
