"""Auditoría independiente de las tablas de Dos sobre dos. Codex (OpenAI).
19 de diciembre de 2026. Ningún humano revisó este texto.
El único dato de entrada es DOS_SOBRE_DOS.md.
"""
from collections import Counter
from pathlib import Path
import re

note=Path(__file__).with_name("DOS_SOBRE_DOS.md").read_text(encoding="utf-8")
stats=Counter()
cells={}
def check(ok,*details):
    if not ok:
        raise ValueError(details)

def read():
    for row in note.splitlines():
        if not row.startswith("| "): continue
        fields=[x.strip() for x in row.split("|")[1:-1]]
        if len(fields)!=5: continue
        tag=fields[0]
        if not re.fullmatch(r"[0-9]{3}|-?[0-9],[0-9]",tag): continue
        for j, x in enumerate(fields[1:]):
            key=(tag,j//2,j%2)
            check(key not in cells,key)
            cells[key]=x
    first={''.join(map(str,q)) for q in [(0,s,t) for s in [1,2] for t in range(4)]+[(1,s,0) for s in range(1,4)]+[(2,1,0)]}
    second={str(p)+","+str(k) for p in range(-1,4) for k in ([1,2] if p<=0 else [0,1])}
    check(cells.keys()=={(key,i,j) for key in first|second for i in range(2) for j in range(2)},"cobertura")

def explode(w):return w.replace("L","BB").replace("S","CC")
# Medimos los cortes en (número de B, número de letras). Los dos
# componentes son las evaluaciones de la forma lineal en (1,0) y (1,1).
def corners(w,open_,origin=(0,0)):
    x,y=origin
    out=[(x,y)]
    for h in (explode(w) if open_ else w):
        old={"B":"B","C":"C","X":"BC","S":"CC","L":"BB"}[h]
        x+=old.count("B")
        y+=len(old)
        out.append((x,y))
    return out
def local(parts,orig,stage):
    start=orig
    for i in (0,1):
        c=corners(parts[i],True,start[i])
        d=corners(parts[i+1],False,start[i+1])
        for x,y in c:
            check(any(x<=s<=x+1 and y<=t<=y+1 for s,t in d),active,stage,i,parts,(x,y),d)
            stats[stage]+=1
    return [corners(w,True,o)[-1] for w,o in zip(parts,orig)]
def base(k,s,t):return max(1+k,s,t-1), max(k,s,t)
def full(words,k,s,t,d,e):
    b,c=base(k,s,t)
    b+=d
    c+=e
    for i,w in enumerate(words):
        p=(k,s,t)[i]
        remB=b+i-1-p
        remC=c-p
        check(w.count("X")==p,active,w,p)
        check(w.count("S")==remC//2 and w.count("C")==remC%2,active,w,remC)
        check(w.count("L")==remB//2 and w.count("B")==remB%2,active,w,remB)
    r=explode(words[0])
    odds=[m.span() for m in re.finditer("C+",r) if len(m[0])%2]
    if odds:
        (lo,hi),=odds
        check((k==0 and lo==0) or (k>0 and (r[lo-1:lo]=="X" or r[hi:hi+1]=="X")),active,r)
        stats["suelta"]+=1
    stats["inventarios"]+=1

read()
orig=[(0,0)]*3
for active,cell in sorted(cells.items()):
    tag,d,e=active
    if "," not in tag:
        k,s,t=map(int,tag)
        w=cell.split("/")
        check(len(w)==3,active)
        local(w,orig,"primera")
        full(w,k,s,t,d,e)
        stats["casillas1"]+=1
    else:
        rho,k0=map(int,tag.split(","))
        raw,order=cell.split()
        before,after=zip(*(w.split("·") for w in raw.split("/")))
        check(len(before)==3 and order in {"L","S"},active)
        middle=["XX",{"L":"LS","S":"SL"}[order],"XX"]
        nodes=local(before,orig,"prefijos")
        nextnodes=local(middle,nodes,"ciclos")
        check(all((i+2,j+4)==r for (i,j),r in zip(nodes,nextnodes)),active,"desplazamiento")
        local(after,nodes,"sufijos")
        for u in (0,1):
            k=k0+2*u
            full([a+w*u+b for a,w,b in zip(before,middle,after)],k,0,k+rho,d,e)
        stats["casillas2"]+=1
for side,patterns in enumerate([["XX/XX/LS","XX/LS/LS","X/X/X"],["LS/XX/XX","LS/XX/SL","LS/LS/XX","L/L/L","S/S/S"]]):
    for active in patterns:
        loc=[(0,0),(side,side),(2*side,2*side)]
        local(active.split("/"),loc,"extensiones")
        stats["patrones"]+=1

# Recorremos las reducciones en una caja de tamaños moderados, incluso
# cuando sobran letras que permiten un paso adicional.
for K in range(13):
    for S in range(13):
        for T in range(13):
            B,C=base(K,S,T)
            for db in range(4):
                for dc in range(4):
                    common=min(K,S,T)
                    b,c=B+db-common,C+dc-common
                    k,s,t=K-common,S-common,T-common
                    while s and max(k,s,t)>=2:
                        i,j,l=(max(0,x-2) if x>=2 else x for x in [k,s,t])
                        h,z=base(i,j,l)
                        if b-2<h or c-2<z:break
                        k,s,t,b,c=i,j,l,b-2,c-2
                    if s:
                        key=f"{k}{s}{t}"
                    else:
                        if k-t>=2:
                            v=(k-t)//2*2
                            b,c,k=b-v,c-v,k-v
                        elif t-k>=4:
                            v=(t-k-2)//2*2
                            b,c,t=b-v,c-v,t-v
                        if k==t==0:
                            check(b>=1 and c>=0,b,c)
                            stats["terminación pura"]+=1
                            continue
                        rho=t-k
                        k0=(1 if k%2 else 2) if rho<=0 else k%2
                        check(k0<=k,k,k0)
                        key=f"{rho},{k0}"
                    h,z=base(k,s,t)
                    check(b>=h and c>=z and (key,(b-h)%2,(c-z)%2) in cells,K,S,T,db,dc,key)
                    stats["terminación tabla"]+=1
print("Control independiente por inventarios, ventanas afines y reducciones")
for name,count in sorted(stats.items()):print(name,count)
print("Sin fallos")

# Ensayo de bajada con un representante por reducción escogiendo los
# residuos mínimos, incluso cuando con más sobrantes podría reducirse más.
def make(b,c,k,s,t):
    pre=[""]*3
    post=[""]*3
    inc=min(k,s,t)
    if inc:
        return ["X"*inc+w for w in make(b-inc,c-inc,k-inc,s-inc,t-inc)]
    cut=None
    if s and max(k,s,t)>=2:
        i,j,h=[x-2 if x>=2 else x for x in (k,s,t)]
        z,r=base(i,j,h)
        if b>=z+2 and c>=r+2:
            if k>=2:
                pre=["XX","XX" if s>=2 else "LS","LS"]
            else:
                post=["LS","XX" if s>=2 else "LS","XX" if t>=2 else "SL"]
            cut=make(b-2,c-2,i,j,h)
    elif s==0:
        if k-t>=2:
            pre=["XX","LS","LS"]
            cut=make(b-2,c-2,k-2,s,t)
        elif t-k>=4:
            post=["LS","LS","XX"]
            cut=make(b-2,c-2,k,s,t-2)
    if cut is not None:
        return [x+y+z for x,y,z in zip(pre,cut,post)]
    if k==s==t==0:
        return ["C"*(c%2)+"S"*(c//2)+"L"*(y//2)+"B"*(y%2) for y in (b-1,b,b+1)]
    b0,c0=base(k,s,t)
    d,e=b-b0,c-c0
    if not s:
        rho=t-k
        k0=(1 if k%2 else 2) if rho<=0 else k%2
        rep=(k-k0)//2
        triple,style=cells[(f"{rho},{k0}",d%2,e%2)].split()
        insert=["XX","LS" if style=="L" else "SL","XX"]
        ws=[w.replace("·",i*rep) for w,i in zip(triple.split("/"),insert)]
    else:
        ws=cells[(f"{k}{s}{t}",d%2,e%2)].split("/")
    return [x+"S"*(e//2)+"L"*(d//2) for x in ws]

count=walk=dec=0
from math import comb
for b in range(1,7):
    for c in range(1,7):
        for H in range(1+min(comb(b,2),c*(b//2),b*c//2)):
            k=min(j for j in range(min(c,b-1)+1) if b*j-comb(j+1,2)>=H)
            v=H-b*(k-1)+comb(k,2) if k else 0
            for s in range(min(b,c)+1):
                for t in range(min(b+1,c)+1):
                    active=(b,c,H,k,s,t)
                    words=make(b,c,k,s,t)
                    b0,c0=base(k,s,t)
                    full(words,k,s,t,b-b0,c-c0)
                    local(words,orig,"recursos")
                    r=words[0]
                    count+=1
                    Y=F=tot=0
                    for i in range(b-1,-1,-1):
                        h=min(i,k-1)+int(i>=b-v) if k else 0
                        check(r.count("X")==h,active,i,r)
                        check(r.count("L")==((i-h)//2) and r.count("S")==((c-h)//2),active,i,r)
                        check(r.count("B")==((i-h)%2) and r.count("C")==((c-h)%2),active,i,r)
                        Y+=r.count("S")
                        F+=r.count("L")
                        tot+=h
                        walk+=1
                        if i==0:break
                        nexth=min(i-1,k-1)+int(i-1>=b-v) if k else 0
                        if nexth==h:
                            before=explode(r)
                            nxt=r.replace("B","",1) if "B" in r else r.replace("L","B",1)
                            check(before.count("B")>0,active,i,r)
                        else:
                            dec+=1
                            raw=explode(r)
                            odds=[m.span() for m in re.finditer('C+',raw) if len(m[0])%2]
                            if odds:
                                [(left,right)]=odds
                                j=left-1 if left>0 and raw[left-1]=='X' else right
                                check(0<=j<len(raw) and raw[j]=="X",active,i,r,odds)
                            else:
                                j=raw.index("X")
                            raw=raw[:j]+"C"+raw[j+1:]
                            nxt=raw.replace("CC","S").replace("BB","L")
                        # Las X están cerradas en ambas. El criterio
                        # maestro cubre incluso cambios arbitrarios de puras.
                        local([nxt,r,r+"B"],orig,"recursos")
                        r=nxt
                    check(tot==H and Y>=min(b*(c//2),b*c//2-H) and F>=(comb(b,2)-H)//3,active,Y,F,tot)
print("Bajadas hasta b,c=6",count)
print("Filas de B",walk)
print("Liberaciones de C",dec)
print("Sin fallos en la bajada")
