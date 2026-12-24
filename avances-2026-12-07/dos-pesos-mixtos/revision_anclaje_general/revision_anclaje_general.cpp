// revision_anclaje_general.cpp
//
// Revisión independiente de ANCLAJE_GENERAL.md (24 de diciembre de 2026).
// Programa propio del revisor. Sale de las definiciones de las notas:
// CIMA_CUATRO_TERNAS.md, §1, y DOMINANCIA_DE_UN_LADO.md, §3 y §4.
// No usa el control del autor ni el motor publicado.
//
// Compilar: clang++ -O2 -std=c++17 -o revision revision_anclaje_general.cpp
// Correr:   ./revision <parte>
//
// Partes:
//   validar    paso por búsqueda contra la definición literal; motor contra
//              la definición literal; cuentas de ventanas publicadas
//   uno        una pareja en W_{c-1}, c de 6 a 9: lema, canje, anclas,
//              reglas y clases
//   uno10      una pareja, c=10, tres palabras: lema y anclas
//   varias     dos y tres parejas: lema, canje, anclas y regla 7
//   equiv      vuelta del lema: reglas forzadas contra partes 1 a 3, en
//              toda (C,B), c de 6 a 8
//   ancla      construcción de la Proposición de cada ancla
//   corolario  Corolario de las pesadas juntas, partes 1 a 5, §5.3 y §8.3
//   ejemplos   ejemplos chicos de la nota, por fuerza bruta literal
//   ventanas   ventanas (1,4) finales: R cerradas, c de 8 a 12.
//              ./revision ventanas <c> [a b [máximo de ventanas [particion]]]
//              «particion» evalúa un orden pi por partición (parte 5).
//   motor      cerradas de toda lista, c=8 y c=9; pesadas juntas con c=10.
//              ./revision motor <c> [a mínima] [b]
//   literal    fallas del §7 por fuerza bruta literal, c de 10 a 12.
//              ./revision literal [c]
//
// Definiciones usadas.
// - Letras 0..c-1, de menor a mayor peso. n=c-2. g=c-1.
// - X ⪯ Y (Gale): mismo tamaño y N_θ(X) <= N_θ(Y) para todo θ.
// - P prefijo del origen, V del destino, g' letra nueva.
//   Regla (i): |V|=|P| y P ⪯ V. Regla (ii): |V|=|P|+1 y V ⪯ P ∪ {g'}.
// - D -> E: todo prefijo de D (incluso ∅ y D entero) tiene un prefijo de E
//   que lo sirve.
// - Cadena C -> B -> E. C es lista de 0..c-3. B es disposición de W_{c-1}
//   (letras 0..n). E es disposición de W_c (letras 0..c-1).
// - Ventana (1,4): W_{c-1} con una pareja, W_c con cuatro. Final: toda letra
//   <= c-3 está en una pareja. Compatible: dos ternas comparten a lo sumo
//   un punto. La pareja {x,y} de W_{c-1} es la terna {x,y,c-1}. La pareja
//   {u,v} de W_c es la terna {u,v,c}.

#include <cstdio>
#include <cstdarg>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <ctime>
#include <vector>
#include <array>
#include <algorithm>
#include <functional>
#include <numeric>
#include <map>
#include <set>
#include <string>
#include <random>
using namespace std;

typedef uint32_t M;
typedef uint64_t U64;

static inline int pc(M x) { return __builtin_popcount(x); }

// X ⪯ Y: mismo tamaño y, para todo umbral θ, N_θ(X) <= N_θ(Y).
static inline bool gale(M X, M Y) {
    if (pc(X) != pc(Y)) return false;
    M U = X | Y;
    if (!U) return true;
    int top = 31 - __builtin_clz(U);
    int cx = 0, cy = 0;
    for (int t = top; t >= 0; --t) {
        cx += (X >> t) & 1;
        cy += (Y >> t) & 1;
        if (cx > cy) return false;
    }
    return true;
}

// V sirve a P con letra nueva g.
static inline bool sirve(M P, M V, int g) {
    int p = pc(P), v = pc(V);
    if (v == p) return gale(P, V);
    if (v == p + 1) return gale(V, P | (1u << g));
    return false;
}

static vector<M> prefijos(const vector<M>& seq) {
    vector<M> r;
    M s = 0;
    r.push_back(0);
    for (M b : seq) { s |= b; r.push_back(s); }
    return r;
}

// Transición literal: recorre todo prefijo del origen y todo prefijo del destino.
static bool transLit(const vector<M>& D, const vector<M>& E, int g) {
    vector<M> Dp = prefijos(D), Ep = prefijos(E);
    for (M P : Dp) {
        bool ok = false;
        for (M V : Ep) if (sirve(P, V, g)) { ok = true; break; }
        if (!ok) return false;
    }
    return true;
}

static double cpu() { return (double)clock() / CLOCKS_PER_SEC; }
static U64 fact(int n) { U64 r = 1; for (int i = 2; i <= n; i++) r *= i; return r; }
static U64 mix64(U64 x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL;
    x ^= x >> 33; return x;
}

// ---------------------------------------------------------------------------
// Palabras

struct Palabra {
    int nl;
    vector<pair<int,int>> par;
    vector<M> bl;   // bloques: primero las parejas, después las sueltas
    int idx[32];    // bloque de cada letra
};

static Palabra hacerPalabra(int nl, const vector<pair<int,int>>& par) {
    Palabra w; w.nl = nl; w.par = par;
    M usado = 0;
    for (auto& p : par) {
        w.bl.push_back((1u << p.first) | (1u << p.second));
        usado |= (1u << p.first) | (1u << p.second);
    }
    for (int x = 0; x < nl; x++) if (!(usado >> x & 1)) w.bl.push_back(1u << x);
    for (int i = 0; i < 32; i++) w.idx[i] = -1;
    for (int i = 0; i < (int)w.bl.size(); i++)
        for (int x = 0; x < nl; x++) if (w.bl[i] >> x & 1) w.idx[x] = i;
    return w;
}

static void todasPalabras(int nl, int i, vector<vector<pair<int,int>>>& out) {
    vector<pair<int,int>> cur;
    function<void(int, M)> rec = [&](int start, M used) {
        if ((int)cur.size() == i) { out.push_back(cur); return; }
        for (int u = start; u < nl; u++) if (!(used >> u & 1))
            for (int v = u + 1; v < nl; v++) if (!(used >> v & 1)) {
                cur.push_back({u, v});
                rec(u + 1, used | (1u << u) | (1u << v));
                cur.pop_back();
            }
    };
    rec(0, 0);
}

static string strPar(const vector<pair<int,int>>& par) {
    string s;
    for (auto& p : par) { char b[32]; snprintf(b, sizeof b, "{%d,%d}", p.first, p.second); s += b; }
    if (s.empty()) s = "-";
    return s;
}
static string strSeq(const vector<int>& v) {
    string s;
    for (size_t i = 0; i < v.size(); i++) { if (i) s += " "; s += to_string(v[i]); }
    return s;
}
static string strDisp(const vector<M>& B) {
    string s;
    for (size_t i = 0; i < B.size(); i++) {
        if (i) s += " ";
        if (pc(B[i]) == 1) s += to_string(__builtin_ctz(B[i]));
        else { int x = __builtin_ctz(B[i]); int y = 31 - __builtin_clz(B[i]); s += "[" + to_string(x) + " " + to_string(y) + "]"; }
    }
    return s;
}

// ---------------------------------------------------------------------------
// Paso C -> B por búsqueda. Arma B bloque a bloque. Cuando el corte de B
// pasa del tamaño b al tamaño b2, ya se sabe qué prefijos de B hay de
// tamaño <= b2. Entonces se decide el prefijo C_j de C para j de b a b2-1:
// sus únicos servidores posibles son los prefijos de B de tamaño j y j+1.
// Es la definición, prefijo por prefijo. Se valida contra transLit.

struct Paso {
    int m;            // tamaño de C
    M Cpre[20];
    int Cseq[20];
    int nb;
    M bm[16];
    int bs[16];
    M gbit;           // letra nueva de C -> B
    M Bpre[24];
    bool Bhas[24];
    int ord[16];
    int cut[16];      // tamaño del prefijo de B antes del bloque de la profundidad d

    void setC(const vector<int>& C) {
        m = C.size(); Cpre[0] = 0;
        for (int j = 0; j < m; j++) { Cseq[j] = C[j]; Cpre[j + 1] = Cpre[j] | (1u << C[j]); }
    }
    void setW(const vector<M>& bl, int g) {
        nb = bl.size();
        for (int i = 0; i < nb; i++) { bm[i] = bl[i]; bs[i] = pc(bl[i]); }
        gbit = 1u << g;
    }
    void reset() {
        for (int j = 0; j < 24; j++) Bhas[j] = false;
        Bpre[0] = 0; Bhas[0] = true;
    }
    inline bool extiende(int b, int i) {
        int b2 = b + bs[i];
        M S2 = Bpre[b] | bm[i];
        if (bs[i] == 1) { Bhas[b + 1] = true; Bpre[b + 1] = S2; }
        else { Bhas[b + 1] = false; Bhas[b + 2] = true; Bpre[b + 2] = S2; }
        for (int j = b; j < b2; j++) {
            if (j > m) break;
            M Cj = Cpre[j];
            bool s = (Bhas[j] && gale(Cj, Bpre[j])) || (Bhas[j + 1] && gale(Bpre[j + 1], Cj | gbit));
            if (!s) return false;
        }
        return true;
    }
    template <class F> void dfs(int d, M used, int b, F& f) {
        if (d == nb) { f(); return; }
        for (int i = 0; i < nb; i++) if (!(used >> i & 1)) {
            if (!extiende(b, i)) continue;
            ord[d] = i; cut[d] = b;
            dfs(d + 1, used | (1u << i), b + bs[i], f);
        }
    }
    template <class F> void todas(F& f) { reset(); dfs(0, 0, 0, f); }
};

// ---------------------------------------------------------------------------
// Motor de dos pasos, propio. Arma B por búsqueda (como Paso) y lleva a la
// vez el conjunto de estados alcanzables de E. Un estado de E es un prefijo
// S de E (unión de bloques de W_c) y una marca p: p=1 si B tiene un prefijo
// de tamaño |S| que S no sirve por (i); entonces lo debe servir el prefijo
// de E de tamaño |S|+1, por (ii). Si no hay estados vivos, se poda.

