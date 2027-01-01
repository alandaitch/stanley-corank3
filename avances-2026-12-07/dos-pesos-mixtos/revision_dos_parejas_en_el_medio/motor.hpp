// motor.hpp
// Motor del revisor. Escrito desde el texto de las notas.
// No usa codigo del autor de la nota revisada.
//
// Definiciones (Tres pasos con dos parejas, seccion 1):
// - Palabra W_m: letras 0..m-1 y un emparejamiento parcial.
// - Disposicion: orden total de los bloques.
// - Prefijos: uniones de los primeros j bloques, con el vacio y el total.
// - Orden de Gale: X <= Y si, para todo umbral, X tiene a lo sumo
//   tantas letras sobre el umbral como Y.
// - Servir, con letra nueva g: V sirve a P si
//   (i) |V| = |P| y P <= V, o (ii) |V| = |P|+1 y V <= P + g.
// - Transicion D -> E: cada prefijo de D tiene un servidor en E.
#pragma once
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <utility>
#include <vector>

typedef uint32_t Mask;
static const Mask NADA = 0xFFFFFFFFu;
static const int MAXL = 14;   // letras
static const int MAXB = 12;   // bloques

static inline int pc(Mask x) { return __builtin_popcount(x); }
static inline Mask bit(int z) { return (Mask)1 << z; }

// Orden de Gale con mascaras. La cuenta de X sobre un umbral sube solo
// en las letras de X. Alcanza con mirar esos umbrales.
static inline bool gale(Mask X, Mask Y) {
    Mask x = X;
    while (x) {
        int t = __builtin_ctz(x);
        if (pc(X >> t) > pc(Y >> t)) return false;
        x &= x - 1;
    }
    return true;
}

static inline bool sirve(Mask V, Mask P, int g) {
    int a = pc(V), b = pc(P);
    if (a == b) return gale(P, V);
    if (a == b + 1) return gale(V, P | bit(g));
    return false;
}

// Una palabra: m letras y parejas.
struct Palabra {
    int m = 0;
    std::vector<std::pair<int, int>> par;
    Mask enpareja() const {
        Mask r = 0;
        for (auto& p : par) r |= bit(p.first) | bit(p.second);
        return r;
    }
    // Bloques: primero las parejas, despues las sueltas en orden creciente.
    std::vector<Mask> bloques() const {
        std::vector<Mask> b;
        Mask e = 0;
        for (auto& p : par) {
            b.push_back(bit(p.first) | bit(p.second));
            e |= bit(p.first) | bit(p.second);
        }
        for (int z = 0; z < m; z++)
            if (!(e >> z & 1)) b.push_back(bit(z));
        return b;
    }
    bool espareja(int a, int b) const {
        for (auto& p : par)
            if ((p.first == a && p.second == b) || (p.first == b && p.second == a)) return true;
        return false;
    }
    bool suelta(int z) const { return !(enpareja() >> z & 1); }
};

// Prefijos de una disposicion, por cantidad de letras.
struct Pref {
    Mask at[MAXL + 3];
    int m;
};

static inline void prefijos(const Mask* bl, int nb, int m, Pref& pf) {
    for (int s = 0; s <= m + 2; s++) pf.at[s] = NADA;
    Mask acc = 0;
    pf.at[0] = 0;
    for (int i = 0; i < nb; i++) {
        acc |= bl[i];
        pf.at[pc(acc)] = acc;
    }
    pf.m = m;
}

// Transicion literal entre dos disposiciones dadas por sus bloques.
static inline bool transicion(const Mask* D, int nd, const Mask* E, int ne, int g) {
    Mask pd[MAXB + 2], pe[MAXB + 2];
    pd[0] = 0;
    for (int i = 0; i < nd; i++) pd[i + 1] = pd[i] | D[i];
    pe[0] = 0;
    for (int i = 0; i < ne; i++) pe[i + 1] = pe[i] | E[i];
    for (int i = 0; i <= nd; i++) {
        bool ok = false;
        for (int j = 0; j <= ne && !ok; j++) ok = sirve(pe[j], pd[i], g);
        if (!ok) return false;
    }
    return true;
}

// Palabra nueva preparada para buscar continuaciones.
struct PalE {
    int nb = 0;
    int g = 0;
    Mask bl[MAXB];
    std::vector<Mask> let;   // let[S]: letras del conjunto de bloques S
    void prepara(const std::vector<Mask>& b, int g_) {
        nb = (int)b.size();
        g = g_;
        for (int i = 0; i < nb; i++) bl[i] = b[i];
        let.assign((size_t)1 << nb, 0);
        for (int S = 1; S < (1 << nb); S++) {
            int i = __builtin_ctz(S);
            let[S] = let[S & (S - 1)] | bl[i];
        }
    }
};

