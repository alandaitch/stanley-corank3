"""Comprobaciones aritméticas ajenas al control de MEJORA_5000.md."""

from fractions import Fraction as Q
from math import comb
from platform import python_version


def franjas():
    """Se prueban también datos artificiales que no proceden de una matroide."""
    casos = [0, 0]
    for W in (5000, 5001, 5002, 50000):
        for K in range(120, 600):
            area = W*K//2
            for D in (K, K+1, K*W//12, K*W//12+1, (area-34*W)//3):
                alto = (4*D+K-1)//K
                L = min(alto, W//3)
                for R in (0, 1, L-1, L, L+1, D-1):
                    holgura = area - 3*D-R
                    if D<K or holgura<34*W or not 0 <= R < D:
                        continue
                    casos[alto>W//3] += 1
                    p, x = max(0, L-R), max(0, R-L)
                    y = D-24*p-x
                    assert y >= 0 and holgura >= 29*p+4*L+23*W
                    assert area == 3*y+L+71*p+4*x+holgura
                    assert (area-5*W)*L >= 3*y*(W//3)
    assert min(casos) > 0
    print("Franjas sin recorte y con recorte", casos)


def umbrales(u):
    assert 8*489 < u-489
    assert 21*(u+382) < 24*(u-84)
    assert 8*(u-20)-comb(23, 2) > 7*(u+3*23+382)
    assert (4*u+36)/(1-Q(136,1000)) < Q(465,100)*u < Q(164,34)*u
    assert Q(161,100)*u/(1-Q(170,u)) < Q(167,100)*u < Q(61,34)*u
    assert Q(48,100)*u*96 >= 34*(Q(108,100)*u+200)
    for v in range(1000):
        assert 2*(v+4) + 9 <= 3*v+32
        assert Q(2*(v+4),v+8) + 3*v+30 <= 3*v+32
        if 4 <= v:
            s = max(8,v)
            assert u-3*v-10 >= Q(39,100)*u and u-v-1 >= Q(79,100)*u
            assert 39*u*s+79*u*v >= 100*(2*u+30*v+56)
        if 120 <= v:
            assert 3*(u-v-1)*1 >= 3*Q(4,5)*u
            assert 2*v*(u-v)-8*u >= 3*61*u
        else:
            assert 3*v+28 <= Q(8,100)*u
    print("Umbrales de los apartados 3 a 5 comprobados para u", u)


def extremos(u):
    total = 0
    for v in range(120):
        alpha = v+4
        j = v+10
        e = v+6
        for h in range(99+alpha+1):
            z = 2*v+h
            s = v+h+j
            k = v+2*h+3*j
            assert z<=460 and k<=3*s<u
            if z <= 2:
                assert s<=12 and e<=7 and k<=36
                if z:
                    margen = v*(u-s-e-1)-2*(s+e)**2
                    if not v:
                        margen += Q(u-s,2)
                    assert margen >= k*k+7*k
                continue
            total += 1
            resta = v*s+Q(s*s,2)+v*(v+1)+j*alpha+31*s+6*e
            assert resta <= 2*z*z+60*z+500 <= u*(z-2)
            costo = k*(v+7)+3*j*alpha+3*s
            assert costo <= 3*z*z+60*z+400 <= Q(u*z,2) <= u*(v+2*h)
            dif = z*u-v*s-comb(s,2)-v*(v+1)-j*alpha-s
            assert dif >= 2*(u+3*e+3*s)+8*k
            f3 = j*(u+alpha)+s
            assert 3*((f3+k-1)//k) <= u-v-4
    print("Pares (v,h) con z al menos tres comprobados", total)


def incidencias():
    total = 0
    for b in range(50):
        for i in range(50):
            for h in range(50):
                if (h>1 and i) or h+i+b<2:
                    continue
                w = h+i+2*b
                assert 2*h*i <= 3*(2-b-(w==2))+2*max(0, w-4)
                total += 1
    print("Perfiles de recta sin triples comprobados", total)


if __name__ == '__main__':
    assert __debug__
    print("Python", python_version())
    franjas()
    incidencias()
    for u in (5000, 5001, 1000000):
        umbrales(u)
        extremos(u)
