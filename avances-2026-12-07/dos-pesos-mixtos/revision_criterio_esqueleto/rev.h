// rev.h -- biblioteca del revisor independiente (22 de diciembre de 2026).
// Escrita desde el texto de las notas. No usa ningun programa del autor.
//
// Definiciones (TRES_PASOS_DOS_PAREJAS, seccion 1; DOS_PASOS_PAREJA_ALTA, seccion 1):
//  - Palabra W_m: letras 0..m-1 y un emparejamiento parcial. Bloques: parejas y letras sueltas.
//  - Disposicion: orden total de los bloques. Prefijos: uniones de los primeros j bloques
//    (se cuentan el vacio y el total).
//  - Gale: X <= Y si, para todo umbral, X tiene a lo sumo tantas letras sobre el umbral como Y.
//  - Servir: letra nueva g. V sirve a P si (i) |V|=|P| y P <= V, o (ii) |V|=|P|+1 y V <= P+g.
//  - Transicion D -> E: cada prefijo de D tiene un servidor entre los prefijos de E.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <unordered_map>
#include <string>
#include <utility>
#include <ctime>
using namespace std;
typedef uint32_t u32;
typedef uint64_t u64;
static const u32 NONE = 0xFFFFFFFFu;
typedef vector<pair<int,int>> Pairs;

static inline int pc(u32 x) { return __builtin_popcount(x); }

// X <= Y en el orden de Gale: para todo umbral t, #{x en X: x>=t} <= #{y en Y: y>=t}.
static inline bool gale(u32 X, u32 Y) {
    for (int t = 0; (X >> t) != 0; t++)
        if (pc(X >> t) > pc(Y >> t)) return false;
    return true;
}

struct Word {
    int m;              // letras 0..m-1
    vector<u32> blk;    // mascara de cada bloque: primero las parejas, despues las sueltas en orden creciente
    Pairs pairs;
    Word() : m(0) {}
    Word(int m_, const Pairs& ps) : m(m_), pairs(ps) {
        u32 used = 0;
        for (auto& p : ps) {
            if (p.first == p.second || p.first < 0 || p.second < 0 || p.first >= m || p.second >= m) { fprintf(stderr, "pareja mala\n"); exit(1); }
            u32 b = (1u << p.first) | (1u << p.second);
            if (used & b) { fprintf(stderr, "parejas no disjuntas\n"); exit(1); }
            used |= b;
            blk.push_back(b);
        }
        for (int i = 0; i < m; i++) if (!((used >> i) & 1)) blk.push_back(1u << i);
    }
    int nb() const { return (int)blk.size(); }
    int blockOf(int letter) const { for (int k = 0; k < nb(); k++) if ((blk[k] >> letter) & 1) return k; return -1; }
    bool paired(int letter) const { int b = blockOf(letter); return b >= 0 && pc(blk[b]) == 2; }
};

// Transicion literal: todos los prefijos de D contra todos los prefijos de E.
static bool transLit(const Word& D, const int* od, const Word& E, const int* oe) {
    int g = D.m;
    vector<u32> PD{0}, PE{0};
    u32 mk = 0;
    for (int k = 0; k < D.nb(); k++) { mk |= D.blk[od[k]]; PD.push_back(mk); }
    mk = 0;
    for (int k = 0; k < E.nb(); k++) { mk |= E.blk[oe[k]]; PE.push_back(mk); }
    for (u32 P : PD) {
        bool ok = false;
        for (u32 V : PE) {
            if ((pc(V) == pc(P) && gale(P, V)) || (pc(V) == pc(P) + 1 && gale(V, P | (1u << g)))) { ok = true; break; }
        }
        if (!ok) return false;
    }
    return true;
}

