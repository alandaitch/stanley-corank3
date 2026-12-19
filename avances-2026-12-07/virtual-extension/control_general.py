"""Control independiente de los ideales de GENERAL.md, con Z3 para la tabla."""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
import signal
import sys

from control_indep import check_ideal, hilbert, original_lines

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "revision-gp"))
from control_livianos import build_ideal, unicolor


def choose_z(m, h_pairs, P):
    edges = [pair for pair in combinations(range(m), 2) if 1 not in pair and pair not in h_pairs]
    return next((part for part in combinations(edges, P)
                 if len({p for pair in part for p in pair}) == 2 * P), None)


def check_case(m, b, P, x, y, w, g, other):
    h_pairs = tuple((i, i+1) for i in range(1, 1 + 2*b, 2))
    z_pairs = choose_z(m, h_pairs, P)
    if z_pairs is None:
        return None
    X, Y = m, m+1
    n = m+2
    # La clase 0 queda, la clase 1 se pela. Si hay clase 2,
    # aloja XY y queda junto a h.
    host_weights = [g, 1] + ([2] if other else [])
    hosted = {(0,Y):0,(1,X):1}
    hosted.update({pair:0 for pair in h_pairs})
    hosted.update({pair:1 for pair in z_pairs})
    if other:
        hosted[X,Y] = 2
    original_weights = [w]*m+[x,y]+host_weights

    # La base usa los índices 0 y, opcionalmente, 2 para anfitriones
    # reales. Los fantasmas se agregan como columnas de peso cero.
    layers = {0:g}
    if other:
        layers[2] = 2
    next_ghost = 3

    def ghost():
        nonlocal next_ghost
        key = next_ghost
        next_ghost += 1
        layers[key] = 0
        return key

    marks = {0} | {ghost() for _ in range(m-1)}
    q = max(b, 2*P)
    omitted = q-b
    charges = Counter({0:q})
    for pair in combinations(range(m),2):
        if pair in h_pairs or pair in z_pairs[:omitted]:
            continue
        charges[ghost()] += 1
    order, ordinary = unicolor(m, list(layers), charges, marks, 0, anchor_first=True)
    assert order[0] == 0
    assert [0 in row for row in ordinary] == [i<q for i in range(m)]

    row_x = []
    for p in order:
        if p in marks:
            row_x.extend((w,layers[p]))
        else:
            row_x.append(layers[p]+(y if other and p==2 else 0))
    if not other:
        row_x.append(y)
    row_y = [layers[p]+w*(p in marks) for p in order]
    rows = [row_x,row_y]
    for i,tickets in enumerate(ordinary):
        row = [layers[p]+w*(p in tickets) for p in order]
        if i < omitted:
            assert 0 in tickets
            row[:1] = [w,g]
        rows.append(row)
    inner = build_ideal(rows,[x,y]+[w]*m)

    # Secciona la pared según su primera coordenada cero, y extruye
    # por esa coordenada. El eje de las losas internas sigue vertical.
    widths = [x+w,y]+[2*w]*P+[w]*(m-1-2*P)+[g+(2 if other else 0)]
    start,total = 0,sum(widths)
    wall = set()
    for width in widths:
        total -= width
        wall.update((j,k) for j in range(start,start+width) for k in range(total))
        start += width
    if any((z,v) not in wall for u,v,z in inner if u==0):
        raise ArithmeticError(("pared no cubre",m,b,P,x,y,w,g,other))
    ideal = {(u+1,v,z) for u,v,z in inner} | {(0,v,z) for z,v in wall}
    desired, how = hilbert(n,original_weights,original_lines(n,original_weights,hosted))
    if check_ideal(ideal,sum(original_weights)-3) != desired:
        raise ArithmeticError(("h-vector incorrecto",m,b,P,x,y,w,g,other))
    return len(ideal), how, q, omitted


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tope",type=int,default=90)
    args=parser.parse_args()
    if args.tope<=0:
        parser.error("tope positivo requerido")
    signal.alarm(args.tope)
    stats=Counter()
    for m in range(2,9):
        for b in range((m-1)//2+1):
            for P in range(b+1):
                for other in (False,True):
                    try:
                        result=check_case(m,b,P,2,1,3,1,other)
                    except RuntimeError as error:
                        if str(error) != "tabla ordinaria unknown":
                            raise
                        stats["unknown"]+=1
                        print({"m": m, "b": b, "P": P, "otro": other, "estado": "unknown"}, flush=True)
                        continue
                    if result is None:
                        continue
                    count, how, q, omitted = result
                    stats["ideales"]+=1
                    stats["monomios"]+=count
                    stats[how]+=1
                    stats["L_residual_unitaria"]+=not other
                    stats["q_grande"]+=q>m//2
                    stats["q_grande_m_par"]+=q>m//2 and m%2==0
                    stats["aperturas"]+=omitted
    print(dict(stats),flush=True)


if __name__=="__main__":
    main()