// Paso de V a V2 = V mas un bloque. El paso vale si todo prefijo viejo P
// con |V| <= |P| <= |V2|-1 queda servido.
// - P con |P| = |V|: lo sirve V por (i), o V2 por (ii) si el bloque es una letra.
// - P con |P| = |V|+1, si el bloque es una pareja: lo sirve V2 por (ii).
// Un prefijo viejo mas chico ya tuvo que quedar servido antes.
static inline bool paso(const Pref& pf, Mask V, Mask V2, int g) {
    int s = pc(V), s2 = pc(V2);
    Mask P = pf.at[s];
    if (P != NADA) {
        bool ok = gale(P, V);
        if (!ok && s2 == s + 1) ok = gale(V2, P | bit(g));
        if (!ok) return false;
    }
    if (s2 == s + 2) {
        Mask P1 = pf.at[s + 1];
        if (P1 != NADA && !gale(V2, P1 | bit(g))) return false;
    }
    return true;
}

// Hay continuacion? Programacion dinamica sobre conjuntos de bloques de E.
// reach tiene que tener al menos 2^nb lugares.
static inline bool viva(const Pref& pf, const PalE& E, uint8_t* reach) {
    int N = 1 << E.nb;
    memset(reach, 0, (size_t)N);
    reach[0] = 1;
    for (int S = 0; S < N - 1; S++) {
        if (!reach[S]) continue;
        Mask V = E.let[S];
        for (int b = 0; b < E.nb; b++) {
            if (S >> b & 1) continue;
            int S2 = S | (1 << b);
            if (reach[S2]) continue;
            if (paso(pf, V, E.let[S2], E.g)) reach[S2] = 1;
        }
    }
    return reach[N - 1] != 0;
}

// Tabla hacia atras: fin[S] = desde S se llega al total.
static inline bool tabla_fin(const Pref& pf, const PalE& E, uint8_t* fin) {
    int N = 1 << E.nb;
    memset(fin, 0, (size_t)N);
    fin[N - 1] = 1;
    for (int S = N - 2; S >= 0; S--) {
        Mask V = E.let[S];
        for (int b = 0; b < E.nb; b++) {
            if (S >> b & 1) continue;
            int S2 = S | (1 << b);
            if (!fin[S2]) continue;
            if (paso(pf, V, E.let[S2], E.g)) { fin[S] = 1; break; }
        }
    }
    return fin[0] != 0;
}

// Igual que tabla_fin, pero mira solo los conjuntos alcanzables desde el vacio.
// Es mas rapida. fin[S] vale 1 solo si S es alcanzable y llega al total.
static inline bool tabla_fin2(const Pref& pf, const PalE& E, uint8_t* reach, uint8_t* fin) {
    int N = 1 << E.nb;
    if (!viva(pf, E, reach)) return false;
    memset(fin, 0, (size_t)N);
    fin[N - 1] = 1;
    for (int S = N - 2; S >= 0; S--) {
        if (!reach[S]) continue;
        Mask V = E.let[S];
        for (int b = 0; b < E.nb; b++) {
            if (S >> b & 1) continue;
            int S2 = S | (1 << b);
            if (!fin[S2]) continue;
            if (paso(pf, V, E.let[S2], E.g)) { fin[S] = 1; break; }
        }
    }
    return fin[0] != 0;
}

// Recorre todas las continuaciones. f(orden) recibe los indices de los
// bloques de E en orden. Si f devuelve false, el recorrido para.
template <class F>
static bool rec_cont(const Pref& pf, const PalE& E, const uint8_t* fin, int S, int d, int* ord, F& f) {
    if (d == E.nb) return f((const int*)ord);
    Mask V = E.let[S];
    for (int b = 0; b < E.nb; b++) {
        if (S >> b & 1) continue;
        int S2 = S | (1 << b);
        if (!fin[S2]) continue;
        if (!paso(pf, V, E.let[S2], E.g)) continue;
        ord[d] = b;
        if (!rec_cont(pf, E, fin, S2, d + 1, ord, f)) return false;
    }
    return true;
}

