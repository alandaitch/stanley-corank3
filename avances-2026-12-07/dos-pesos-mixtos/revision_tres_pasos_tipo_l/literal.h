// literal.h -- fuerza bruta literal del revisor. No usa el nucleo.
// Una disposicion es una lista de bloques; un bloque es una lista de letras.
// Gale literal, como en el pedido: X <= Y si |X| = |Y| y, ordenadas, cada
// letra de X es menor o igual que la de Y.
#pragma once
#include <vector>
#include <algorithm>

typedef std::vector<int> LBloque;
typedef std::vector<LBloque> LDisp;

static bool lit_gale(std::vector<int> X, std::vector<int> Y) {
    if (X.size() != Y.size()) return false;
    std::sort(X.begin(), X.end()); std::sort(Y.begin(), Y.end());
    for (size_t i = 0; i < X.size(); i++) if (X[i] > Y[i]) return false;
    return true;
}

// Prefijos propios y no vacios: uniones de los primeros bloques.
static std::vector<std::vector<int>> lit_prefijos(const LDisp& D) {
    std::vector<std::vector<int>> out; std::vector<int> cur;
    for (size_t i = 0; i + 1 < D.size(); i++) {
        for (int x : D[i]) cur.push_back(x);
        out.push_back(cur);
    }
    return out;
}

// V sirve a P, con letra nueva g.
static bool lit_sirve(const std::vector<int>& V, const std::vector<int>& P, int g) {
    if (V.size() == P.size() && lit_gale(P, V)) return true;
    if (V.size() == P.size() + 1) {
        std::vector<int> Pg = P; Pg.push_back(g);
        if (lit_gale(V, Pg)) return true;
    }
    return false;
}

// D -> E: cada prefijo propio de D tiene un servidor entre los prefijos propios de E.
// g es la letra mas pesada de E.
static bool lit_transicion(const LDisp& D, const LDisp& E) {
    int g = -1;
    for (auto& b : E) for (int x : b) g = std::max(g, x);
    auto PD = lit_prefijos(D), PE = lit_prefijos(E);
    for (auto& P : PD) {
        bool ok = false;
        for (auto& V : PE) if (lit_sirve(V, P, g)) { ok = true; break; }
        if (!ok) return false;
    }
    return true;
}

// Toda disposicion de una lista de bloques.
template <class F> static void lit_toda(const LDisp& bloques, F&& f) {
    std::vector<int> idx(bloques.size());
    for (size_t i = 0; i < idx.size(); i++) idx[i] = (int)i;
    LDisp E(bloques.size());
    do {
        for (size_t i = 0; i < idx.size(); i++) E[i] = bloques[idx[i]];
        f(E);
    } while (std::next_permutation(idx.begin(), idx.end()));
}

static int lit_lugar(const LDisp& E, int x) {
    for (size_t i = 0; i < E.size(); i++) for (int y : E[i]) if (y == x) return (int)i;
    return -1;
}
