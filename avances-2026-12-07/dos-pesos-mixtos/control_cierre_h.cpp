// Segunda comprobación de CIERRE_H.md. Codex, 13 de diciembre de 2026.
// Ningún humano revisó este texto. No necesita datos ni el programa original.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using I = std::int64_t;
using V = std::vector<I>;
using std::min;
using std::max;

// Devuelve l_t = K_t - 1. Al pasar de t a t+1 el sumando nuevo
// vale cero en l_t y l_t+1. Se conservan valor y diferencia primera.
// Desde ese punto, la diferencia segunda de la función de (1) es t+1
// cuando hay t-1 sumandos además del cuadrado.
V limites(I J, I E) {
    V v(J);
    I l = 0, valor = 0, paso = 1;
    for (I t = 1; t <= J-3; ++t) {
        while (valor+paso < t*E) {
            ++l;
            valor += paso;
            paso += t+1;
        }
        v[t] = l;
    }
    return v;
}

// Máximo por concentración en cada frontera hasta la primera truncada.
// Correr una frontera más allá de la truncación no agrega ningún término.
V perdidas(I B) {
    V p(B);
    for (I a = 1; a <= B-3; ++a) {
        I d = (4*a)/5+1, u = B-1;
        p[a] = u;
        I total = 0;
        for (I s = 2; s <= a; ++s) {
            u = max<I>(0,u-d);
            total += u;
            p[a] = max(p[a],total+u);
            if (u == 0) break;
        }
    }
    return p;
}

I reservas(I t, I h) { return (h-t)*t + (t-1)*t/2; }

[[noreturn]] void fallo(I J, I B, I b, I E, I A, I h) {
    std::cerr << "Caso pendiente. J B b E A h = " << J << " " << B
              << " " << b << " " << E << " " << A << " " << h << "\n";
    std::exit(1);
}

I corto(I J) {
    I M = J+2, S = (J+1)*(J+1), cuenta = 0;
    // Acumular min(cap, piso(j/D)) término por término.
    std::vector<V> pref(2*(J+1),V(J+1));
    for (I D : {1,2}) for (I cap = 0; cap <= J; ++cap) {
        auto &fila = pref[2*cap + D-1];
        for (I j = 0; j < J; ++j) fila[j+1] = fila[j]+min(cap,j/D);
    }
    std::vector<V> p(J+1);
    for (I B = 4; B <= J; ++B) p[B] = perdidas(B);
    // Inicios de las bandas sin el sumando B.
    for (I base = S-(J+1); base+4 < 3*J*J; base += J+1) {
        I E = base+2*(J+1)-1;
        V l = limites(J,E);
        for (I B = 4; B <= J && base+B < 3*J*J; ++B) {
            I piso = base+B;
            I RJ = 0;
            for (I b = 1; b <= B-3; ++b) {
                RJ = max(RJ, l[b]+p[B][b]+reservas(b,J));
                if (RJ+J*(B-1) < piso) continue;
                for (I L = 4; L <= M; ++L) for (I D : {2,1}) {
                    I y = M-L, c = b+3;
                    if (D == 1) {
                        while (c <= B && 3*(c-2) < 2*J+2-y) ++c;
                        if (c > B) continue;
                    }
                    const auto &s = pref[2*(c-2)+D-1];
                    const auto &r = pref[2*min(y,c-2)+D-1];
                    I F1 = RJ+J*(B-c+1)+r[J-b]+s[J]-s[J-b];
                    if (F1 < piso) continue;
                    auto cuarto = [&](I A, I h) {
                        ++cuenta;
                        // Evaluar R sin reutilizar una matriz de máximos.
                        I F4 = 0;
                        for (I t = b; t > 0; --t)
                            F4 = max(F4,l[t]+p[B][t]+reservas(t,h));
                        for (I j = 0; j < h; ++j)
                            F4 += min({A-1,A-B+1+j,A-B+1+(j+B-c)/2});
                        if (F4 < piso) return;
                        if (B < A && A < M && F4+2 <= S+B-2) return;
                        fallo(J,B,b,E,A,h);
                    };
                    if (L < M && L >= B) cuarto(L,J);
                    if (base >= S && L-2 >= B) cuarto(M+(base-S)/(J+1),L-2);
                }
            }
        }
    }
    return cuenta;
}

I largo(I J) {
    I piso = J*(J+1)+2, cuenta = 0, u = J-1;
    V p = perdidas(J);
    // Los anchos de las bandas son J, 2J, 4J, ...
    I ancho = J;
    for (I e = piso; e < 3*J*J; e += ancho, ancho *= 2) {
        V l = limites(J,e+ancho-1);
        I R = 0;
        for (I b = 1; b <= J-3; ++b) {
            ++cuenta;
            R = max(R,l[b]+p[b]+reservas(b,J));
            // G_0 = suma de min(j,b+1) para j=0,...,J-b-1.
            I n = J-b-1, r = min(n,b+1);
            I G = r*(r+1)/2 + (n-r)*(b+1);
            // Ambas cotas antes de la cancelación, con x=y=0.
            I F1 = R + J*u - (b+1)*(b+2)/2 - G;
            I cuatroF4 = 4*R + 4*J*(J+1) - 2*J*(u+b) + J*(J-1);
            if (2*F1+cuatroF4 >= 6*e-4*(e-piso)) fallo(J,J,b,e,u,J);
        }
    }
    return cuenta;
}

int main() {
    I a = 0, b = 0;
    for (I J = 2024; J >= 150; --J) b += largo(J);
    for (I J = 149; J >= 4; --J) a += corto(J);
    std::cout << "Sin casos pendientes. Corto " << a << ", largo " << b << ".\n";
}