template <class F>
static void continuaciones(const Pref& pf, const PalE& E, uint8_t* fin, F f) {
    if (!tabla_fin(pf, E, fin)) return;
    int ord[MAXB];
    rec_cont(pf, E, fin, 0, 0, ord, f);
}

// Rango de una permutacion de nb indices (codigo de Lehmer).
static inline int rango(const int* ord, int nb) {
    static const int fact[13] = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, 39916800, 479001600};
    int r = 0;
    unsigned usados = 0;
    for (int i = 0; i < nb; i++) {
        int menores = ord[i] - pc(usados & ((1u << ord[i]) - 1));
        r += menores * fact[nb - 1 - i];
        usados |= 1u << ord[i];
    }
    return r;
}

static inline void desrango(int r, int nb, int* ord) {
    static const int fact[13] = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, 39916800, 479001600};
    unsigned usados = 0;
    for (int i = 0; i < nb; i++) {
        int k = r / fact[nb - 1 - i];
        r %= fact[nb - 1 - i];
        for (int b = 0; b < nb; b++) {
            if (usados >> b & 1) continue;
            if (k == 0) { ord[i] = b; usados |= 1u << b; break; }
            k--;
        }
    }
}

// Todos los emparejamientos parciales de las letras de un conjunto,
// con cantidad de parejas entre kmin y kmax.
static void emp_rec(const std::vector<int>& L, size_t i, Mask usado, std::vector<std::pair<int, int>>& cur,
                    int kmin, int kmax, std::vector<std::vector<std::pair<int, int>>>& out) {
    while (i < L.size() && (usado >> L[i] & 1)) i++;
    if (i == L.size()) {
        if ((int)cur.size() >= kmin) out.push_back(cur);
        return;
    }
    // L[i] queda suelta
    emp_rec(L, i + 1, usado | bit(L[i]), cur, kmin, kmax, out);
    if ((int)cur.size() < kmax) {
        for (size_t j = i + 1; j < L.size(); j++) {
            if (usado >> L[j] & 1) continue;
            cur.push_back({L[i], L[j]});
            emp_rec(L, i + 1, usado | bit(L[i]) | bit(L[j]), cur, kmin, kmax, out);
            cur.pop_back();
        }
    }
}

static std::vector<std::vector<std::pair<int, int>>> emparejamientos(int m, int kmin, int kmax) {
    std::vector<int> L;
    for (int z = 0; z < m; z++) L.push_back(z);
    std::vector<std::vector<std::pair<int, int>>> out;
    std::vector<std::pair<int, int>> cur;
    emp_rec(L, 0, 0, cur, kmin, kmax, out);
    return out;
}

// Texto de una disposicion: [a b] para parejas.
static std::string texto(const Mask* bl, int nb) {
    std::string s;
    for (int i = 0; i < nb; i++) {
        if (i) s += " ";
        if (pc(bl[i]) == 2) {
            int a = __builtin_ctz(bl[i]);
            int b = 31 - __builtin_clz(bl[i]);
            s += "[" + std::to_string(a) + " " + std::to_string(b) + "]";
        } else {
            s += std::to_string(__builtin_ctz(bl[i]));
        }
    }
    return s;
}

static std::string texto_par(const std::vector<std::pair<int, int>>& par) {
    std::string s;
    for (auto& p : par) {
        if (!s.empty()) s += ",";
        s += "{" + std::to_string(p.first) + "," + std::to_string(p.second) + "}";
    }
    if (s.empty()) s = "-";
    return s;
}

// Cima: dos parejas {u,v} y {x,y}. Separadas si u < v < x < y.
struct Cima {
    int u, v, x, y;       // con u<v, x<y, y la mas pesada de las cuatro
    bool separadas;
};

// Arma la cima desde dos parejas cualesquiera.
static inline Cima cima_de(std::pair<int, int> p, std::pair<int, int> q) {
    if (p.first > p.second) std::swap(p.first, p.second);
    if (q.first > q.second) std::swap(q.first, q.second);
    if (p.second > q.second) std::swap(p, q);
    Cima c;
    c.u = p.first; c.v = p.second; c.x = q.first; c.y = q.second;
    c.separadas = (c.v < c.x);
    return c;
}

// Hipotesis (H): y es la mas pesada de las cuatro letras y x su companera.
// Si y = g, x es suelta en W_{c-1}. Si no, {x,y} no es pareja de W_{c-1}.
static inline bool hipotesis_H(const Palabra& W1, const Cima& c, int g) {
    if (c.y == g) return W1.suelta(c.x);
    return !W1.espareja(c.x, c.y);
}