struct Motor : Paso {
    int q;
    M em[16];
    int es[16];
    M lset[1 << 12];
    int szE[1 << 12];
    M gEbit;
    uint16_t fr[24][1024];
    int frn[24];
    uint16_t tmp[1024];
    uint32_t stamp[1 << 13];
    uint32_t gen = 0;
    long long nodos = 0;

    void setE(const vector<M>& bl, int g) {
        q = bl.size();
        for (int i = 0; i < q; i++) { em[i] = bl[i]; es[i] = pc(bl[i]); }
        for (int u = 0; u < (1 << q); u++) {
            M s = 0;
            for (int i = 0; i < q; i++) if (u >> i & 1) s |= em[i];
            lset[u] = s; szE[u] = pc(s);
        }
        gEbit = 1u << g;
        memset(stamp, 0, sizeof stamp); gen = 0;
    }
    inline bool transE(int u, int p, int i, int& u2, int& p2) {
        int s = szE[u];
        u2 = u | (1 << i);
        int s2 = s + es[i];
        M S2 = lset[u2];
        if (es[i] == 1) {
            if (p && !gale(S2, Bpre[s] | gEbit)) return false;
        } else {
            if (p) return false;
            if (Bhas[s + 1] && !gale(S2, Bpre[s + 1] | gEbit)) return false;
        }
        p2 = (Bhas[s2] && !gale(Bpre[s2], S2)) ? 1 : 0;
        return true;
    }
    inline void add(uint16_t* G, int& gn, int code) {
        if (stamp[code] != gen) { stamp[code] = gen; G[gn++] = (uint16_t)code; }
    }
    void update(const uint16_t* F, int fn, int b, int b2, uint16_t* G, int& gn) {
        gen++; gn = 0;
        if (b2 == b + 1) {
            for (int k = 0; k < fn; k++) { int u = F[k] >> 1; if (szE[u] == b) add(G, gn, F[k]); }
        }
        int n1s = gn;
        for (int k = 0; k < fn; k++) {
            int u = F[k] >> 1, p = F[k] & 1, s = szE[u];
            int want = (s == b) ? 1 : (s == b - 1 ? 2 : 0);
            if (!want) continue;
            for (int i = 0; i < q; i++) if (es[i] == want && !(u >> i & 1)) {
                int u2, p2;
                if (transE(u, p, i, u2, p2)) add(G, gn, (u2 << 1) | p2);
            }
        }
        int n1e = gn;
        if (b2 == b + 2) {
            for (int k = 0; k < fn; k++) {
                int u = F[k] >> 1, p = F[k] & 1;
                if (szE[u] != b) continue;
                for (int i = 0; i < q; i++) if (es[i] == 2 && !(u >> i & 1)) {
                    int u2, p2;
                    if (transE(u, p, i, u2, p2)) add(G, gn, (u2 << 1) | p2);
                }
            }
            for (int k = n1s; k < n1e; k++) {
                int u = G[k] >> 1, p = G[k] & 1;
                for (int i = 0; i < q; i++) if (es[i] == 1 && !(u >> i & 1)) {
                    int u2, p2;
                    if (transE(u, p, i, u2, p2)) add(G, gn, (u2 << 1) | p2);
                }
            }
        }
    }
    bool cadena(int d, M used, int b) {
        nodos++;
        if (d == nb) {
            int gn;
            update(fr[d], frn[d], b, b + 1, tmp, gn);
            int full = ((1 << q) - 1) << 1;
            for (int k = 0; k < gn; k++) if (tmp[k] == full) return true;
            return false;
        }
        for (int i = 0; i < nb; i++) if (!(used >> i & 1)) {
            if (!extiende(b, i)) continue;
            int b2 = b + bs[i];
            update(fr[d], frn[d], b, b2, fr[d + 1], frn[d + 1]);
            if (frn[d + 1] == 0) continue;
            ord[d] = i; cut[d] = b;
            if (cadena(d + 1, used | (1u << i), b2)) return true;
        }
        return false;
    }
    bool tieneCadena(const vector<int>& C) {
        setC(C); reset();
        fr[0][0] = 0; frn[0] = 1;
        return cadena(0, 0, 0);
    }
    // B dada: ¿tiene continuación en W_c? Mismo DP, con B fija.
    bool viva(const vector<M>& B) {
        reset();
        fr[0][0] = 0; frn[0] = 1;
        int b = 0, d = 0;
        for (M blk : B) {
            int b2 = b + pc(blk);
            M S2 = Bpre[b] | blk;
            if (pc(blk) == 1) { Bhas[b + 1] = true; Bpre[b + 1] = S2; }
            else { Bhas[b + 1] = false; Bhas[b + 2] = true; Bpre[b + 2] = S2; }
            update(fr[d], frn[d], b, b2, fr[d + 1], frn[d + 1]);
            if (frn[d + 1] == 0) return false;
            b = b2; d++;
        }
        int gn;
        update(fr[d], frn[d], b, b + 1, tmp, gn);
        int full = ((1 << q) - 1) << 1;
        for (int k = 0; k < gn; k++) if (tmp[k] == full) return true;
        return false;
    }
};

// ---------------------------------------------------------------------------
// Fuerza bruta literal: toda disposición, todo prefijo, definición de servir.
// Prefijos por tamaño: una disposición tiene a lo sumo un prefijo de cada
// tamaño. Los únicos servidores posibles de P son los prefijos de tamaño
// |P| y |P|+1. Recorrer esos dos es recorrer todos los que pueden servir.

struct PorTam { M pre[24]; bool has[24]; };
static inline void porTam(const vector<M>& seq, PorTam& T) {
    for (int s = 0; s < 24; s++) T.has[s] = false;
    M S = 0; int s = 0; T.has[0] = true; T.pre[0] = 0;
    for (M b : seq) { S |= b; s += pc(b); T.has[s] = true; T.pre[s] = S; }
}
static inline bool transPT(const PorTam& D, int Dmax, const PorTam& E, int g) {
    for (int p = 0; p <= Dmax; p++) if (D.has[p]) {
        M P = D.pre[p];
        bool ok = (E.has[p] && gale(P, E.pre[p])) || (E.has[p + 1] && gale(E.pre[p + 1], P | (1u << g)));
        if (!ok) return false;
    }
    return true;
}

// Continuaciones literales de C: toda permutación de bloques de W.
static void contLit(const vector<int>& C, const vector<M>& bl, int g, vector<vector<M>>& out) {
    vector<M> Cs; for (int x : C) Cs.push_back(1u << x);
    PorTam CT; porTam(Cs, CT);
    vector<int> p(bl.size()); iota(p.begin(), p.end(), 0);
    vector<M> B(bl.size());
    PorTam BT;
    do {
        for (size_t i = 0; i < p.size(); i++) B[i] = bl[p[i]];
        porTam(B, BT);
        if (transPT(CT, (int)C.size(), BT, g)) out.push_back(B);
    } while (next_permutation(p.begin(), p.end()));
}
// ¿B sigue en W_c? Toda permutación de los bloques de W_c.
static bool vivaLit(const vector<M>& B, const vector<M>& blE, int g, long long& pares) {
    PorTam BT; porTam(B, BT);
    int Bmax = 0; for (M x : B) Bmax += pc(x);
    vector<int> p(blE.size()); iota(p.begin(), p.end(), 0);
    vector<M> E(blE.size());
    PorTam ET;
    do {
        for (size_t i = 0; i < p.size(); i++) E[i] = blE[p[i]];
        porTam(E, ET);
        pares++;
        if (transPT(BT, Bmax, ET, g)) return true;
    } while (next_permutation(p.begin(), p.end()));
    return false;
}

// ---------------------------------------------------------------------------
// Ventanas (1,4) finales y compatibles, con la pareja {a,b} en W_{c-1}.

static void ventanas(int c, int a, int b, vector<vector<pair<int,int>>>& out) {
    int g = c - 1;
    auto en = [&](int x) { return x == a || x == b || x == g; };
    vector<pair<int,int>> cur;
    function<void(int, M)> rec = [&](int start, M used) {
        if (cur.size() == 4) {
            M cub = (1u << a) | (1u << b) | used;
            for (int x = 0; x <= c - 3; x++) if (!(cub >> x & 1)) return;
            out.push_back(cur); return;
        }
        for (int u = start; u < c; u++) if (!(used >> u & 1))
            for (int v = u + 1; v < c; v++) if (!(used >> v & 1)) {
                if (en(u) + en(v) >= 2) continue;   // comparten dos puntos con {a,b,c-1}
                cur.push_back({u, v});
                rec(u + 1, used | (1u << u) | (1u << v));
                cur.pop_back();
            }
    };
    rec(0, 0);
}

// ---------------------------------------------------------------------------
// Ayudas de pareja

struct Par {
    int c, n, a, b, k;
    M L, H, S, ab;
    void set(int c_, int a_, int b_) {
        c = c_; n = c - 2; a = a_; b = b_; k = c - 2 - a;
        L = (1u << a) - 1;
        H = 0; for (int x = a; x <= c - 3; x++) H |= 1u << x;
        S = 0; for (int x = a; x <= n; x++) if (x != a && x != b) S |= 1u << x;
        ab = (1u << a) | (1u << b);
    }
};

// Partes 1, 2 y 3 del Lema del anclaje general para un bloque [a b] tras V.
struct ChequeoLema { bool p1, p2, p3; int t; int x; };
static inline ChequeoLema chequeoLema(const Par& P, const M* Cpre, const int* Cseq, M V, int h) {
    ChequeoLema r;
    int x = Cseq[h];
    M Ch = Cpre[h];
    r.x = x;
    r.p1 = x >= P.a;
    r.p2 = ((V & P.L) == (Ch & P.L));
    M VH = V & ~P.L, CH = Ch & ~P.L;
    r.p3 = gale(CH, VH) && gale(VH | P.ab, CH | (1u << x) | (1u << P.n));
    r.t = pc(CH);
    return r;
}

static void imprimir(const char* fmt, ...) __attribute__((format(printf, 1, 2)));
static void imprimir(const char* fmt, ...) {
    va_list ap; va_start(ap, fmt); vprintf(fmt, ap); va_end(ap); fflush(stdout);
}

