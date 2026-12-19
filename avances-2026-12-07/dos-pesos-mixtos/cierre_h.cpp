// 13 de diciembre de 2026. Codex, a pedido de Alan Daitch.
// Ningún humano revisó este texto. Ver CIERRE_H.md.
// Solo aritmética entera. No genera geometrías ni busca certificados.
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
using I = long long;
constexpr int corte = 150;
I binom(I a) { return a > 0 ? a*(a-1)/2 : 0; }

// K[t]-1 es el mayor L de (1). Los K son no decrecientes.
vector<I> rondas(int J, I E) {
    vector<I> K(J+1);
    I s = 0, ss = 0;
    for (I t = 1; t <= J-3; ++t) {
        I lo = max(0LL, K[t-1]-1), hi = 128*J;
        while (lo+1 < hi) {
            I l = (lo+hi)/2;
            I v = 2*l*l + (t-1)*l*(l+1) - (2*l+1)*s + ss;
            if (v < 2*t*E) lo = l;
            else hi = l;
        }
        K[t] = lo+1;
        s += K[t];
        ss += K[t]*K[t];
    }
    return K;
}

I P(I t, I u) {
    I d = 4*t/5+1;
    I a = max(1LL, min(t,u/d));
    return a*u - d*(binom(a)+a-1);
}
I g(I t, I h) { return t*h-binom(t+1); }

// Suma de min(x, piso(j/D)) para j desde 0 hasta n-1.
I suma(I n, I x, I D) {
    I a = min(x,n/D);
    return D*binom(a) + (n-a*D)*a;
}

I z[corte][corte][corte], R[corte][corte];
I cortos = 0, largos = 0;

bool chico(int J) {
    I M = J+2, Q = (J+1)*(J+1);
    // z[B][C][h] suma Z(B,B,C,j) para 0 <= j < h.
    for (int B = 4; B <= J; ++B)
        for (int C = 4; C <= B; ++C)
            for (int j = 0; j < J; ++j)
                z[B][C][j+1] = z[B][C][j] + min({B-1,1+j,1+(j+B-C)/2});
    for (int m = -1; m <= 2*J; ++m) {
        auto K = rondas(J,Q+(m+2)*(J+1)-1);
        for (int B = 4; B <= J; ++B) {
            I E = Q+B+m*(J+1);
            if (E >= 3*J*J) continue;
            for (int b = 1; b <= B-3; ++b) {
                I u = K[b]-1+P(b,B-1);
                for (int h = B; h <= J; ++h)
                    R[b][h] = max(R[b-1][h], u+g(b,h));
                if (R[b][J]+J*(B-1) < E) continue;
                for (int y = 0; y <= J-2; ++y) {
                    for (int D : {1,2}) {
                        int C = b+3;
                        if (D == 1) C = max(C,2+(2*J+2-y+2)/3);
                        if (C > B) continue;
                        I f1 = R[b][J] + J*(B-C+1)
                             + suma(J,C-2,D) - suma(J-b,C-2,D)
                             + suma(J-b,min(y,C-2),D);
                        if (f1 < E) continue;
                        for (bool menor : {false,true}) {
                            if ((!menor && m < 0) || (menor && !y)) continue;
                            I A = menor ? M-y : M+m;
                            int h = menor ? J : J-y;
                            if (A < B || h < B) continue;
                            I f4 = R[b][h] + h*(A-B)+z[B][C][h];
                            ++cortos;
                            if (f4 < E) continue;
                            if (menor && A > B && f4+2 <= Q+B-2) continue;
                            cerr << "Sin cubrir J,m,B,b,y,D,menor = "
                                 << J << " " << m << " " << B << " " << b
                                 << " " << y << " " << D << " " << menor << "\n";
                            return false;
                        }
                    }
                }
            }
        }
    }
    return true;
}

bool grande(int J) {
    I e0 = J*(J+1)+2;
    for (I m = 0; e0+m*J < 3*J*J; m = 2*m+1) {
        auto K = rondas(J,e0+(2*m+1)*J-1);
        I maximo = 0;
        for (I b = 1; b <= J-3; ++b) {
            maximo = max(maximo, K[b]-1 + P(b,J-1) + g(b,J));
            I U = maximo-g(b,J);
            I G = binom(J-b)-binom(J-2*b-1);
            ++largos;
            if (6*e0 + 2*m*J <= 6*U + 6*J*J + 3*J - 6*b-2
                              - (J-2*b)*(J-2*b) - 2*G) {
                cerr << "Sin cubrir J,m,b = " << J << " " << m << " " << b << "\n";
                return false;
            }
        }
    }
    return true;
}

int main() {
    for (int J = 4; J < corte; ++J) if (!chico(J)) return 1;
    for (int J = corte; J < 2025; ++J) if (!grande(J)) return 1;
    cout << "OK. Comparaciones finales en el tramo corto: " << cortos
         << ". En el largo: " << largos << ".\n";
}