// Busqueda de continuaciones de una disposicion vieja fija, bloque por bloque.
// El prefijo viejo de s letras solo puede tener servidor de s letras (i) o de s+1 letras (ii).
// Al pasar del prefijo nuevo de s letras al de s2 letras quedan decididos los prefijos viejos
// de s letras y, si s2=s+2, de s+1 letras. La condicion de cada paso depende solo de los dos
// prefijos nuevos: por eso "se puede completar desde aca" depende solo del conjunto de bloques usados.
struct Engine {
    const Word* E; int g; u32 DP[24]; int nb; int full;
    int8_t memo[1 << 12];
    void setup(const Word& Wold, const int* ordOld, const Word& Wnew) {
        E = &Wnew; g = Wold.m; nb = Wnew.nb(); full = (1 << nb) - 1;
        if (Wnew.m != Wold.m + 1 || nb > 12) { fprintf(stderr, "setup malo\n"); exit(1); }
        for (int s = 0; s < 24; s++) DP[s] = NONE;
        u32 mask = 0; DP[0] = 0;
        for (int k = 0; k < Wold.nb(); k++) { mask |= Wold.blk[ordOld[k]]; DP[pc(mask)] = mask; }
        memset(memo, -1, (size_t)1 << nb);
    }
    inline bool edgeOK(u32 mask, u32 mask2) const {
        int s = pc(mask), s2 = pc(mask2);
        u32 G = 1u << g;
        if (DP[s] != NONE) {
            if (!(gale(DP[s], mask) || (s2 == s + 1 && gale(mask2, DP[s] | G)))) return false;
        }
        if (s2 == s + 2 && DP[s + 1] != NONE) {
            if (!gale(mask2, DP[s + 1] | G)) return false;
        }
        return true;
    }
    bool exists(int S, u32 mask) {
        if (S == full) return true;
        if (memo[S] >= 0) return memo[S];
        for (int b = 0; b < nb; b++) if (!((S >> b) & 1)) {
            u32 mask2 = mask | E->blk[b];
            if (edgeOK(mask, mask2) && exists(S | (1 << b), mask2)) { memo[S] = 1; return true; }
        }
        memo[S] = 0; return false;
    }
    // Recorre toda continuacion. f devuelve true para cortar.
    template <class F> bool enumerate(int S, u32 mask, int depth, int* ord, F&& f) {
        if (S == full) return f((const int*)ord);
        for (int b = 0; b < nb; b++) if (!((S >> b) & 1)) {
            u32 mask2 = mask | E->blk[b];
            if (edgeOK(mask, mask2) && exists(S | (1 << b), mask2)) {
                ord[depth] = b;
                if (enumerate(S | (1 << b), mask2, depth + 1, ord, f)) return true;
            }
        }
        return false;
    }
};

// Oraculo de "viva": B es viva si tiene continuacion en W_c.
struct Oracle {
    const Word* B; const Word* E; unordered_map<u64, char> cache; Engine eng; long computed = 0;
    void init(const Word& WB, const Word& WE) { B = &WB; E = &WE; cache.clear(); computed = 0; }
    bool alive(const int* ordB) {
        u64 key = 0;
        for (int k = 0; k < B->nb(); k++) key = key * 16 + (u64)ordB[k];
        auto it = cache.find(key);
        if (it != cache.end()) return it->second;
        eng.setup(*B, ordB, *E);
        bool r = eng.exists(0, 0);
        cache.emplace(key, (char)r);
        computed++;
        return r;
    }
};

// Clase de C: 0 = con cadena; 1 = falla de dos pasos (cerrada con continuacion); 2 = sin continuacion.
static int classify(const Word& WC, const int* ordC, const Word& WB, Oracle& orc, Engine& eng, long* ncont = nullptr) {
    eng.setup(WC, ordC, WB);
    if (!eng.exists(0, 0)) return 2;
    int ord[16];
    long cnt = 0;
    bool found = eng.enumerate(0, 0, 0, ord, [&](const int* ob) { cnt++; return orc.alive(ob); });
    if (ncont) *ncont = cnt;
    return found ? 0 : 1;
}

// Clase de C por fuerza bruta literal: toda B, toda E.
static int classifyBrute(const Word& WC, const int* ordC, const Word& WB, const Word& WE) {
    vector<int> ob(WB.nb()), oe(WE.nb());
    for (int i = 0; i < WB.nb(); i++) ob[i] = i;
    bool cont = false;
    do {
        if (!transLit(WC, ordC, WB, ob.data())) continue;
        cont = true;
        for (int i = 0; i < WE.nb(); i++) oe[i] = i;
        do {
            if (transLit(WB, ob.data(), WE, oe.data())) return 0;
        } while (next_permutation(oe.begin(), oe.end()));
    } while (next_permutation(ob.begin(), ob.end()));
    return cont ? 1 : 2;
}

// ---------- ventanas ----------
struct Window {
    int c; Pairs p2, p1, p0;   // parejas de W_{c-2}, W_{c-1}, W_c
};

// Todos los emparejamientos parciales de un conjunto de letras (mascara), con a lo sumo maxPairs parejas.
static void matchingsRec(u32 avail, int maxPairs, Pairs& cur, vector<Pairs>& out) {
    if (avail == 0 || (int)cur.size() == maxPairs) { out.push_back(cur); return; }
    int a = __builtin_ctz(avail);
    u32 rest = avail & ~(1u << a);
    // a suelta
    matchingsRec(rest, maxPairs, cur, out);
    // a emparejada con b
    for (u32 r = rest; r; r &= r - 1) {
        int b = __builtin_ctz(r);
        cur.push_back({a, b});
        // no cortar por maxPairs aca: el caso base lo ve
        matchingsRec(rest & ~(1u << b), maxPairs, cur, out);
        cur.pop_back();
    }
}
static vector<Pairs> matchings(u32 avail, int maxPairs) {
    vector<Pairs> out, res; Pairs cur;
    matchingsRec(avail, maxPairs, cur, out);
    // el corte por maxPairs puede repetir: quitar repetidos
    for (auto& P : out) { sort(P.begin(), P.end()); }
    sort(out.begin(), out.end());
    out.erase(unique(out.begin(), out.end()), out.end());
    return out;
}
// Emparejamientos con exactamente k parejas.
static vector<Pairs> matchingsExact(u32 avail, int k) {
    vector<Pairs> all = matchings(avail, k), res;
    for (auto& P : all) if ((int)P.size() == k) res.push_back(P);
    return res;
}