// σ: cambia el nombre de las letras c-3 y c-2.
static inline M sig(M x, int c) {
    M u = (x >> (c - 3)) & 1, v = (x >> (c - 2)) & 1;
    x &= ~((1u << (c - 3)) | (1u << (c - 2)));
    return x | (u << (c - 2)) | (v << (c - 3));
}
static vector<pair<int,int>> sigPalabra(const vector<pair<int,int>>& par, int c) {
    vector<pair<int,int>> r;
    for (auto p : par) {
        int x = p.first, y = p.second;
        if (x == c - 3) x = c - 2; else if (x == c - 2) x = c - 3;
        if (y == c - 3) y = c - 2; else if (y == c - 2) y = c - 3;
        if (x > y) swap(x, y);
        r.push_back({x, y});
    }
    sort(r.begin(), r.end());
    return r;
}
static U64 codigoOrden(const int* ord, int nb) {
    U64 code = 0;
    for (int d = 0; d < nb; d++) code |= (U64)ord[d] << (4 * d);
    return code;
}
static U64 codigoDisp(const vector<M>& B, const Palabra& W) {
    U64 code = 0;
    for (int d = 0; d < (int)B.size(); d++) {
        int bi = W.idx[__builtin_ctz(B[d])];
        code |= (U64)bi << (4 * d);
    }
    return code;
}
static vector<M> dispDeCodigo(U64 code, const Palabra& W) {
    vector<M> B;
    for (int d = 0; d < (int)W.bl.size(); d++) B.push_back(W.bl[(code >> (4 * d)) & 15]);
    return B;
}
static vector<M> comoLista(const vector<int>& C) { vector<M> r; for (int x : C) r.push_back(1u << x); return r; }

// ===========================================================================
// Parte validar

static void parteValidar() {
    imprimir("== validar ==\n");
    double t0 = cpu();

    // 1a. transPT (prefijos por tamaño) contra transLit (todos los prefijos).
    {
        long long pares = 0, dif = 0;
        for (int c = 6; c <= 7; c++) for (int i = 0; i <= 2; i++) {
            int n = c - 2, m = c - 2;
            vector<vector<pair<int,int>>> ws; todasPalabras(n + 1, i, ws);
            for (auto& par : ws) {
                Palabra W = hacerPalabra(n + 1, par);
                vector<int> C(m); iota(C.begin(), C.end(), 0);
                do {
                    vector<M> Cs = comoLista(C);
                    PorTam CT; porTam(Cs, CT);
                    vector<int> p(W.bl.size()); iota(p.begin(), p.end(), 0);
                    do {
                        vector<M> B; for (int j : p) B.push_back(W.bl[j]);
                        PorTam BT; porTam(B, BT);
                        bool x1 = transLit(Cs, B, n), x2 = transPT(CT, m, BT, n);
                        pares++; if (x1 != x2) dif++;
                    } while (next_permutation(p.begin(), p.end()));
                } while (next_permutation(C.begin(), C.end()));
            }
        }
        imprimir("validar.1a transPT contra transLit, c=6 y 7, i=0..2: pares (C,B)=%lld diferencias=%lld\n", pares, dif);
    }

    // 1b. Paso por búsqueda contra la definición literal.
    for (int c = 6; c <= 8; c++) for (int i = 1; i <= 2; i++) {
        int n = c - 2, m = c - 2;
        vector<vector<pair<int,int>>> ws; todasPalabras(n + 1, i, ws);
        long long tot = 0, dif = 0, pares = 0;
        for (auto& par : ws) {
            Palabra W = hacerPalabra(n + 1, par);
            Paso ps; ps.setW(W.bl, n);
            vector<int> C(m); iota(C.begin(), C.end(), 0);
            do {
                ps.setC(C);
                vector<U64> a1;
                auto f = [&]() { a1.push_back(codigoOrden(ps.ord, ps.nb)); };
                ps.todas(f);
                vector<vector<M>> lit; contLit(C, W.bl, n, lit);
                vector<U64> a2;
                for (auto& B : lit) a2.push_back(codigoDisp(B, W));
                sort(a1.begin(), a1.end()); sort(a2.begin(), a2.end());
                if (a1 != a2) dif++;
                tot += a1.size(); pares++;
            } while (next_permutation(C.begin(), C.end()));
        }
        imprimir("validar.1b c=%d i=%d palabras=%zu pares(palabra,lista)=%lld continuaciones=%lld diferencias=%lld\n",
                 c, i, ws.size(), pares, tot, dif);
    }

    // 2. Cuenta de ventanas (1,4) finales.
    for (int c = 8; c <= 12; c++) {
        long long tot = 0;
        string det;
        for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= c - 2; b++) {
            vector<vector<pair<int,int>>> V; ventanas(c, a, b, V);
            tot += V.size();
            if (a >= c - 5 && V.size()) { char s[64]; snprintf(s, sizeof s, " {%d,%d}:%zu", a, b, V.size()); det += s; }
        }
        imprimir("validar.2 c=%d ventanas (1,4) finales=%lld; parejas con k<=3:%s\n", c, tot, det.c_str());
    }

    // 3. Motor contra la definición literal.
    {
        long long casos = 0, dif = 0, difViva = 0, bs = 0, paresE = 0;
        for (int c = 8; c <= 10; c++) {
            int n = c - 2, m = c - 2;
            vector<array<int,2>> ps; vector<vector<pair<int,int>>> VV;
            for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= c - 2; b++) {
                vector<vector<pair<int,int>>> V; ventanas(c, a, b, V);
                for (auto& v : V) { ps.push_back({a, b}); VV.push_back(v); }
            }
            mt19937_64 rng(12345 + c);
            int muestras = (c == 8) ? 0 : (c == 9 ? 400 : 30);
            vector<pair<int,vector<int>>> lista;
            if (c == 8) {
                for (size_t w = 0; w < VV.size(); w += 21) {
                    vector<int> C(m); iota(C.begin(), C.end(), 0);
                    do { lista.push_back({(int)w, C}); } while (next_permutation(C.begin(), C.end()));
                }
            } else {
                for (int s = 0; s < muestras; s++) {
                    int w = rng() % VV.size();
                    vector<int> C(m); iota(C.begin(), C.end(), 0);
                    shuffle(C.begin(), C.end(), rng);
                    lista.push_back({w, C});
                }
            }
            Motor* mo = new Motor();
            for (auto& it : lista) {
                int w = it.first; const vector<int>& C = it.second;
                Palabra W1 = hacerPalabra(n + 1, {{ps[w][0], ps[w][1]}});
                Palabra W2 = hacerPalabra(c, VV[w]);
                mo->setW(W1.bl, n); mo->setE(W2.bl, c - 1);
                bool x1 = mo->tieneCadena(C);
                vector<vector<M>> lit; contLit(C, W1.bl, n, lit);
                bool x2 = false;
                for (auto& B : lit) {
                    bool vl = vivaLit(B, W2.bl, c - 1, paresE);
                    bool vm = mo->viva(B);
                    bs++; if (vl != vm) difViva++;
                    if (vl) x2 = true;
                }
                casos++; if (x1 != x2) dif++;
            }
            delete mo;
            imprimir("validar.3 c=%d casos (ventana,lista)=%zu\n", c, lista.size());
        }
        imprimir("validar.3 motor contra literal: casos=%lld diferencias=%lld; B revisadas=%lld diferencias en viva=%lld; pares (B,E) literales=%lld\n",
                 casos, dif, bs, difViva, paresE);
    }

    // 4. Cuentas publicadas de La cima en cuatro ternas, §4.2, con c=8.
    {
        int c = 8, n = c - 2, m = c - 2;
        long long vent = 0, conFalla = 0, fallas = 0;
        string det;
        Motor* mo = new Motor();
        for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= c - 2; b++) {
            vector<vector<pair<int,int>>> V; ventanas(c, a, b, V);
            Palabra W1 = hacerPalabra(n + 1, {{a, b}});
            Paso pz; pz.setW(W1.bl, n);
            long long cf = 0;
            for (auto& v : V) {
                Palabra W2 = hacerPalabra(c, v);
                mo->setW(W1.bl, n); mo->setE(W2.bl, c - 1);
                long long f = 0;
                vector<int> C(m); iota(C.begin(), C.end(), 0);
                do {
                    if (mo->tieneCadena(C)) continue;
                    pz.setC(C); long long k = 0; auto g = [&]() { k++; }; pz.todas(g);
                    if (k > 0) f++;
                } while (next_permutation(C.begin(), C.end()));
                vent++; fallas += f; if (f) { conFalla++; cf++; }
            }
            if (cf) { char s[64]; snprintf(s, sizeof s, " {%d,%d}:%lld/%zu", a, b, cf, V.size()); det += s; }
        }
        delete mo;
        imprimir("validar.4 c=8 (1,4): ventanas=%lld con falla=%lld fallas=%lld; por pareja:%s\n", vent, conFalla, fallas, det.c_str());
    }
    imprimir("validar: procesador %.2f s\n", cpu() - t0);
}


// ===========================================================================
// Parte uno: una pareja en W_{c-1}, c de 6 a 9.

struct ClaseRes { long clases = 0, conU = 0, conUA = 0; vector<bool> patronOk; };

static void analizarClases(int c, const Par& P, vector<vector<uint32_t>>& SC, ClaseRes& R) {
    int m = c - 2, a = P.a, k = P.k;
    vector<int> C(m); iota(C.begin(), C.end(), 0);
    map<U64, vector<int>> clase;
    map<U64, int> idxLista;
    int li = 0;
    do {
        U64 kp = 0, kt = 0; int nh = 0;
        for (int x : C) { if (x >= a) { kp = kp * 16 + x; nh++; } else kt |= (U64)nh << (4 * x); }
        clase[(kp << 32) | kt].push_back(li);
        U64 lc = 0; for (int x : C) lc = lc * 16 + x;
        idxLista[lc] = li;
        li++;
    } while (next_permutation(C.begin(), C.end()));
    for (auto& v : SC) sort(v.begin(), v.end());
    int np = 1 << (k + 1);
    R.patronOk.assign(np, true);
    auto cuenta = [](const vector<uint32_t>& v, int t) { long r = 0; for (auto x : v) if ((int)(x >> 28) == t) r++; return r; };
    for (auto& kv : clase) {
        const vector<int>& ls = kv.second;
        R.clases++;
        vector<uint32_t> U;
        for (int l : ls) U.insert(U.end(), SC[l].begin(), SC[l].end());
        sort(U.begin(), U.end()); U.erase(unique(U.begin(), U.end()), U.end());
        bool u = false;
        for (int l : ls) if (SC[l].size() == U.size()) { u = true; break; }
        if (u) R.conU++;
        bool ua = true;
        for (int t = 0; t < k && ua; t++) {
            long ut = cuenta(U, t);
            if (ut == 0) continue;
            bool ok = false;
            for (int l : ls) if (cuenta(SC[l], t) == ut) { ok = true; break; }
            if (!ok) ua = false;
        }
        if (ua) R.conUA++;
        U64 kp = kv.first >> 32, kt = kv.first & 0xffffffffULL;
        vector<int> pi; for (int i = 0; i < k; i++) pi.push_back((kp >> (4 * (k - 1 - i))) & 15);
        vector<vector<int>> tr(k + 1);
        for (int x = 0; x < a; x++) tr[(kt >> (4 * x)) & 15].push_back(x);
        for (int p = 0; p < np; p++) {
            if (!R.patronOk[p]) continue;
            vector<int> lst;
            for (int j = 0; j <= k; j++) {
                vector<int> v = tr[j];
                if (p >> j & 1) sort(v.rbegin(), v.rend()); else sort(v.begin(), v.end());
                lst.insert(lst.end(), v.begin(), v.end());
                if (j < k) lst.push_back(pi[j]);
            }
            U64 lc = 0; for (int x : lst) lc = lc * 16 + x;
            int l = idxLista[lc];
            if (SC[l].size() != U.size()) R.patronOk[p] = false;
        }
    }
}

