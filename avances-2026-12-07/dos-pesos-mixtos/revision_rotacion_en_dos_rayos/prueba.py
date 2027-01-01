"""Verificar los contactos finales de Rotación en dos rayos."""
from collections import Counter
from itertools import product,accumulate

hits=Counter()


def rectangle(d,t,b,v,f,g,full):
    # R contiene d dobles y t triples, S tiene b dobles y v triples.
    e=b-v
    D=d+b
    T=t+v
    units=[2]*(D-f-2*g)+[4]*g
    threes=[3]*(T-f)
    prefix=[]
    pattern=''
    case=''
    if not T:
        case='solo dobles'
        heights=[2]*b
    elif t>=d and v>=b:
        case='exceso de triples'
        prefix=[3]*(-e)
        threes=threes[-e:]
        heights=prefix+[3,2]*b
    elif t<=d and v<=b:
        case='exceso de dobles'
        u=e-e%2
        while sum(prefix)<2*u:
            prefix.append(units.pop())
        assert sum(prefix)==2*u
        heights=[2]*e+[3,2]*v
    else:
        assert t>d and b>v
        heights=[3,2]*v
        z=e
        if f<=v+1:
            case='corto'
            heights += [2]*e
        else:
            case='sin anticipo'
            if z%5==3:
                if units:
                    c=units.pop()
                    case='anticipo %d'%c
                    prefix=[c]
                    heights=[2]*(c//2)+heights
                    z-=c//2
                elif threes:
                    case='anticipo 3'
                    prefix=[threes.pop()]
                    heights=heights[:-1]
                    z+=1
                else:
                    assert f==D==T and d==v and b==t
                    case='rotación sobre treses'
                    d,t,b,v=b,v,d,t
                    heights=[3,2]*b
                    pattern='NPNN'*(z//5)+'NP'
            if not pattern:
                assert z%5!=3
                while 2*pattern.count('N')+6*pattern.count('P')+sum(heights)<=sum(prefix)+5*(f-2) and z>=5:
                    pattern+='NPN'
                    z-=5
                if z>=5:
                    pattern+='N'*z
                else:
                    pattern+='NP' if z==4 else 'N'*z
                # Si quedan menos de dos cincos, sustituir una rotación tardía.
                if pattern.endswith('NP') and z==4:
                    offset=sum(heights)+2*pattern[:-2].count('N')+6*pattern[:-2].count('P')
                    if offset>sum(prefix)+5*(f-2):
                        pattern=pattern[:-2]+'NNNN'

    cols=[3]*t+[2]*d
    vertical=prefix+[5]*f+units+threes
    blocks=[]
    for height in heights:
        blocks.append([[(width,height) for width in cols]])
    special=case=='rotación sobre treses'
    for c in pattern:
        if c=='N':
            blocks.append([[(width,3 if special else 2) for width in cols]])
        elif special:
            assert d>=3
            blocks.append([[(3,2),(3,2)]]*3)
        else:
            assert t>=2
            blocks.append([[(2,3)]*3]*2)
    h=0
    cuts=list(accumulate(vertical))
    target=[3]*v+[2]*b
    for block in blocks:
        for row in block:
            width,height=row[0]
            h+=height
            advance=next(c for c in cuts if c>=h)-h
            assert advance<=width,(d,t,b,v,f,g,case,pattern,h,width,advance)
    assert h==sum(target)
    hits[case]+=1
    if not full:
        return

    # Todas las celdas de la última columna exterior y el rectángulo final.
    markers=set()
    expected=Counter()
    def add(x,y,w,a):
        markers.add((x+w-1,y+a-1))
        expected.update(i+j for i in range(w) for j in range(a))
    y=0
    for a in vertical:
        add(0,y,3,a)
        y+=a
    y=0
    for block in blocks:
        if len(block)==1:
            x=3
            for w,a in block[0]:
                add(x,y,w,a)
                x+=w
            y+=a
        else:
            rotate=3 if special else 2
            for j,row in enumerate(block):
                x=3
                for w,a in row:
                    add(x,y+j*a,w,a)
                    x+=w
            outside=cols[:-3] if special else cols[2:]
            for w in outside:
                for j in range(6//rotate):
                    add(x,y+j*rotate,w,rotate)
                x+=w
            y+=6
        assert x==3+sum(cols)
    geometric=Counter()
    for w in cols:
        for a in target:
            geometric.update(i+j for i in range(w) for j in range(a))
    for a in vertical:
        geometric.update(i+j for i in range(3) for j in range(a))
    assert expected==geometric and y==sum(target)

    realized=Counter()
    covered=0
    for i in range(3+sum(cols)):
        for j in range(sum(vertical) if i<3 else y):
            realized[min(x+y0-i-j for x,y0 in markers if x>=i and y0>=j)]+=1
            covered+=1
    assert realized==geometric
    hits["tableros"]+=1
    hits["celdas"]+=covered


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    n=0
    for d,t,b,v in product(range(1,8),range(8),range(1,8),range(8)):
        if t<d and v>b:
            continue
        if not t and v:
            continue
        for f in range(min(d,v)+min(b,t)+1):
            for g in range((d+b-f)//2+1):
                example=(n%147==1 or t>d and b>v and f==d+b==t+v and (b-v)%5==3)
                rectangle(d,t,b,v,f,g,example)
                n+=1
    print("Perfiles comprobados",n)
    for k,v in sorted(hits.items()):
        print(k,v)


if __name__=='__main__':
    main()
