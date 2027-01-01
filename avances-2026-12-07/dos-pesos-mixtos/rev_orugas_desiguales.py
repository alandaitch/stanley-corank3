"""Revisión matemática independiente. Codex (OpenAI). Ningún humano revisó este texto."""
from functools import lru_cache
from itertools import product

@lru_cache(None)
def bits(w, opened):
    ans = {(0, 0)}
    m = b = 0
    for t in w:
        if opened and t in "LS":
            ans.add((m+1, b+int(t == "L")))
        m += 1 + int(t in "XSL")
        b += (t in "BX") + 2 * (t == "L")
        ans.add((m, b))
    return frozenset(ans)

def check(n, color):
    M = 2*n
    words = {}
    counter = 0
    def add(k, j, w, lower=False):
        m,b = max(bits(w, False))
        assert (b,m-b,w.count("X")) == (M+2*(color=="B")-lower,M+2*(color=="C"),j)
        if lower and "C" in w and j:
            assert "CX" in w or "XC" in w
        words.setdefault(k,[]).append((j,w))
    for j in range(M+1):
        odd=j%2
        u=n-1-j//2
        v=n-(j+1)//2
        x="X"*j
        r="SL"*u+("C" if odd else "SB")+x
        a="C"+x+("B" if odd else "CL")+"SL"*u
        if not odd:
            add("N", j, x+"SL"*v+("S" if color=="C" else "L"))
        if color=="B":
            if j<M:
                add("P", j, r+"L", True)
                add("A", j, a+"L")
            add("D", j, x+("C"+"LS"*v+"LB" if odd else "B"+"SL"*v+"B"))
            continue
        add("R", j, "SL"*v+("SB" if odd else "C")+x+"C")
        w="C"+x+("BS" if odd else "C")+"LS"*v
        add("A", j, w)
        if j<M:
            add("P",j,r+"S",True)
            add("D",j,r+"SB")
            add("H",j,"C"+x+("SL"*u+"SB" if odd else "C"+"LS"*u+"BSB"))
            if j<M-1:
                add("E",j,w[:-2]+"SL")
            else:
                add("F",j,"C"+x+"SB")
        else:
            add("Z",j,"CC"+x)
    def test(left,right,s):
        nonlocal counter
        for i,k in product(left,right):
            for (j,w),(h,y) in product(words[i],words[k]):
                if i==k=="N" and j>h:
                    continue
                v=bits(y,False)
                for m,b in bits(w,True):
                    assert any((m+dm,b+db) in v for dm,db in product((0,s),repeat=2)), (w,y,m,b,s)
                counter+=1
    test("PN","N",1)
    if color=="B":
        test("P","AD",1)
        test("AND","D",1)
        test("AND","A",-1)
        test("A","A",1)
        test("D","D",-1)
    else:
        test("P","DR",1)
        test("N","DR",-1)
        test("DR","R",1)
        test("R","D",-1)
        test("DEFH","D",1)
        test("RA","AH",-1)
        test("D","ZEF",-1)
        test("Z","AH",1)
        test("EF","E",-1)
        test("EF","F",1)
    return counter

for color in "CB":
    print(color, sum(check(n,color) for n in range(1,11)), "ventanas con 1 <= n <= 10")