// Contraejemplo del §8.2: c=8, W_7={4,5}, clase «5, 0 1 2 3 en cualquier orden, 4».
static void contraejemplo82(vector<vector<uint32_t>>& SC) {
    int m = 6;
    vector<int> C(m); iota(C.begin(), C.end(), 0);
    vector<int> ls; vector<vector<int>> listas;
    int li = 0;
    do {
        if (C[0] == 5 && C[5] == 4) { ls.push_back(li); listas.push_back(C); }
        li++;
    } while (next_permutation(C.begin(), C.end()));
    vector<uint32_t> U;
    for (int l : ls) U.insert(U.end(), SC[l].begin(), SC[l].end());
    sort(U.begin(), U.end()); U.erase(unique(U.begin(), U.end()), U.end());
    auto cuenta = [](const vector<uint32_t>& v, int t) { long r = 0; for (auto x : v) if ((int)(x >> 28) == t) r++; return r; };
    long u0 = cuenta(U, 0), u1 = cuenta(U, 1);
    int univ = 0; string uni0, uni1;
    for (size_t j = 0; j < ls.size(); j++) {
        int l = ls[j];
        if (SC[l].size() == U.size()) univ++;
        if (cuenta(SC[l], 0) == u0) uni0 += " [" + strSeq(listas[j]) + "]";
        if (cuenta(SC[l], 1) == u1) uni1 += " [" + strSeq(listas[j]) + "]";
    }
    imprimir("contraejemplo 8.2: c=8 {4,5}, clase 5 * 4: listas=%zu universales=%d; union ancla0=%ld ancla1=%ld\n", ls.size(), univ, u0, u1);
    imprimir("  universales con ancla 0:%s\n  universales con ancla 1:%s\n", uni0.c_str(), uni1.c_str());
}

static void parteUno() {
    imprimir("== uno: una pareja en W_{c-1}, c de 6 a 9 ==\n");
    for (int c = 6; c <= 9; c++) {
        double t0 = cpu();
        int n = c - 2, m = c - 2;
        vector<vector<pair<int,int>>> ws; todasPalabras(n + 1, 1, ws);
        map<vector<pair<int,int>>, int> idxW;
        for (size_t w = 0; w < ws.size(); w++) idxW[ws[w]] = w;
        int NL = fact(m);
        vector<uint32_t> cnt(ws.size() * NL);
        vector<U64> hP(ws.size() * NL), hS(ws.size() * NL);
        long long totCont = 0, totPares = 0, totViol = 0, canjeLit = 0, canjeLitDif = 0;
        long long listasSinCont = 0, listasSinTodas = 0;
        bool simetria = true;
        for (size_t w = 0; w < ws.size(); w++) {
            int a = ws[w][0].first, b = ws[w][0].second;
            Par P; P.set(c, a, b);
            Palabra W = hacerPalabra(n + 1, ws[w]);
            Paso ps; ps.setW(W.bl, n);
            vector<long long> porT(P.k, 0);
            long long viol = 0, r1 = 0, r5 = 0, r6 = 0, tern = 0, sinT = 0;
            bool clases = (a >= 2);
            vector<vector<uint32_t>> SC; if (clases) SC.resize(NL);
            vector<int> C(m); iota(C.begin(), C.end(), 0);
            int li = 0;
            do {
                ps.setC(C);
                uint32_t cl = 0; U64 hp = 0, hs = 0; int usadas = 0;
                vector<M> Cs; PorTam CT;
                if (c <= 8) { Cs = comoLista(C); porTam(Cs, CT); }
                auto f = [&]() {
                    int d0 = 0; while (ps.ord[d0] != 0) d0++;
                    int h = ps.cut[d0]; M V = ps.Bpre[h];
                    ChequeoLema r = chequeoLema(P, ps.Cpre, ps.Cseq, V, h);
                    if (!(r.p1 && r.p2 && r.p3)) viol++;
                    porT[r.t]++; usadas |= 1 << r.t;
                    if (r.x != a && r.x != b) r1++;
                    if (r.x != a) r5++;
                    if (V != ps.Cpre[h]) r6++;
                    cl++;
                    U64 x1 = 0, x2 = 0;
                    for (int d = 0; d < ps.nb; d++) {
                        M bk = ps.bm[ps.ord[d]];
                        x1 = x1 * 0x9E3779B97F4A7C15ULL + bk + 1;
                        x2 = x2 * 0x9E3779B97F4A7C15ULL + sig(bk, c) + 1;
                    }
                    hp += mix64(x1); hs += mix64(x2);
                    if (clases) SC[li].push_back((uint32_t)codigoOrden(ps.ord, ps.nb) | ((uint32_t)r.t << 28));
                    if (c <= 8) {
                        vector<M> sB; for (int d = 0; d < ps.nb; d++) sB.push_back(sig(ps.bm[ps.ord[d]], c));
                        PorTam BT; porTam(sB, BT);
                        canjeLit++; if (!transPT(CT, m, BT, n)) canjeLitDif++;
                    }
                };
                ps.todas(f);
                cnt[w * NL + li] = cl; hP[w * NL + li] = hp; hS[w * NL + li] = hs;
                if (cl == 0) listasSinCont++;
                if (usadas != (1 << P.k) - 1) { listasSinTodas++; sinT++; }
                tern += cl;
                li++;
            } while (next_permutation(C.begin(), C.end()));
            bool sim = true;
            for (int t = 0; t < P.k; t++) if (porT[t] != porT[P.k - 1 - t]) sim = false;
            if (!sim) simetria = false;
            string sT; for (int t = 0; t < P.k; t++) { if (t) sT += ","; sT += to_string(porT[t]); }
            imprimir("uno c=%d {%d,%d} k=%d ternas=%lld por ancla: %s simetrica=%s violaciones=%lld listas sin las k anclas=%lld regla1=%lld regla5=%lld regla6=%lld\n",
                     c, a, b, P.k, tern, sT.c_str(), sim ? "si" : "no", viol, sinT, r1, r5, r6);
            if (clases) {
                ClaseRes CR; analizarClases(c, P, SC, CR);
                int pats = 0; for (bool x : CR.patronOk) if (x) pats++;
                imprimir("clases c=%d {%d,%d} k=%d: clases=%ld con lista universal=%ld con lista universal por ancla=%ld; patrones universales en toda clase=%d de %zu\n",
                         c, a, b, P.k, CR.clases, CR.conU, CR.conUA, pats, CR.patronOk.size());
                if (c == 8 && a == 4 && b == 5) contraejemplo82(SC);
            } else {
                imprimir("clases c=%d {%d,%d} k=%d: a<=1, cada clase tiene una sola lista\n", c, a, b, P.k);
            }
            totCont += tern; totPares += NL; totViol += viol;
        }
        long long difC = 0;
        for (size_t w = 0; w < ws.size(); w++) {
            int w2 = idxW[sigPalabra(ws[w], c)];
            for (int li = 0; li < NL; li++)
                if (cnt[w * NL + li] != cnt[w2 * NL + li] || hS[w * NL + li] != hP[w2 * NL + li]) difC++;
        }
        imprimir("uno c=%d: palabras=%zu pares(palabra,lista)=%lld continuaciones=%lld violaciones del lema=%lld listas sin continuacion=%lld listas sin las k anclas=%lld anclas simetricas=%s\n",
                 c, ws.size(), totPares, totCont, totViol, listasSinCont, listasSinTodas, simetria ? "si" : "no");
        imprimir("uno c=%d: canje, (palabra,lista) con diferencias de cuenta o huella=%lld; canje literal C->sigma(B): %lld revisadas, %lld fallas; procesador %.2f s\n",
                 c, difC, canjeLit, canjeLitDif, cpu() - t0);
    }
}

// Una pareja, c=10, tres palabras.
static void parteUno10() {
    imprimir("== uno10: una pareja, c=10 ==\n");
    int c = 10, n = 8, m = 8;
    int pares[3][2] = {{6, 8}, {5, 6}, {2, 8}};
    for (auto& pr : pares) {
        double t0 = cpu();
        int a = pr[0], b = pr[1];
        Par P; P.set(c, a, b);
        Palabra W = hacerPalabra(n + 1, {{a, b}});
        Paso ps; ps.setW(W.bl, n);
        vector<long long> porT(P.k, 0);
        long long viol = 0, tern = 0, sinCont = 0, sinT = 0;
        vector<int> C(m); iota(C.begin(), C.end(), 0);
        do {
            ps.setC(C);
            long long cl = 0; int usadas = 0;
            auto f = [&]() {
                int d0 = 0; while (ps.ord[d0] != 0) d0++;
                int h = ps.cut[d0]; M V = ps.Bpre[h];
                ChequeoLema r = chequeoLema(P, ps.Cpre, ps.Cseq, V, h);
                if (!(r.p1 && r.p2 && r.p3)) viol++;
                porT[r.t]++; usadas |= 1 << r.t; cl++;
            };
            ps.todas(f);
            if (!cl) sinCont++;
            if (usadas != (1 << P.k) - 1) sinT++;
            tern += cl;
        } while (next_permutation(C.begin(), C.end()));
        string sT; for (int t = 0; t < P.k; t++) { if (t) sT += ","; sT += to_string(porT[t]); }
        imprimir("uno10 {%d,%d} k=%d ternas=%lld por ancla: %s violaciones=%lld listas sin continuacion=%lld listas sin las k anclas=%lld procesador %.2f s\n",
                 a, b, P.k, tern, sT.c_str(), viol, sinCont, sinT, cpu() - t0);
    }
}

