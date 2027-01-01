// Enumeración independiente de cada testigo negativo con cuatro ternas.
// Ningún humano revisó este texto. Codex, 7 de diciembre de 2026.
#include <algorithm>
#include <array>
#include <chrono>
#include <iostream>
#include <string>
using namespace std;

struct Caso {
    string letras;
    array<int, 6> x;
    array<int, 5> h;
};

const Caso casos[] = {
    {"aabcbaddcceedbe", {74,67,65,62,59,58}, {57,53,57,57,24}},
    {"aabcbacddeecebd", {131,119,92,88,86,84}, {82,76,68,84,49}},
    {"aabbcadcdceebde", {58,53,51,48,31,30}, {29,26,29,30,30}},
    {"aabbcacddecebed", {94,76,75,72,71,70}, {69,65,60,11,12}},
    {"aabccadbdeebedc", {150,92,91,89,83,82}, {81,68,78,14,5}},
    {"aabccaddbebedec", {81,74,73,70,69,68}, {67,12,64,60,22}},
};

int main() {
    auto inicio = chrono::steady_clock::now();
    for (const Caso &caso : casos) {
        if (chrono::steady_clock::now()-inicio > chrono::seconds(30)) return 2;
        if (!is_sorted(caso.x.rbegin(), caso.x.rend()) ||
            *max_element(caso.h.begin(), caso.h.end()) > caso.x[5]) return 2;
        int lugar[6][6]{}, k = 0;
        for (int i = 0; i < 6; ++i)
            for (int j = i+1; j < 6; ++j)
                lugar[i][j] = lugar[j][i] = caso.letras[k++]-'a';
        int total = 0, validas = 0;
        array<int, 6> sigma{0,1,2,3,4,5};
        do {
            array<array<int, 5>, 6> filas;
            filas.fill(caso.h);
            for (int s = 0; s < 6; ++s)
                for (int j = s+1; j < 6; ++j)
                    filas[s][lugar[sigma[s]][sigma[j]]] += caso.x[sigma[j]];
            array<int, 5> omega{0,1,2,3,4};
            do {
                ++total;
                bool ok = true;
                int antes[4]{};
                for (int s = 0; ok && s < 6; ++s) {
                    int nuevos[4], suma = 0;
                    for (int j = 0; j < 4; ++j) {
                        suma += filas[s][omega[j]];
                        nuevos[j] = suma;
                        if (s > 0) {
                            auto c = lower_bound(antes, antes+4, suma);
                            if (c == antes+4 || *c > suma+caso.x[sigma[s]]) ok = false;
                        }
                    }
                    copy_n(nuevos, 4, antes);
                }
                validas += ok;
            } while (next_permutation(omega.begin(), omega.end()));
        } while (next_permutation(sigma.begin(), sigma.end()));
        cout << caso.letras << " " << validas << "/" << total << '\n';
        if (total != 86400 || validas != 0) return 1;
    }
}
