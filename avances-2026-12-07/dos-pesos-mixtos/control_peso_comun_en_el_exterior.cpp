// Prueba asistida de PESO_COMUN_EN_EL_EXTERIOR.md, §5.
#ifdef NDEBUG
#error Este control necesita las aserciones activas.
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

using Lista = vector<int>;
using Cuenta = array<long long,6>;
Cuenta fila{}, total{};
int s;
Lista cortes;

int menores(int cuantos, int minimo) {
    int suma = 0;
    for (auto it = cortes.rbegin(); it != cortes.rend() && cuantos; ++it) {
        if (*it < minimo) continue;
        suma += *it;
        --cuantos;
    }
    assert(cuantos == 0);
    return suma;
}

// Tras cubrir las primeras d[x] celdas de cada columna con franjas,
// probamos la posición del dominó superior, si se necesita uno.
bool caben(const Lista &h, const Lista &d, int cuadrados, int t) {
    for (int x = 0; x < s; ++x)
        if (d[x] > h[x]) return false;
    for (int j = t ? 0 : -1; j < (t ? s : 0); ++j) {
        if (j >= 0 && h[j]-d[j] < 2) continue;
        int capacidad = 0;
        for (int x = 0; x+1 < s; x += 2) {
            int arriba = min(h[x] - 2*(j == x), h[x+1] - 2*(j == x+1));
            int abajo = max(d[x], d[x+1]);
            capacidad += max(0, arriba-abajo)/2;
        }
        if (capacidad >= cuadrados) return true;
    }
    return false;
}

bool colocar(const Lista &h, int G, int D, int y) {
    for (int t : {0,1}) {
        int n = D-y-t;
        if (n < 0) continue;
        if (G >= 3 && y+t <= s) {
            Lista d(s);
            fill(d.end()-(y+t), d.end(), 3);
            if (caben(h,d,n,t)) {
                ++fila[3+t];
                return true;
            }
        }
        if (n >= 1 && y+2+t <= s) {
            Lista d(s);
            fill(d.begin(), d.begin()+(y+2+t), 3);
            if (caben(h,d,n-1,t)) {
                ++fila[3+t];
                return true;
            }
        }
        if (n < 2) continue;
        int suma = y+4+t;
        for (int v = max(2,suma-s); 2*v <= suma; ++v) {
            Lista d(s);
            fill(d.begin(), d.begin()+(suma-v), 3);
            fill(d.begin(), d.begin()+v, 6);
            if (caben(h,d,n-2,t)) {
                ++fila[3+t];
                return true;
            }
        }
    }
    return false;
}

void estudiar(int C, int S, int b, int g) {
    int r = max(0,3-b), minimo = b ? 3 : 4;
    if (cortes[2] < 2 || (r > 0 && cortes[r-1] < minimo)) return;
    if (g == 0 && cortes.size() < 5) return;
    if (b == 0 && cortes[0] > s-8) return;
    ++fila[0];
    int e = (b+g == 0);
    int ct = menores(r,minimo) + 4*e;
    int H = menores(3,2) + 2*(g == 0);
    int cd = max(0,H-ct);
    int G = 2*b+g-1+3*e;
    int W = s+G;
    int B = s*G+(s*(s+1)-S-C)/2;
    int arribaD = s*(s-1+5*b+2*g)+5*C-S-cd-6*ct;
    int abajoF = s*(s-1+2*b+2*g)-S-4*C+2*cd+3*ct;
    assert(arribaD >= 0 && abajoF >= 0);
    int Dmax = arribaD/12+s*e;
    int Fmin = max(s*(b+g),(abajoF+2)/3)+s*e;
    int ymax = C-ct+s*e;
    int z = e ? 10 : (G < 3 ? 5 : 3);
    if (Fmin-ymax >= 2*(s+W+z)) {
        ++fila[1];
        return;
    }
    ++fila[2];
    Lista h;
    int pos = 0;
    for (int c : cortes) {
        pos += c;
        h.insert(h.end(), c, W-pos);
    }
    while (pos < s) h.push_back(W-pos++);
    int cap = 0, area = 0;
    for (int x = 0; x < s; ++x) {
        if (x%2) cap += h[x]/2;
        area += h[x];
    }
    assert(area == B);
    assert(Fmin >= W+s);
    assert(min(8*Dmax,2*B-Fmin) < 8*(cap+1));
    for (int y = 1; y <= ymax; ++y) {
        for (int D = y+1+e; D <= Dmax && 8*D <= 2*B-Fmin+3*y; ++D) {
            ++fila[5];
            bool bien = colocar(h,G,D,y);
            if (!bien) {
                cerr << "Falla con s,b,g,D,y " << s << ' ' << b << ' ' << g
                     << ' ' << D << ' ' << y << ", cortes";
                for (int c : cortes) cerr << ' ' << c;
                cerr << endl;
            }
            assert(bien);
        }
    }
}

void recorrer(int C, int S, int maximo) {
    if (cortes.size() >= 3)
        for (int b = 0; b <= 10; ++b)
            for (int g = 0; b+g <= 10; ++g)
                estudiar(C,S,b,g);
    for (int c = 1; c <= maximo && C+c <= s; ++c) {
        if (!cortes.empty() && cortes[0]+c > s-1) break;
        cortes.push_back(c);
        recorrer(C+c,S+c*c,c);
        cortes.pop_back();
    }
}

int main() {
    cout << "s perfiles uniformes detallados sin_domino con_domino pares_D_y" << endl;
    for (s = 9; s <= 24; ++s) {
        fila.fill(0);
        recorrer(0,0,s-6);
        assert(fila[0] == fila[1]+fila[2] && fila[3]+fila[4] == fila[5]);
        cout << s;
        for (int i = 0; i < 6; ++i) {
            total[i] += fila[i];
            cout << ' ' << fila[i];
        }
        cout << endl;
    }
    cout << "Total";
    for (auto x : total) cout << ' ' << x;
    cout << endl;
}