// ===========================================================================
// Parte varias: dos y tres parejas.

static void parteVarias() {
    imprimir("== varias: dos y tres parejas ==\n");
    int casos[6][2] = {{6, 2}, {7, 2}, {8, 2}, {9, 2}, {7, 3}, {8, 3}};
    for (auto& cs : casos) {
        int c = cs[0], i = cs[1];
        double t0 = cpu();
        int n = c - 2, m = c - 2;
        vector<vector<pair<int,int>>> ws; todasPalabras(n + 1, i, ws);
        map<vector<pair<int,int>>, int> idxW;
        for (size_t w = 0; w < ws.size(); w++) idxW[ws[w]] = w;
        int NL = fact(m);
        vector<uint32_t> cnt(ws.size() * NL);
        vector<U64> hP(ws.size() * NL), hS(ws.size() * NL);
        long long ternas = 0, viol = 0, simMal = 0;
        long long l56 = 0, l56c = 0, l56u = 0;
        map<pair<int,int>, array<long long,3>> r7;
        for (size_t w = 0; w < ws.size(); w++) {
            Palabra W = hacerPalabra(n + 1, ws[w]);
            int np = ws[w].size();
            vector<Par> Ps(np);
            for (int p = 0; p < np; p++) Ps[p].set(c, ws[w][p].first, ws[w][p].second);
            int hv = 0; for (int p = 0; p < np; p++) if (ws[w][p].first > ws[w][hv].first) hv = p;
            vector<vector<long long>> porT(np);
            for (int p = 0; p < np; p++) porT[p].assign(Ps[p].k, 0);
            bool es56 = (c == 9 && i == 2 && ws[w][hv] == make_pair(5, 6));
            auto& R7 = r7[ws[w][hv]]; R7[0]++;
            Paso ps; ps.setW(W.bl, n);
            vector<int> C(m); iota(C.begin(), C.end(), 0);
            int li = 0;
            do {
                ps.setC(C);
                uint32_t cl = 0; U64 hp = 0, hs = 0; int u56 = 0;
                auto f = [&]() {
                    for (int p = 0; p < np; p++) {
                        int d0 = 0; while (ps.ord[d0] != p) d0++;
                        int h = ps.cut[d0]; M V = ps.Bpre[h];
                        ChequeoLema r = chequeoLema(Ps[p], ps.Cpre, ps.Cseq, V, h);
                        if (!(r.p1 && r.p2 && r.p3)) viol++;
                        porT[p][r.t]++;
                        if (p == hv) {
                            R7[1]++;
                            if (r.x != Ps[p].a && r.x != Ps[p].b) R7[2]++;
                            if (es56) u56 |= 1 << r.t;
                        }
                    }
                    cl++;
                    U64 x1 = 0, x2 = 0;
                    for (int d = 0; d < ps.nb; d++) {
                        M bk = ps.bm[ps.ord[d]];
                        x1 = x1 * 0x9E3779B97F4A7C15ULL + bk + 1;
                        x2 = x2 * 0x9E3779B97F4A7C15ULL + sig(bk, c) + 1;
                    }
                    hp += mix64(x1); hs += mix64(x2);
                };
                ps.todas(f);
                cnt[w * NL + li] = cl; hP[w * NL + li] = hp; hS[w * NL + li] = hs;
                if (es56) { l56++; if (cl) { l56c++; if (pc(u56) == 1) l56u++; } }
                ternas += (long long)cl * np;
                li++;
            } while (next_permutation(C.begin(), C.end()));
            for (int p = 0; p < np; p++)
                for (int t = 0; t < Ps[p].k; t++) if (porT[p][t] != porT[p][Ps[p].k - 1 - t]) { simMal++; break; }
        }
        long long difC = 0;
        for (size_t w = 0; w < ws.size(); w++) {
            int w2 = idxW[sigPalabra(ws[w], c)];
            for (int li = 0; li < NL; li++)
                if (cnt[w * NL + li] != cnt[w2 * NL + li] || hS[w * NL + li] != hP[w2 * NL + li]) difC++;
        }
        imprimir("varias c=%d i=%d: palabras=%zu ternas=%lld violaciones del lema=%lld (palabra,pareja) sin simetria de anclas=%lld; canje: (palabra,lista) con diferencias=%lld; procesador %.2f s\n",
                 c, i, ws.size(), ternas, viol, simMal, difC, cpu() - t0);
        if (c == 9 && i == 2) {
            imprimir("varias c=9 i=2, {5,6} mas pesada: pares (palabra,lista)=%lld con continuacion=%lld con una sola ancla de {5,6}=%lld\n", l56, l56c, l56u);
            string s1, s0;
            for (auto& kv : r7) {
                char b[96];
                snprintf(b, sizeof b, " {%d,%d}:%lld/%lld", kv.first.first, kv.first.second, kv.second[2], kv.second[1]);
                if (kv.second[2]) s1 += b; else s0 += b;
            }
            imprimir("regla 7, c=9 i=2, pareja mas pesada: violaciones/ternas.\n  con violaciones:%s\n  sin violaciones:%s\n", s1.c_str(), s0.c_str());
        }
    }
}

// ===========================================================================
// Parte equiv: reglas forzadas (i) y (ii) contra partes 1, 2 y 3, en toda (C,B).

static void parteEquiv() {
    imprimir("== equiv ==\n");
    double t0 = cpu();
    for (int c = 6; c <= 8; c++) for (int i = 1; i <= 2; i++) {
        int n = c - 2, m = c - 2;
        vector<vector<pair<int,int>>> ws; todasPalabras(n + 1, i, ws);
        long long tot = 0, dif = 0, cumplen = 0;
        for (auto& par : ws) {
            Palabra W = hacerPalabra(n + 1, par);
            int np = par.size();
            vector<Par> Ps(np); for (int p = 0; p < np; p++) Ps[p].set(c, par[p].first, par[p].second);
            vector<int> C(m); iota(C.begin(), C.end(), 0);
            M Cpre[20]; int Cseq[20];
            do {
                Cpre[0] = 0; for (int j = 0; j < m; j++) { Cseq[j] = C[j]; Cpre[j + 1] = Cpre[j] | (1u << C[j]); }
                vector<int> p(W.bl.size()); iota(p.begin(), p.end(), 0);
                do {
                    M S = 0; int s = 0;
                    for (int d = 0; d < (int)p.size(); d++) {
                        int bi = p[d];
                        if (bi < np) {
                            const Par& P = Ps[bi];
                            int h = s; M V = S;
                            bool fi = gale(Cpre[h], V);
                            bool fii = gale(V | P.ab, Cpre[h + 1] | (1u << n));
                            ChequeoLema r = chequeoLema(P, Cpre, Cseq, V, h);
                            bool lem = r.p1 && r.p2 && r.p3;
                            tot++; if ((fi && fii) != lem) dif++; if (fi && fii) cumplen++;
                        }
                        S |= W.bl[bi]; s += pc(W.bl[bi]);
                    }
                } while (next_permutation(p.begin(), p.end()));
            } while (next_permutation(C.begin(), C.end()));
        }
        imprimir("equiv c=%d i=%d: (C,B,pareja)=%lld cumplen las reglas forzadas=%lld diferencias con partes 1-3=%lld\n", c, i, tot, cumplen, dif);
    }
    imprimir("equiv: procesador %.2f s\n", cpu() - t0);
}

// ===========================================================================
// Parte ancla: la construcción de la prueba de la Proposición de cada ancla.

static vector<M> construirAncla(const vector<int>& C, const Par& P, int t) {
    int a = P.a, b = P.b, n = P.n;
    vector<int> h; for (int x : C) if (x >= a) h.push_back(x);
    M Ht = 0; for (int i = 0; i < t; i++) Ht |= 1u << h[i];
    bool aIn = Ht >> a & 1, bIn = (b <= P.c - 3) && (Ht >> b & 1);
    int ht1 = h[t];
    int cambio[32]; for (int i = 0; i < 32; i++) cambio[i] = i;
    if (aIn && !bIn) cambio[a] = (b == ht1) ? n : ht1;
    else if (!aIn && bIn) cambio[b] = n;
    else if (aIn && bIn) {
        int pa = find(C.begin(), C.end(), a) - C.begin(), pb = find(C.begin(), C.end(), b) - C.begin();
        if (pa < pb) { cambio[a] = n; cambio[b] = ht1; } else { cambio[b] = n; cambio[a] = ht1; }
    }
    M Gt = 0; for (int i = 0; i < t; i++) Gt |= 1u << cambio[h[i]];
    M Gt1 = Gt | P.ab;
    M Ustar = (P.H | (1u << n)) & ~Ht;
    M D = Gt1 & ~Ht;
    M rest = Ustar & ~D;
    vector<int> rv; for (int x = 0; x <= n; x++) if (rest >> x & 1) rv.push_back(x);
    vector<M> B; int hi = 0, ri = 0;
    for (int x : C) {
        if (x < a) { B.push_back(1u << x); continue; }
        if (hi < t) B.push_back(1u << cambio[h[hi]]);
        else if (hi == t) B.push_back(P.ab);
        else B.push_back(1u << rv[ri++]);
        hi++;
    }
    return B;
}

static void parteAncla() {
    imprimir("== ancla ==\n");
    for (int c = 6; c <= 12; c++) {
        double t0 = cpu();
        int n = c - 2, m = c - 2;
        long long casos = 0, fallas = 0, malAncla = 0, malForma = 0;
        mt19937_64 rng(777 + c);
        for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= n; b++) {
            Par P; P.set(c, a, b);
            vector<vector<int>> listas;
            if (c <= 10) {
                vector<int> C(m); iota(C.begin(), C.end(), 0);
                do { listas.push_back(C); } while (next_permutation(C.begin(), C.end()));
            } else {
                for (int s = 0; s < 3000; s++) { vector<int> C(m); iota(C.begin(), C.end(), 0); shuffle(C.begin(), C.end(), rng); listas.push_back(C); }
            }
            for (auto& C : listas) {
                vector<M> Cs = comoLista(C); PorTam CT; porTam(Cs, CT);
                for (int t = 0; t < P.k; t++) {
                    vector<M> B = construirAncla(C, P, t);
                    casos++;
                    M tot = 0; int nbl = 0; for (M x : B) { if (tot & x) malForma++; tot |= x; nbl++; }
                    if (tot != (1u << (n + 1)) - 1) malForma++;
                    PorTam BT; porTam(B, BT);
                    if (!transPT(CT, m, BT, n)) { fallas++; continue; }
                    M V = 0; int h = 0; for (M x : B) { if (x == P.ab) break; V |= x; h++; }
                    if (pc(Cs.size() ? CT.pre[h] & P.H : 0) != t) malAncla++;
                }
            }
        }
        imprimir("ancla c=%d (%s): construcciones=%lld no son transicion=%lld ancla distinta=%lld forma mala=%lld procesador %.2f s\n",
                 c, c <= 10 ? "toda lista" : "3000 listas al azar por pareja", casos, fallas, malAncla, malForma, cpu() - t0);
    }
}