// (K1): W_c tiene exactamente dos parejas {u,v},{x,y} con u<v<x<y<=c-4.
static bool K1(const Window& w, int& u, int& v, int& x, int& y) {
    if (w.p0.size() != 2) return false;
    int a0 = min(w.p0[0].first, w.p0[0].second), a1 = max(w.p0[0].first, w.p0[0].second);
    int b0 = min(w.p0[1].first, w.p0[1].second), b1 = max(w.p0[1].first, w.p0[1].second);
    if (a1 > b1) { swap(a0, b0); swap(a1, b1); }
    if (!(a1 < b0)) return false;          // separadas: u<v<x<y
    u = a0; v = a1; x = b0; y = b1;
    return y <= w.c - 4;
}
// (K2): W_{c-1} tiene exactamente dos parejas, cada una con una letra mas pesada que y.
static bool K2(const Window& w, int y) {
    if (w.p1.size() != 2) return false;
    for (auto& p : w.p1) if (max(p.first, p.second) <= y) return false;
    return true;
}
static u32 specialMask(const Window& w) {
    u32 s = 0;
    for (auto& p : w.p1) s |= (1u << p.first) | (1u << p.second);
    for (auto& p : w.p0) s |= (1u << p.first) | (1u << p.second);
    s &= ~(1u << (w.c - 2));
    return s;
}
// Tipo de una ventana con (K1) y (K2). 'T','L','F' u 'O' (otro).
struct TypeInfo { char t; int r, r2, p, h, tt; };
static TypeInfo windowType(const Window& w) {
    TypeInfo ti; ti.t = 'O'; ti.r = ti.r2 = ti.p = ti.h = ti.tt = -1;
    int u, v, x, y;
    if (!K1(w, u, v, x, y) || !K2(w, y)) { ti.t = '?'; return ti; }
    int n = w.c - 2;
    u32 sp = specialMask(w);
    int idx = -1, partner = -1;
    for (int k = 0; k < 2; k++) {
        if (w.p1[k].first == n) { idx = k; partner = w.p1[k].second; }
        if (w.p1[k].second == n) { idx = k; partner = w.p1[k].first; }
    }
    if (idx >= 0) {
        auto other = w.p1[1 - idx];
        // tipo T: la companera de n pesa mas que toda otra letra especial
        bool heaviest = true;
        for (int z = 0; z < w.c; z++) if (((sp >> z) & 1) && z != partner && z > partner) heaviest = false;
        if (heaviest) { ti.t = 'T'; ti.r = partner; ti.p = other.first; ti.h = other.second; return ti; }
        // tipo F: {u,t},{v,n} o {u,n},{v,t}, con t mas pesada que y
        int o0 = min(other.first, other.second), o1 = max(other.first, other.second);
        if (partner == v && o0 == u && o1 > y) { ti.t = 'F'; ti.tt = o1; return ti; }
        if (partner == u && o0 == v && o1 > y) { ti.t = 'F'; ti.tt = o1; return ti; }
        return ti;
    } else {
        for (int k = 0; k < 2; k++) {
            auto A = w.p1[k], B = w.p1[1 - k];
            if (min(A.first, A.second) > max(B.first, B.second)) {
                ti.t = 'L'; ti.r = A.first; ti.r2 = A.second; ti.p = B.first; ti.h = B.second; return ti;
            }
        }
        return ti;
    }
}

// Posicion de bloque de cada letra en una disposicion.
static void blockPos(const Word& W, const int* ord, int* pos) {
    for (int k = 0; k < W.nb(); k++) {
        u32 b = W.blk[ord[k]];
        for (u32 r = b; r; r &= r - 1) pos[__builtin_ctz(r)] = k;
    }
}
static inline bool between(const int* pos, int beta, int alpha, int gamma) {
    return (pos[alpha] < pos[beta] && pos[beta] < pos[gamma]) || (pos[gamma] < pos[beta] && pos[beta] < pos[alpha]);
}
static string pairsStr(const Pairs& P) {
    if (P.empty()) return "-";
    string s;
    for (auto& p : P) { char buf[32]; snprintf(buf, sizeof buf, "{%d,%d}", p.first, p.second); s += buf; }
    return s;
}
static string dispStr(const Word& W, const int* ord) {
    string s;
    for (int k = 0; k < W.nb(); k++) {
        u32 b = W.blk[ord[k]];
        if (k) s += " ";
        if (pc(b) == 2) { s += "["; bool f = true; for (u32 r = b; r; r &= r - 1) { if (!f) s += " "; f = false; s += to_string(__builtin_ctz(r)); } s += "]"; }
        else s += to_string(__builtin_ctz(b));
    }
    return s;
}
static double cpuSec() { return (double)clock() / CLOCKS_PER_SEC; }
