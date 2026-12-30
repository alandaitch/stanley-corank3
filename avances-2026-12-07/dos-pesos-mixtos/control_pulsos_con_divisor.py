"""Tableros de PDI1, con las funciones de PET1."""
from collections import Counter
import control_pulsos_en_la_tira as pet

stats = Counter()


def test(weights, c):
    K = sum(weights)
    b = weights[1]
    assert weights[0] == 1 and b == max(weights)
    assert K % c == 0 and 1 < c < K
    board, target, exceptional, free = pet.setup(weights)
    for u, groups in exceptional:
        board.islands([sum(weights[i] for i in g) for g in groups], u)
    for g in free:
        board.islands([sum(weights[i] for i in g)], 0)

    def gamma(j):
        return (len(exceptional)*sum(max(0, w-j-1) for w in weights)
                + sum(max(0, weights[i]-j-1) for g in free for i in g))

    high = [j for j in range(c,b) for _ in range(gamma(j))]
    M = 2*len(high)+2+(12 if c>=5 else 0)
    L = K*(len(exceptional)+len(free)) + M*c*(c-1)//2
    f = c-L%c
    loss = (L+f)//c
    plus = []
    minus = []
    for j in reversed(range(1,c)):
        z = K*loss-K*M*max(0,c-1-j)-gamma(j)
        (plus if z>0 else minus).extend([j]*abs(z))
    R = max(M+1, loss+2*(len(plus)+len(minus))+2)
    H = R-loss

    board.regular(b)
    for j in high:
        board.pulse(b,b,j,-1)
    for _ in range(M-2-2*len(high)):
        board.regular(b)
    for i in range(1,c):
        for _ in range(M):
            board.regular(b+i)
    for _ in range(f):
        board.regular(1)
    for j in plus:
        board.pulse(c,c,j,1)
    board.regular(c)
    for j in minus:
        board.pulse(c,c,j,-1)
    for _ in range(H-2*(len(plus)+len(minus))-1):
        board.regular(c)
    for i in range(1,len(weights)):
        for _ in range(c*(R-(M if i==1 else 0))):
            board.rectangles([c]*(K//c),weights[i])
    board.regular(b)
    pet.add_simple(target,weights,c,K*R)
    for d in (1,29):
        board.rectangles(weights,d)
        pet.add_simple(target,weights,d)
    assert target==board.q
    stats.update(tableros=1, medios=len(high), positivos=len(plus), negativos=len(minus))


if __name__ == "__main__":
    for c, weights in [(2,[1,3,1,1]),(2,[1,5,2]),(3,[1,4,1]),(3,[1,2,2,1]),
                       (4,[1,3,2,2]),(5,[1,3,3,3]),(4,[1,5,2]),(2,[1,6,1])]:
        test(weights,c)
    print("Tableros",stats["tableros"],"celdas",pet.cells)
    print("Pulsos del paso 2", stats["medios"])
    print("Pulsos del paso 4", stats["positivos"], stats["negativos"])