// ===========================================================================
// Parte corolario: Corolario de las pesadas juntas.

// Conjunto de la parte 4: X [a b] Y, con V_H ⊆ S de t letras,
// H_t ⪯ V_H y V_H ∪ {a,b} ⪯ H_{t+1} ∪ {n}; X orden de T ∪ V_H; Y orden del resto.
static void formaExplicita(const Par& P, M T, const vector<int>& pi, const Palabra& W,
                           vector<U64>& out, vector<int>& adm, vector<vector<M>>* admSets) {
    int n = P.n;
    adm.assign(P.k, 0);
    if (admSets) admSets->assign(P.k, {});
    vector<int> Sl; for (int x = 0; x <= n; x++) if (P.S >> x & 1) Sl.push_back(x);
    int ns = Sl.size();
    M todo = (1u << (n + 1)) - 1;
    for (int t = 0; t < P.k; t++) {
        M Ht = 0; for (int i = 0; i < t; i++) Ht |= 1u << pi[i];
        M Ht1 = Ht | (1u << pi[t]);
        for (int sub = 0; sub < (1 << ns); sub++) if (pc(sub) == t) {
            M VH = 0; for (int j = 0; j < ns; j++) if (sub >> j & 1) VH |= 1u << Sl[j];
            if (!gale(Ht, VH)) continue;
            if (!gale(VH | P.ab, Ht1 | (1u << n))) continue;
            adm[t]++;
            if (admSets) (*admSets)[t].push_back(VH);
            M X = T | VH, Y = todo & ~X & ~P.ab;
            vector<int> xs, ys;
            for (int x = 0; x <= n; x++) { if (X >> x & 1) xs.push_back(W.idx[x]); if (Y >> x & 1) ys.push_back(W.idx[x]); }
            sort(xs.begin(), xs.end());
            do {
                sort(ys.begin(), ys.end());
                do {
                    U64 code = 0; int d = 0;
                    for (int v : xs) code |= (U64)v << (4 * d++);
                    code |= (U64)W.idx[P.a] << (4 * d++);
                    for (int v : ys) code |= (U64)v << (4 * d++);
                    out.push_back(code);
                } while (next_permutation(ys.begin(), ys.end()));
            } while (next_permutation(xs.begin(), xs.end()));
        }
    }
    sort(out.begin(), out.end());
}

static long long binom(int n, int k) { if (k < 0 || k > n) return 0; long long r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }

static string strVH(M x) {
    string s = "{";
    bool pr = true;
    for (int i = 0; i < 32; i++) if (x >> i & 1) { if (!pr) s += ","; s += to_string(i); pr = false; }
    return s + "}";
}

static void parteCorolario() {
    imprimir("== corolario ==\n");
    vector<array<int,3>> lista;
    for (int c = 6; c <= 9; c++) for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= c - 2; b++) lista.push_back({c, a, b});
    int p10[6][2] = {{5, 6}, {5, 7}, {5, 8}, {6, 7}, {6, 8}, {4, 5}};
    for (auto& p : p10) lista.push_back({10, p[0], p[1]});

    long long totViol1 = 0, totViol3 = 0, totListas3 = 0, totMal4 = 0, totIncl = 0, totP2 = 0, totP2dif = 0;
    for (auto& e : lista) {
        double t0 = cpu();
        int c = e[0], a = e[1], b = e[2], n = c - 2;
        Par P; P.set(c, a, b);
        int k = P.k;
        Palabra W = hacerPalabra(n + 1, {{a, b}});
        Paso ps; ps.setW(W.bl, n);
        vector<int> H; for (int x = a; x <= c - 3; x++) H.push_back(x);
        long long nR = 0, viol1 = 0, viol3 = 0, listas3 = 0, iguales = 0, distintos = 0, noIncl = 0;
        long long particiones = 0, conDep = 0, conUnion = 0, conPiStar = 0;
        bool aplica5 = (k <= 2) || (k == 3 && b == a + 1);
        bool p5ok = true;
        long long p2 = 0, p2dif = 0;
        long long formaTot = 0, realTot = 0;
        map<string, string> tabla53;   // π -> V_H admisibles con t=1
        bool esPiStar = (k == 3 && (b == c - 3 || b == c - 2));
        bool hacerP3 = true; int maxP3 = (c <= 9) ? 1 << 30 : 0;
        // c=10: muestra de listas para la parte 3
        vector<pair<int,int>> muestra10;
        for (M T = 0; T < (1u << a); T++) {
            vector<int> Tu, Tpd;
            for (int x = 0; x < a; x++) if (T >> x & 1) Tu.push_back(x); else Tpd.push_back(x);
            reverse(Tpd.begin(), Tpd.end());
            vector<vector<U64>> SR; vector<vector<int>> pis;
            vector<int> pi = H;
            do {
                vector<int> R = Tu; R.insert(R.end(), pi.begin(), pi.end()); R.insert(R.end(), Tpd.begin(), Tpd.end());
                ps.setC(R);
                vector<U64> s;
                auto f = [&]() {
                    s.push_back(codigoOrden(ps.ord, ps.nb));
                    int d0 = 0; while (ps.ord[d0] != 0) d0++;
                    M V = ps.Bpre[ps.cut[d0]];
                    if ((V & P.L) != T) viol1++;
                };
                ps.todas(f);
                sort(s.begin(), s.end());
                vector<U64> fe; vector<int> adm; vector<vector<M>> admS;
                formaExplicita(P, T, pi, W, fe, adm, &admS);
                formaTot += fe.size(); realTot += s.size();
                if (fe == s) iguales++; else distintos++;
                if (!includes(fe.begin(), fe.end(), s.begin(), s.end())) noIncl++;
                if (aplica5) for (int t = 0; t < k; t++) if (adm[t] != binom(k - 1, t)) p5ok = false;
                if (k == 3 && T == 0 && (b - a >= 2)) {
                    string key = strSeq(pi), val;
                    for (int t = 0; t < 3; t++) {
                        val += " t=" + to_string(t) + ":";
                        if (admS[t].empty()) val += " nada";
                        for (M v : admS[t]) val += " " + strVH(v);
                    }
                    tabla53[key] = val;
                }
                SR.push_back(s); pis.push_back(pi);
                nR++;
            } while (next_permutation(pi.begin(), pi.end()));
            particiones++;
            bool dep = false; for (auto& s : SR) if (s != SR[0]) dep = true;
            if (dep) conDep++;
            vector<U64> U; for (auto& s : SR) U.insert(U.end(), s.begin(), s.end());
            sort(U.begin(), U.end()); U.erase(unique(U.begin(), U.end()), U.end());
            bool un = false; for (auto& s : SR) if (s.size() == U.size()) un = true;
            if (un) conUnion++;
            if (esPiStar) {
                for (size_t j = 0; j < pis.size(); j++) if (pis[j][1] == c - 3 && SR[j].size() == U.size()) conPiStar++;
            }
            // parte 3: toda lista de la familia tiene sus continuaciones en las de R
            if (hacerP3) {
                for (size_t j = 0; j < pis.size(); j++) {
                    vector<int> Ta = Tu, Tb = Tpd;
                    sort(Ta.begin(), Ta.end());
                    do {
                        sort(Tb.begin(), Tb.end());
                        do {
                            vector<int> C = Ta; C.insert(C.end(), pis[j].begin(), pis[j].end()); C.insert(C.end(), Tb.begin(), Tb.end());
                            ps.setC(C);
                            listas3++;
                            const vector<U64>& sr = SR[j];
                            auto g = [&]() {
                                U64 code = codigoOrden(ps.ord, ps.nb);
                                if (!binary_search(sr.begin(), sr.end(), code)) viol3++;
                                int d0 = 0; while (ps.ord[d0] != 0) d0++;
                                M V = ps.Bpre[ps.cut[d0]];
                                if ((V & P.L) != T) viol1++;
                            };
                            ps.todas(g);
                        } while (next_permutation(Tb.begin(), Tb.end()));
                    } while (next_permutation(Ta.begin(), Ta.end()));
                }
            }
            // parte 2: R -> B si y solo si B sirve a T ∪ H_i, 1 <= i <= k-1 (toda B con X ∩ L = T)
            if (c <= 8 || (c == 9 && a >= 2)) {
                for (size_t j = 0; j < pis.size(); j++) {
                    vector<int> R = Tu; R.insert(R.end(), pis[j].begin(), pis[j].end()); R.insert(R.end(), Tpd.begin(), Tpd.end());
                    vector<M> Rs = comoLista(R); PorTam RT; porTam(Rs, RT);
                    vector<int> p(W.bl.size()); iota(p.begin(), p.end(), 0);
                    do {
                        vector<M> B; M X = 0; bool antes = true;
                        for (int q : p) { B.push_back(W.bl[q]); if (q == 0) antes = false; else if (antes) X |= W.bl[q]; }
                        if ((X & P.L) != T) continue;
                        PorTam BT; porTam(B, BT);
                        bool lhs = transPT(RT, (int)R.size(), BT, n);
                        bool rhs = true;
                        M Hi = 0;
                        for (int i = 1; i <= k - 1; i++) {
                            Hi |= 1u << pis[j][i - 1];
                            M Pp = T | Hi; int s = pc(Pp);
                            bool ok = (BT.has[s] && gale(Pp, BT.pre[s])) || (BT.has[s + 1] && gale(BT.pre[s + 1], Pp | (1u << n)));
                            if (!ok) { rhs = false; break; }
                        }
                        p2++; if (lhs != rhs) p2dif++;
                    } while (next_permutation(p.begin(), p.end()));
                }
            }
        }
        (void)maxP3;
        totViol1 += viol1; totViol3 += viol3; totListas3 += listas3; totIncl += noIncl; totP2 += p2; totP2dif += p2dif;
        if (k <= 3) totMal4 += distintos;
        string un = (conUnion == particiones) ? "toda" : (conUnion == 0 ? "ninguna" : "algunas");
        string dp = (conDep == particiones) ? "toda" : (conDep == 0 ? "ninguna" : "algunas");
        imprimir("corolario c=%d {%d,%d} k=%d b-a=%d: R=%lld parte1 violaciones=%lld parte3 listas=%lld violaciones=%lld; parte4 iguales=%lld distintas=%lld (forma %lld, real %lld) inclusion falla=%lld",
                 c, a, b, k, b - a, nR, viol1, listas3, viol3, iguales, distintos, formaTot, realTot, noIncl);
        if (aplica5) imprimir("; parte5 %s", p5ok ? "vale" : "FALLA");
        imprimir("; depende de pi en %s particion (%lld/%lld); algun pi da la union en %s particion (%lld)",
                 dp.c_str(), conDep, particiones, un.c_str(), conUnion);
        if (esPiStar) imprimir("; (particion, pi con c-3 en el medio) que dan la union: %lld de %lld", conPiStar, 2 * particiones);
        if (p2) imprimir("; parte2 B revisadas=%lld diferencias=%lld", p2, p2dif);
        imprimir("; procesador %.2f s\n", cpu() - t0);
        if (!tabla53.empty() && (c == 8 || c == 9)) {
            string s;
            for (auto& kv : tabla53) s += "  pi=" + kv.first + ":" + kv.second + "\n";
            imprimir("tabla 5.3, c=%d {%d,%d}, T vacio:\n%s", c, a, b, s.c_str());
        }
    }
    imprimir("corolario total: parte1 violaciones=%lld parte3 listas=%lld violaciones=%lld parte4 (k<=3) distintas=%lld inclusion falla=%lld parte2 B=%lld diferencias=%lld\n",
             totViol1, totListas3, totViol3, totMal4, totIncl, totP2, totP2dif);
}

