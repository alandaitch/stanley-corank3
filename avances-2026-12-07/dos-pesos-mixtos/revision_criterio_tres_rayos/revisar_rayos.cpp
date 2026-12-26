// Revisá el criterio de tres rayos sin atajos de necesidad.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Lista = vector<int>;
using Palabra = uint64_t;

int bit(int i) { return 1 << i; }
int tam(int x) { return __builtin_popcount(unsigned(x)); }

bool gale(int a, int b) {
    if (tam(a) != tam(b)) return false;
    // Compará las letras en orden decreciente.
    while (a) {
        int x = 31 - __builtin_clz(unsigned(a));
        int y = 31 - __builtin_clz(unsigned(b));
        if (x > y) return false;
        a ^= bit(x);
        b ^= bit(y);
    }
    return true;
}

Lista prefijos(const Lista& bloques) {
    Lista p{0};
    for (int bloque : bloques) p.push_back(p.back() | bloque);
    return p;
}

bool sirve(int b, int e, int g) {
    return gale(b, e) || gale(e, b | bit(g));
}

bool literal(const Lista& B, const Lista& E, int g) {
    auto destino = prefijos(E);
    for (int b : prefijos(B)) {
        bool ok = false;
        for (int e : destino) ok |= sirve(b, e, g);
        if (!ok) return false;
    }
    return true;
}

struct Tabla {
    // Por cada subconjunto de B, guardá todas las E que lo sirven.
    vector<vector<Palabra>> filas;
    int ancho;
    Tabla(const Lista& bloques, int g, const vector<Lista>& admitidos) {
        Lista orden = bloques;
        sort(orden.begin(), orden.end());
        int cantidad = 1;
        for (int i = 2; i <= int(orden.size()); ++i) cantidad *= i;
        ancho = (cantidad + 63) / 64;
        filas.assign(bit(g), vector<Palabra>(ancho));
        int n = 0;
        do {
            int pref = 0;
            for (int i = -1; i < int(orden.size()); ++i) {
                if (i >= 0) pref |= orden[i];
                for (int b : admitidos[pref])
                    filas[b][n / 64] |= Palabra(1) << (n % 64);
            }
            ++n;
        } while (next_permutation(orden.begin(), orden.end()));
        if (n != cantidad) abort();
    }

    bool existe(const Lista& origen) const {
        int cortes[16], cuantos = 0, p = 0;
        for (int bloque : origen) {
            p |= bloque;
            cortes[cuantos++] = p;
        }
        for (int i = 0; i < ancho; ++i) {
            Palabra comunes = filas[0][i];
            for (int j = 0; j < cuantos && comunes; ++j)
                comunes &= filas[cortes[j]][i];
            if (comunes) return true;
        }
        return false;
    }
};

bool lado(const Lista& B, int juntos, int t, int s, bool omitir_posicion) {
    auto medio = find(B.begin(), B.end(), juntos);
    if (any_of(B.begin(), medio, [s](int a){ return a >= bit(s); })) return true;
    if (none_of(B.begin(), medio, [t](int a){ return a >= bit(t); })) return false;
    if (find(B.begin(), medio, bit(t)) != medio) return true;
    if (omitir_posicion) return true;
    auto inicio = find(medio + 1, B.end(), bit(t));
    return any_of(inicio + 1, B.end(), [s](int a){ return a >= bit(s); });
}

struct Conteo {
    long long casos = 0, pasan = 0, falsas = 0;
    array<long long, 3> formulas{};
};

void casos(int c) {
    int p = c - 3, n = c - 2, g = c - 1;
    int juntos = bit(p) | bit(n);
    vector<Lista> admitidos(bit(c));
    for (int e = 0; e < bit(c); ++e)
        for (int b = 0; b < bit(g); ++b)
            if (sirve(b, e, g)) admitidos[e].push_back(b);
    Conteo total;
    for (int w = 0; w < p; ++w)
    for (int x = 0; x < p; ++x)
    for (int y = 0; y < p; ++y) {
        if (w == x || y == x || y == w) continue;
        array<int,3> marcas{bit(w), bit(x), bit(y)};
        sort(marcas.begin(), marcas.end());
        int t = marcas[0], s = marcas[1], h = marcas[2];
        auto par = [&](int a){
            if (a == bit(w)) return a | bit(p);
            if (a == bit(x)) return a | bit(n);
            if (a == bit(y)) return a | bit(g);
            abort();
        };
        auto marca = [&](int a){ return a == t || a == s || a == h; };
        Lista B, destino;
        for (int a = 0; a < p; ++a) {
            B.push_back(bit(a));
            destino.push_back(marca(bit(a)) ? par(bit(a)) : bit(a));
        }
        B.push_back(juntos);
        Tabla tabla(destino, g, admitidos);
        do {
            Lista inversa(B.rbegin(), B.rend());
            auto orientada = [&](const Lista& lista, bool debil){
                return lado(lista, juntos, __builtin_ctz(t), __builtin_ctz(s), debil);
            };
            bool predicha = orientada(B, false) && orientada(inversa, false);
            bool real = tabla.existe(B);
            ++total.casos;
            total.pasan += real;
            if (real != predicha) {
                cerr << "Discrepancia " << c << " " << w << " " << x << " " << y;
                for (int b : B) cerr << " " << b;
                cerr << endl;
                abort();
            }
            total.falsas += !real && orientada(B, true) && orientada(inversa, true);
            if (B[1] != juntos || c > 8) continue;
            Lista E;
            int formula = -1;
            if (c == 6) {
                E = {par(B[0]), par(B[2]), par(B[3])};
                formula = 0;
            }
            if (c == 7 && !marca(B[0]) && B[0] >= min(B[2], B[3])) {
                E = {par(min(B[2], B[3])), par(max(B[2], B[3])), B[0], par(B[4])};
                formula = 1;
            }
            if (c == 8 && B[0] > t && B[0] < s && B[4] == t &&
                B[5] >= s && !marca(B[5])) {
                E = {par(t), par(h), B[0], B[5], par(s)};
                formula = 2;
            }
            if (formula >= 0) {
                if (!literal(B, E, g)) abort();
                ++total.formulas[formula];
            }
        } while (next_permutation(B.begin(), B.end()));
    }
    cout << "c=" << c << " casos=" << total.casos << " pasan=" << total.pasan
         << " falsos_sin_posicion=" << total.falsas << " formulas=";
    for (auto f : total.formulas) cout << " " << f;
    cout << endl;
}

int main() {
    for (int c = 6; c <= 10; ++c) casos(c);
    return 0;
}
