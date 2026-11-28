"""Busca plantillas sobre cinco clases especiales. Los números representan rangos de pesos."""
import json
from pathlib import Path
from collections import Counter
from itertools import combinations, permutations
from functools import cache

def key(*symbols):
    return tuple(sorted(symbols))

@cache
def words(b):
    E=set(range(6))-{b}
    wlist=[]
    for e in permutations(sorted(E)):
        for flags in range(16):
            w=[b,b]
            for j,v in enumerate(e):
                w.append(v)
                if j<4 and flags>>j&1:
                    w.append(b)
            w.extend([b,b])
            if any(w[i+1]<b and (w[i]>b or w[i-1]!=b) for i in range(2,len(w)-2) if w[i]!=b):
                continue
            items={}
            for i in range(len(w)-2):
                for j in range(i+2,len(w)):
                    mid=min(w[i+1],w[j-1])
                    if len({w[i],mid,w[j]})<3:continue
                    t=key(w[i],mid,w[j])
                    guards=set()
                    if j==i+2:guards.add((-1,-1))
                    else:
                        if w[i+1]==mid:guards.add((i+1,j))
                        if w[j-1]==mid:guards.add((i,j-1))
                    items.setdefault(t,[]).append(((i,j),guards))
            wlist.append((w,items))
    wlist.sort(key=lambda x:-len(x[1]))
    return wlist

def place(rows,sel,chosen):
    if not rows:return chosen
    for mark,guards in rows[0][1]:
        if mark in sel:continue
        nxt=sel|{mark}
        if guards<=nxt or any(g<=nxt for _,_,g in chosen):continue
        ret=place(rows[1:],nxt,chosen+[(rows[0][0],mark,guards)])
        if ret is not None:return ret

def find(b,tri,others=None):
    E=set(range(6))-{b};edges=set(combinations(sorted(E),2))
    for t in tri:edges-=set(combinations(t,2))
    required=set(tri)|{key(b,*pair) for pair in (edges if others is None else others)}
    for w,items in words(b):
        if required<=items.keys():
            rows=sorted(((t,items[t]) for t in required),key=lambda a:(len(a[1]),a[0]))
            marks=place(rows,set(),[])
            if marks is not None:return w,marks

def interior(b,tri,others=None):
    E=set(range(6))-{b};edges=set(combinations(sorted(E),2))
    for t in tri:edges-=set(combinations(t,2))
    required=set(tri)|{key(b,*pair) for pair in (edges if others is None else others)}
    for e in permutations(sorted(E)):
        for gap in range(1,5):
            for flags in range(16):
                w=[b,b]
                for j,v in enumerate(e):
                    w.append(v)
                    if j==gap-1:
                        cut=len(w);w.extend([b,b,b,b]);end=len(w)
                    elif j<4 and flags>>j&1:w.append(b)
                w.extend([b,b])
                allowed=True
                for i,v in enumerate(w):
                    if v==b:continue
                    sign=1 if i<cut else -1
                    if w[i+sign]<b and (v>b or not 0<=i-sign<len(w) or w[i-sign]!=b):allowed=False
                if not allowed:continue
                items={}
                for i in range(len(w)-2):
                    for j in range(i+2,len(w)):
                        if cut<=i<end or cut<=j<end:continue
                        mid=min(w[i+1],w[j-1]);t=key(w[i],mid,w[j])
                        if t not in required:continue
                        gs=set()
                        if j==i+2:gs.add((-1,-1))
                        else:
                            if w[i+1]==mid:gs.add((i+1,j))
                            if w[j-1]==mid:gs.add((i,j-1))
                        items.setdefault(t,[]).append(((i,j),gs))
                if required<=items.keys():
                    rows=sorted(((t,items[t]) for t in required),key=lambda a:(len(a[1]),a[0]))
                    marks=place(rows,set(),[])
                    if marks is not None:return w,marks,cut,end

def cases():
    for b in range(6):
        E=sorted(set(range(6))-{b});alltr=list(combinations(E,3))
        for t in alltr:yield b,(t,)
        for t,u in combinations(alltr,2):
            if len(set(t)&set(u))==1:yield b,(t,u)

def main():
    stats=Counter();records=[];gmax=0;internal=0
    for b,tri in cases():
        ans=find(b,tri)
        if ans is not None:
            w,marks=ans;cut=len(w)
        else:
            w,marks,start,end=interior(b,tri);cut=(start+end)//2;internal+=1
        stats[len(tri)]+=1;gmax=max(gmax,w.count(b))
        records.append(dict(b=b,triples=tri,palabra=w,insercion=cut,
                            sitios=[(t,*mark) for t,mark,_ in marks]))
    cert=Path(__file__).with_name('cinco_reservorio.json')
    if '--generar' in __import__('sys').argv:cert.write_text(json.dumps(records,separators=(',',':'))+'\n')
    else:assert json.loads(cert.read_text())==json.loads(json.dumps(records))
    print(dict(stats),'maximo de fondos fijos',gmax,'reservorios interiores',internal)
if __name__=='__main__':main()