// ===========================================================================
// Parte ejemplos: ejemplos chicos de la nota, por fuerza bruta literal.

static vector<M> leerDisp(const string& s) {
    vector<M> B; size_t i = 0;
    while (i < s.size()) {
        if (s[i] == ' ') { i++; continue; }
        if (s[i] == '[') {
            size_t j = s.find(']', i);
            int x, y; sscanf(s.substr(i + 1, j - i - 1).c_str(), "%d %d", &x, &y);
            B.push_back((1u << x) | (1u << y)); i = j + 1;
        } else {
            size_t j = i; while (j < s.size() && s[j] != ' ') j++;
            B.push_back(1u << atoi(s.substr(i, j - i).c_str())); i = j;
        }
    }
    return B;
}
static vector<int> leerLista(const string& s) {
    vector<int> r; size_t i = 0;
    while (i < s.size()) { if (s[i] == ' ') { i++; continue; } size_t j = i; while (j < s.size() && s[j] != ' ') j++; r.push_back(atoi(s.substr(i, j - i).c_str())); i = j; }
    return r;
}
// lugar (desde 1) donde empieza el bloque mask en B
static int lugar(const vector<M>& B, M mask) { int s = 0; for (M x : B) { if (x == mask) return s + 1; s += pc(x); } return -1; }

static void parteEjemplos() {
    imprimir("== ejemplos ==\n");
    // Canje en el segundo paso, c=5.
    {
        int c = 5, n = 3, g = 4;
        vector<M> C = comoLista({0, 2, 1});
        vector<M> B = leerDisp("0 2 1 3"), E = leerDisp("1 3 2 0 4");
        vector<M> sB, sE; for (M x : B) sB.push_back(sig(x, c)); for (M x : E) sE.push_back(sig(x, c));
        bool cb = transLit(C, B, n), csb = transLit(C, sB, n), be = transLit(B, E, g), sbse = transLit(sB, sE, g);
        // el prefijo {0,3} de sigma(B)
        M P = 1u | (1u << 3); bool tiene = false;
        for (M V : prefijos(sE)) if (sirve(P, V, g)) tiene = true;
        imprimir("canje 2o paso: sigma(B)=%s sigma(E)=%s; C->B=%d C->sigma(B)=%d B->E=%d sigma(B)->sigma(E)=%d; {0,3} con servidor=%d\n",
                 strDisp(sB).c_str(), strDisp(sE).c_str(), cb, csb, be, sbse, tiene);
    }
    // Reglas 1 a 4 y 7.
    struct Ej { int c; vector<pair<int,int>> par; const char* C; const char* B; const char* nombre; };
    vector<Ej> ejs = {
        {8, {{4, 6}}, "0 1 2 3 4 5", "0 1 2 3 5 [4 6]", "regla 1"},
        {8, {{3, 4}}, "0 1 2 3 4 5", "0 1 2 5 6 [3 4]", "regla 2"},
        {8, {{2, 3}}, "0 1 2 3 4 5", "0 1 4 5 [2 3] 6", "regla 2"},
        {8, {{1, 2}}, "0 1 2 3 4 5", "0 3 4 [1 2] 5 6", "regla 2"},
        {8, {{3, 5}}, "0 1 2 3 5 4", "0 1 2 4 6 [3 5]", "regla 3"},
        {8, {{3, 5}}, "0 1 2 3 5 4", "0 1 2 4 [3 5] 6", "regla 4"},
        {9, {{0, 1}, {5, 7}}, "0 1 2 3 4 5 6", "[0 1] 2 3 4 6 [5 7]", "regla 7"},
    };
    for (auto& e : ejs) {
        vector<int> C = leerLista(e.C); vector<M> B = leerDisp(e.B);
        int n = e.c - 2;
        bool ok = transLit(comoLista(C), B, n);
        auto pr = e.par.back();
        M pm = (1u << pr.first) | (1u << pr.second);
        int l = lugar(B, pm);
        int x = C[l - 1];
        int pa = find(C.begin(), C.end(), pr.first) - C.begin() + 1;
        int pb = (pr.second <= e.c - 3) ? (int)(find(C.begin(), C.end(), pr.second) - C.begin() + 1) : -1;
        imprimir("%s: c=%d W=%s C=%s B=%s: C->B=%d; el bloque {%d,%d} empieza en el lugar %d, que en C tiene la letra %d; lugares de a y b en C: %d y %d\n",
                 e.nombre, e.c, strPar(e.par).c_str(), e.C, e.B, ok, pr.first, pr.second, l, x, pa, pb);
    }
    // §5.3: c=8, {3,5}, T vacío.
    {
        int c = 8, n = 6;
        Palabra W = hacerPalabra(n + 1, {{3, 5}});
        vector<M> B = leerDisp("4 [3 5] 6 2 1 0");
        vector<int> R1 = {3, 4, 5, 2, 1, 0}, R2 = {5, 4, 3, 2, 1, 0};
        vector<vector<M>> c1, c2; contLit(R1, W.bl, n, c1); contLit(R2, W.bl, n, c2);
        imprimir("5.3: c=8 {3,5}: 3 4 5 2 1 0 -> B=%d; 5 4 3 2 1 0 -> B=%d; continuaciones %zu y %zu\n",
                 transLit(comoLista(R1), B, n), transLit(comoLista(R2), B, n), c1.size(), c2.size());
        (void)c;
    }
    // §8.3: forma contra continuaciones reales.
    {
        struct E3 { int c, a, b; vector<int> R; };
        vector<E3> v = {{8, 2, 5, {2, 3, 4, 5, 1, 0}}, {8, 1, 2, {1, 2, 3, 4, 5, 0}}};
        for (auto& e : v) {
            Par P; P.set(e.c, e.a, e.b);
            Palabra W = hacerPalabra(e.c - 1, {{e.a, e.b}});
            vector<vector<M>> cs; contLit(e.R, W.bl, e.c - 2, cs);
            M T = 0; for (int x : e.R) { if (x >= e.a) break; T |= 1u << x; }
            vector<int> pi; for (int x : e.R) if (x >= e.a) pi.push_back(x);
            vector<U64> fe; vector<int> adm;
            formaExplicita(P, T, pi, W, fe, adm, nullptr);
            imprimir("8.3: c=%d {%d,%d} R=%s: forma=%zu continuaciones (literal)=%zu\n", e.c, e.a, e.b, strSeq(e.R).c_str(), fe.size(), cs.size());
        }
    }
}

// ===========================================================================
// Parte ventanas: ventanas (1,4) finales; para cada familia, ¿R es cerrada?
// La decisión es de dos pasos, con el motor propio. No usa la parte 4.

static vector<int> armarR(const vector<int>& Tu, const vector<int>& pi, const vector<int>& Tpd) {
    vector<int> R = Tu; R.insert(R.end(), pi.begin(), pi.end()); R.insert(R.end(), Tpd.begin(), Tpd.end());
    return R;
}

// unoPorParticion: con k<=2, o k=3 y b=a+1, vale la parte 5; las k! R de una partición
// tienen las mismas continuaciones. Entonces basta un orden pi por partición.
static void parteVentanas(int c, int asolo = -1, int bsolo = -1, int maxV = 0, bool unoPorParticion = false) {
    imprimir("== ventanas c=%d ==\n", c);
    int n = c - 2;
    Motor* mo = new Motor();
    for (int a = max(0, c - 5); a <= c - 3; a++) for (int b = a + 1; b <= n; b++) {
        if (asolo >= 0 && (a != asolo || b != bsolo)) continue;
        vector<vector<pair<int,int>>> V; ventanas(c, a, b, V);
        if (maxV > 0 && (int)V.size() > maxV) { V.resize(maxV); imprimir("(solo las primeras %d ventanas)\n", maxV); }
        if (V.empty()) { imprimir("ventanas c=%d {%d,%d}: sin ventanas finales\n", c, a, b); continue; }
        double t0 = cpu();
        Palabra W1 = hacerPalabra(n + 1, {{a, b}});
        mo->setW(W1.bl, n);
        vector<int> H; for (int x = a; x <= c - 3; x++) H.push_back(x);
        long conR = 0, Rc = 0; U64 suma = 0; long long nodos0 = mo->nodos;
        string ejemplo;
        for (auto& v : V) {
            Palabra W2 = hacerPalabra(c, v); mo->setE(W2.bl, c - 1);
            bool alguna = false;
            for (M T = 0; T < (1u << a); T++) {
                vector<int> Tu, Tpd;
                for (int x = 0; x < a; x++) if (T >> x & 1) Tu.push_back(x); else Tpd.push_back(x);
                reverse(Tpd.begin(), Tpd.end());
                vector<int> pi = H;
                bool atajo = unoPorParticion && ((int)H.size() <= 2 || ((int)H.size() == 3 && b == a + 1));
                int mult = atajo ? (int)fact(H.size()) : 1;
                do {
                    vector<int> R = armarR(Tu, pi, Tpd);
                    if (!mo->tieneCadena(R)) {
                        Rc += mult; suma += (U64)mult * fact(Tu.size()) * fact(Tpd.size()); alguna = true;
                        if (ejemplo.empty()) ejemplo = "W_c=" + strPar(v) + " R=" + strSeq(R);
                    }
                    if (atajo) break;
                } while (next_permutation(pi.begin(), pi.end()));
            }
            if (alguna) conR++;
        }
        imprimir("ventanas c=%d {%d,%d} k=%d: ventanas=%zu con R cerrada=%ld R cerradas=%ld suma=%llu; nodos=%lld procesador %.2f s; primer ejemplo: %s\n",
                 c, a, b, c - 2 - a, V.size(), conR, Rc, (unsigned long long)suma, mo->nodos - nodos0, cpu() - t0, ejemplo.empty() ? "-" : ejemplo.c_str());
    }
    delete mo;
}

// ===========================================================================
// Parte motor: cerradas de toda lista (c=8 y 9) o de las listas con las
// pesadas juntas (c>=10), contra las R cerradas.

static void parteMotor(int c, int amin, int bsolo) {
    imprimir("== motor c=%d ==\n", c);
    int n = c - 2, m = c - 2;
    Motor* mo = new Motor();
    for (int a = max(amin, c - 5); a <= c - 3; a++) for (int b = a + 1; b <= n; b++) {
        if (bsolo >= 0 && b != bsolo) continue;
        vector<vector<pair<int,int>>> V; ventanas(c, a, b, V);
        if (V.empty()) continue;
        double t0 = cpu();
        Palabra W1 = hacerPalabra(n + 1, {{a, b}});
        mo->setW(W1.bl, n);
        vector<int> H; for (int x = a; x <= c - 3; x++) H.push_back(x);
        long long ventCerr = 0, ventR = 0, cerr = 0, cerrJ = 0, juntasRab = 0, famRcAbierta = 0, listasJ = 0;
        U64 sumaR = 0;
        for (auto& v : V) {
            Palabra W2 = hacerPalabra(c, v); mo->setE(W2.bl, c - 1);
            map<U64, bool> Rcerr;
            bool anyR = false;
            for (M T = 0; T < (1u << a); T++) {
                vector<int> Tu, Tpd;
                for (int x = 0; x < a; x++) if (T >> x & 1) Tu.push_back(x); else Tpd.push_back(x);
                reverse(Tpd.begin(), Tpd.end());
                vector<int> pi = H;
                do {
                    U64 key = T; for (int x : pi) key = key * 16 + x;
                    bool cl = !mo->tieneCadena(armarR(Tu, pi, Tpd));
                    Rcerr[key] = cl;
                    if (cl) { sumaR += fact(Tu.size()) * fact(Tpd.size()); anyR = true; }
                } while (next_permutation(pi.begin(), pi.end()));
            }
            if (anyR) ventR++;
            bool any = false;
            auto juntas = [&](const vector<int>& C, U64& key) {
                int first = -1, last = -1;
                for (int j = 0; j < m; j++) if (C[j] >= a) { if (first < 0) first = j; last = j; }
                if (last - first + 1 != (int)H.size()) return false;
                M T = 0; for (int j = 0; j < first; j++) T |= 1u << C[j];
                key = T; for (int j = first; j <= last; j++) key = key * 16 + C[j];
                return true;
            };
            if (c <= 9) {
                vector<int> C(m); iota(C.begin(), C.end(), 0);
                do {
                    bool cl = !mo->tieneCadena(C);
                    U64 key; bool j = juntas(C, key);
                    if (j) listasJ++;
                    if (cl) {
                        cerr++; any = true;
                        if (j) { cerrJ++; if (!Rcerr[key]) juntasRab++; }
                    } else if (j && Rcerr[key]) famRcAbierta++;
                } while (next_permutation(C.begin(), C.end()));
            } else {
                for (M T = 0; T < (1u << a); T++) {
                    vector<int> Tu, Tb;
                    for (int x = 0; x < a; x++) if (T >> x & 1) Tu.push_back(x); else Tb.push_back(x);
                    vector<int> pi = H;
                    do {
                        U64 key = T; for (int x : pi) key = key * 16 + x;
                        bool rc = Rcerr[key];
                        vector<int> Ta = Tu; sort(Ta.begin(), Ta.end());
                        do {
                            vector<int> Tc = Tb; sort(Tc.begin(), Tc.end());
                            do {
                                vector<int> C = armarR(Ta, pi, Tc);
                                bool cl = !mo->tieneCadena(C);
                                listasJ++;
                                if (cl) { cerrJ++; any = true; if (!rc) juntasRab++; }
                                else if (rc) famRcAbierta++;
                            } while (next_permutation(Tc.begin(), Tc.end()));
                        } while (next_permutation(Ta.begin(), Ta.end()));
                    } while (next_permutation(pi.begin(), pi.end()));
                }
            }
            if (any) ventCerr++;
        }
        if (c <= 9)
            imprimir("motor c=%d {%d,%d}: ventanas=%zu con cerradas=%lld cerradas=%lld con pesadas juntas=%lld suma R=%llu ventanas con R cerrada=%lld; cerradas juntas con R abierta=%lld; listas abiertas con R cerrada=%lld; procesador %.2f s\n",
                     c, a, b, V.size(), ventCerr, cerr, cerrJ, (unsigned long long)sumaR, ventR, juntasRab, famRcAbierta, cpu() - t0);
        else
            imprimir("motor c=%d {%d,%d}: ventanas=%zu listas con pesadas juntas=%lld cerradas entre ellas=%lld suma R=%llu ventanas con R cerrada=%lld; cerradas juntas con R abierta=%lld; listas abiertas con R cerrada=%lld; procesador %.2f s\n",
                     c, a, b, V.size(), listasJ, cerrJ, (unsigned long long)sumaR, ventR, juntasRab, famRcAbierta, cpu() - t0);
    }
    delete mo;
}

// ===========================================================================
// Parte literal: fallas del §7 por fuerza bruta literal.

static void parteLiteral(int csolo) {
    imprimir("== literal ==\n");
    struct L { int c; pair<int,int> w1; vector<pair<int,int>> w2; vector<string> Cs; };
    vector<L> cs = {
        {10, {6, 8}, {{0, 3}, {1, 4}, {2, 5}, {6, 7}}, {"0 1 2 6 7 5 4 3", "2 0 1 7 6 3 5 4"}},
        {11, {6, 7}, {{0, 3}, {1, 4}, {2, 5}, {6, 8}}, {"0 1 2 6 7 8 5 4 3", "2 1 0 8 6 7 3 5 4"}},
        {11, {6, 9}, {{0, 3}, {1, 4}, {2, 5}, {7, 8}}, {"0 1 2 6 7 8 5 4 3", "2 1 0 8 6 7 3 5 4"}},
        {12, {7, 8}, {{0, 3}, {1, 4}, {2, 5}, {6, 9}}, {"0 1 2 7 8 9 6 5 4 3"}},
    };
    Motor* mo = new Motor();
    for (auto& e : cs) {
        if (csolo >= 0 && e.c != csolo) continue;
        int c = e.c, n = c - 2;
        vector<vector<pair<int,int>>> V; ventanas(c, e.w1.first, e.w1.second, V);
        bool esVent = find(V.begin(), V.end(), e.w2) != V.end();
        Palabra W1 = hacerPalabra(n + 1, {e.w1}), W2 = hacerPalabra(c, e.w2);
        for (auto& s : e.Cs) {
            double t0 = cpu();
            vector<int> C = leerLista(s);
            vector<vector<M>> cont; contLit(C, W1.bl, n, cont);
            long long pares = 0, vivas = 0;
            for (auto& B : cont) if (vivaLit(B, W2.bl, c - 1, pares)) vivas++;
            mo->setW(W1.bl, n); mo->setE(W2.bl, c - 1);
            bool cad = mo->tieneCadena(C);
            imprimir("literal c=%d W_{c-1}={%d,%d} W_c=%s (final y compatible: %s) C=%s: disposiciones B=%llu continuaciones=%zu siguen en W_c=%lld; pares (B,E) revisados=%lld; motor: %s; procesador %.2f s\n",
                     c, e.w1.first, e.w1.second, strPar(e.w2).c_str(), esVent ? "si" : "no", s.c_str(),
                     (unsigned long long)fact(W1.bl.size()), cont.size(), vivas, pares, cad ? "tiene cadena" : "cerrada", cpu() - t0);
        }
    }
    delete mo;
}

int main(int argc, char** argv) {
    string p = argc > 1 ? argv[1] : "";
    int x = argc > 2 ? atoi(argv[2]) : -1;
    int y = argc > 3 ? atoi(argv[3]) : 0;
    int z = argc > 4 ? atoi(argv[4]) : -1;
    double t0 = cpu();
    if (p == "validar") parteValidar();
    else if (p == "uno") parteUno();
    else if (p == "uno10") parteUno10();
    else if (p == "varias") parteVarias();
    else if (p == "equiv") parteEquiv();
    else if (p == "ancla") parteAncla();
    else if (p == "corolario") parteCorolario();
    else if (p == "ejemplos") parteEjemplos();
    else if (p == "ventanas") parteVentanas(x, argc > 3 ? atoi(argv[3]) : -1, argc > 4 ? atoi(argv[4]) : -1, argc > 5 ? atoi(argv[5]) : 0, argc > 6 && string(argv[6]) == "particion");
    else if (p == "motor") parteMotor(x, y, z);
    else if (p == "literal") parteLiteral(x);
    else { fprintf(stderr, "partes: validar uno uno10 varias equiv ancla corolario ejemplos ventanas <c> motor <c> [amin] [b] literal [c]\n"); return 1; }
    imprimir("fin de la parte %s: procesador total %.2f s\n", p.c_str(), cpu() - t0);
    return 0;
}
