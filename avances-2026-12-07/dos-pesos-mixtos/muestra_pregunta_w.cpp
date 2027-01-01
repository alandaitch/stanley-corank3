// Muestra para la Pregunta W en el tipo L. No es una prueba. Ningún revisor leyó este programa.
// Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este programa.
//
// Pregunta: sea C una disposición de W_{c-2} sin salida y con continuación B. ¿Tiene C una cadena C -> B -> E?
// Una C con salida tiene cadena: TRES_PASOS_TIPO_L.md, §2. Una cerrada con dos parejas no tiene salida.
// Entonces un renglón «SIN CADENA» sería una cerrada con continuación.
//
// Método. Sortea una ventana de tipo L con (K1) y (K2), y dos parejas en W_{c-2} con los pesos de (a).
// Sortea el orden de los bloques con letras especiales hasta hallar uno sin salida: (S1) a (S5).
// Pone las letras genéricas en lugares al azar. Busca una continuación B.
// Si la hay, busca una cadena: recorre las continuaciones B con poda y lleva los prefijos posibles de E.
//
// Compilar: c++ -O2 -std=c++17 -o muestra_pregunta_w muestra_pregunta_w.cpp
// Uso: ./muestra_pregunta_w cmin cmax ventanas semilla [modo] [esq] [ins] [tope]
//   modo 0: mezcla de ventanas. modo 1: parejas separadas. modo 2: p y h dentro de las parejas.
//   esq: órdenes sin salida por ventana. ins: repartos de genéricas por orden. tope: nodos por búsqueda.
// Autoprueba: ./muestra_pregunta_w prueba casos semilla
//   Compara las dos búsquedas con la definición literal. C tiene 6 a 8 letras y cero a dos parejas.
// Segunda autoprueba: ./muestra_pregunta_w fallas c casos semilla [confirma]
//   Busca fallas de dos pasos con cero o una pareja en W_{c-2}. Repite las primeras con la definición literal.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
typedef uint32_t mask;
static inline int pc(mask x) { return __builtin_popcount(x); }
static inline bool leq(mask x, mask y) {
    for (int t = 0; (x >> t) != 0; ++t) if (pc(x >> t) > pc(y >> t)) return false;
    return true;
}
struct Origen { int tot; bool hay[26]; mask pref[26]; };
static void origen(const mask* S, int nS, Origen& o) {
    mask acc = 0; int tot = 0; for (int i = 0; i < nS; ++i) tot += pc(S[i]); o.tot = tot;
    for (int i = 0; i < 26; ++i) o.hay[i] = false;
    for (int i = 0; i + 1 < nS; ++i) { acc |= S[i]; o.hay[pc(acc)] = true; o.pref[pc(acc)] = acc; }
}
struct Destino { int nb; mask bl[18]; int tam[18]; mask todo; int g; };
static void destino(int letras, const int par[2][2], Destino& d) {   // letras 0..letras-1; g = letras-1
    d.nb = 0; d.g = letras - 1; d.todo = (1u << letras) - 1; mask en = 0;
    for (int i = 0; i < 2; ++i) { d.bl[d.nb] = (1u << par[i][0]) | (1u << par[i][1]); d.tam[d.nb++] = 2; en |= d.bl[i]; }
    for (int z = 0; z < letras; ++z) if (!(en >> z & 1)) { d.bl[d.nb] = 1u << z; d.tam[d.nb++] = 1; }
}
static inline bool pone(const Origen& o, const Destino& d, int m, mask V, int i, mask& W) {
    W = V | d.bl[i]; bool propio = W != d.todo;
    bool serv = !o.hay[m] || leq(o.pref[m], V);
    if (d.tam[i] == 1) { if (!serv && (!propio || !leq(W, o.pref[m] | (1u << d.g)))) return false; }
    else { if (!serv) return false; if (o.hay[m + 1] && (!propio || !leq(W, o.pref[m + 1] | (1u << d.g)))) return false; }
    return true;
}
struct Viva {
    const Origen* o; const Destino* d; std::vector<signed char> memo;
    void prepara(const Origen* o_, const Destino* d_) { o = o_; d = d_; memo.assign((size_t)1 << d->nb, -1); }
    bool rec(mask usados, mask V) {
        if (usados == (1u << d->nb) - 1) return true;
        if (memo[usados] >= 0) return memo[usados];
        int m = pc(V); bool res = false; mask W;
        for (int i = 0; i < d->nb && !res; ++i) { if (usados >> i & 1) continue; if (!pone(*o, *d, m, V, i, W)) continue; res = rec(usados | (1u << i), W); }
        memo[usados] = res; return res;
    }
};
struct Cadena {
    const Origen* oC; const Destino* dB; Viva* viva; const Destino* dE;
    std::vector<mask> letE; std::vector<uint32_t> R[26]; std::vector<uint32_t> sello; uint32_t reloj = 0;
    bool hayB[26]; mask prefB[26]; int totB; long long nodos, tope; bool cortado;
    mask ordenB[20]; int nord;
    void ventana(const Destino* dE_) {
        dE = dE_; letE.assign((size_t)1 << dE->nb, 0); sello.assign((size_t)1 << dE->nb, 0); reloj = 0;
        for (uint32_t U = 1; U < (1u << dE->nb); ++U) { int i = __builtin_ctz(U); letE[U] = letE[U & (U - 1)] | dE->bl[i]; }
    }
    void avanza(int s) {
        std::vector<uint32_t>& out = R[s + 1]; out.clear(); ++reloj;
        for (uint32_t U : R[s]) {
            mask V = letE[U]; bool serv = !hayB[s] || leq(prefB[s], V);
            for (int i = 0; i < dE->nb; ++i) {
                if ((U >> i & 1) || dE->tam[i] != 1) continue; mask W = V | dE->bl[i];
                if (!serv && (W == dE->todo || !leq(W, prefB[s] | (1u << dE->g)))) continue;
                uint32_t U2 = U | (1u << i); if (sello[U2] != reloj) { sello[U2] = reloj; out.push_back(U2); }
            }
        }
        if (s >= 1) for (uint32_t U : R[s - 1]) {
            mask V = letE[U]; bool serv = !hayB[s - 1] || leq(prefB[s - 1], V); if (!serv) continue;
            for (int i = 0; i < dE->nb; ++i) {
                if ((U >> i & 1) || dE->tam[i] != 2) continue; mask W = V | dE->bl[i];
                if (hayB[s] && (W == dE->todo || !leq(W, prefB[s] | (1u << dE->g)))) continue;
                uint32_t U2 = U | (1u << i); if (sello[U2] != reloj) { sello[U2] = reloj; out.push_back(U2); }
            }
        }
    }
    bool dfs(mask usados, mask V, int m) {
        if (++nodos > tope) { cortado = true; return false; }
        mask W;
        for (int i = 0; i < dB->nb; ++i) {
            if (usados >> i & 1) continue;
            if (!pone(*oC, *dB, m, V, i, W)) continue;
            mask us2 = usados | (1u << i);
            if (!viva->rec(us2, W)) continue;
            int m2 = m + dB->tam[i];
            if (dB->tam[i] == 2) { hayB[m + 1] = false; avanza(m + 1); }
            hayB[m2] = m2 < totB; prefB[m2] = W;
            avanza(m2);
            if (R[m2 + 1].empty() && R[m2].empty()) continue;
            ordenB[nord++] = dB->bl[i];
            if (m2 == totB) { if (!R[m2 + 1].empty()) return true; --nord; continue; }
            if (dfs(us2, W, m2)) return true;
            --nord;
            if (cortado) return false;
        }
        return false;
    }
    // 1 con cadena, 0 sin cadena, -1 cortado
    int corre(const Origen* oC_, const Destino* dB_, Viva* viva_, long long tope_) {
        oC = oC_; dB = dB_; viva = viva_; totB = dB->g + 1; nodos = 0; tope = tope_; cortado = false; nord = 0;
        for (int i = 0; i < 26; ++i) { hayB[i] = false; R[i].clear(); }
        R[0].push_back(0); avanza(0);
        bool r = dfs(0, 0, 0);
        return r ? 1 : (cortado ? -1 : 0);
    }
};
struct Ventana { int c, p, h, r, s, cima[4], Q[2][2]; };
typedef std::mt19937_64 Rng;
static int al(Rng& g, int a, int b) { return a + (int)(g() % (uint64_t)(b - a + 1)); }   // entre a y b, incluidos
static bool ventana_al_azar(Rng& g, int c, int modo, Ventana& w) {
    for (int intento = 0; intento < 100000; ++intento) {
        w.c = c; w.h = al(g, 4, c - 7);
        if (c - 5 - (w.h + 1) + 1 < 2) continue;
        int r = al(g, w.h + 1, c - 5), s = al(g, w.h + 1, c - 5); if (r == s) continue; if (r > s) std::swap(r, s); w.r = r; w.s = s;
        int t[4]; bool rep = false;
        for (int i = 0; i < 4; ++i) { t[i] = al(g, 0, w.h - 1); for (int j = 0; j < i; ++j) if (t[j] == t[i]) rep = true; }
        if (rep) continue; std::sort(t, t + 4); for (int i = 0; i < 4; ++i) w.cima[i] = t[i];
        w.p = al(g, 0, w.h - 1);
        double azar = (g() >> 11) * (1.0 / 9007199254740992.0);
        if (modo == 1) azar = 0.5; if (modo == 2) azar = 0.1;
        int Q[2][2];
        if (azar < 0.4) {
            int b1 = al(g, s + 1, c - 3), b2 = al(g, s + 1, c - 3); if (b1 == b2) continue;
            Q[0][0] = w.p; Q[0][1] = b1; Q[1][0] = w.h; Q[1][1] = b2;
        } else if (azar < 0.7 && c - 2 - (s + 1) >= 3) {
            int x[3]; x[0] = al(g, s + 1, c - 3); x[1] = al(g, s + 1, c - 3); x[2] = al(g, s + 1, c - 3);
            if (x[0] == x[1] || x[0] == x[2] || x[1] == x[2]) continue; std::sort(x, x + 3);
            int aL; do { aL = al(g, 0, x[0] - 1); } while (r <= aL && aL <= s);
            Q[0][0] = aL; Q[0][1] = x[0]; Q[1][0] = x[1]; Q[1][1] = x[2];
        } else {
            if (modo == 1) continue;
            int x[4]; bool rp = false; for (int i = 0; i < 4; ++i) { x[i] = al(g, 0, c - 3); for (int j = 0; j < i; ++j) if (x[j] == x[i]) rp = true; }
            if (rp) continue;
            Q[0][0] = std::min(x[0], x[1]); Q[0][1] = std::max(x[0], x[1]); Q[1][0] = std::min(x[2], x[3]); Q[1][1] = std::max(x[2], x[3]);
        }
        bool bien = true;
        for (int i = 0; i < 2; ++i) if (!(Q[i][1] > s && !(r <= Q[i][0] && Q[i][0] <= s))) bien = false;
        if (!bien) continue;
        if (Q[0][1] > Q[1][1]) { std::swap(Q[0][0], Q[1][0]); std::swap(Q[0][1], Q[1][1]); }
        std::memcpy(w.Q, Q, sizeof Q);
        return true;
    }
    return false;
}
// Primera condición que falla: 'R', 'S', 'M', 'A', 'C'. 0 si no falla ninguna. pos: número de bloque de cada letra.
static int salida(const int* pos, const Ventana& w) {
    int p = w.p, h = w.h, r = w.r, s = w.s;
    int lo = std::min(pos[p], pos[h]), hi = std::max(pos[p], pos[h]);
    if (!(lo < pos[r] && pos[r] < hi && lo < pos[s] && pos[s] < hi)) return 'R';
    char lado[2]; int esp[4] = {p, h, r, s};
    for (int i = 0; i < 2; ++i) {
        int a = w.Q[i][0], b = w.Q[i][1], q = pos[a]; bool antes = false, despues = false;
        for (int x : esp) { if (x == a || x == b) continue; if (pos[x] < q) antes = true; if (pos[x] > q) despues = true; }
        if (antes && despues) return 'S';
        lado[i] = despues ? 'I' : 'D';
    }
    if (lado[0] == lado[1]) return 'M';
    for (int i = 0; i < 2; ++i) {
        int a = w.Q[i][0], b = w.Q[i][1], q = pos[a], afuera = 0;
        for (int j = 0; j < 4; ++j) { int x = w.cima[j]; if (x == p || x == a || x == b) continue; if (lado[i] == 'I' ? pos[x] < q : pos[x] > q) ++afuera; }
        if (afuera >= (a < r ? 1 : 2)) return 'A';
    }
    int rho = std::abs(pos[r] - pos[p]) > std::abs(pos[s] - pos[p]) ? r : s;
    int l2 = std::min(pos[p], pos[rho]), h2 = std::max(pos[p], pos[rho]);
    for (int j = 0; j < 4; ++j) { int x = w.cima[j]; if (x == p) continue; if (l2 < pos[x] && pos[x] < h2) return 'C'; }
    return 0;
}
static void texto(const std::vector<mask>& S) {
    for (mask x : S) { if (pc(x) == 2) { int a = __builtin_ctz(x), b = 31 - __builtin_clz(x); std::printf("[%d %d] ", a, b); } else std::printf("%d ", __builtin_ctz(x)); }
}
static bool sirve_lit(mask p, mask v, int g) {
    int kp = pc(p), kv = pc(v);
    if (kv == kp) return leq(p, v);
    if (kv == kp + 1) return leq(v, p | (1u << g));
    return false;
}
static bool transicion_lit(const std::vector<mask>& D, const std::vector<mask>& E, int g) {
    mask pe[24]; int ne = 0; mask acc = 0;
    for (size_t i = 0; i + 1 < E.size(); ++i) { acc |= E[i]; pe[ne++] = acc; }
    acc = 0;
    for (size_t i = 0; i + 1 < D.size(); ++i) {
        acc |= D[i]; bool ok = false;
        for (int j = 0; j < ne && !ok; ++j) ok = sirve_lit(acc, pe[j], g);
        if (!ok) return false;
    }
    return true;
}
// Autoprueba: letras 0..m-1 en C, con cero a dos parejas al azar. B y E con dos parejas al azar cada una.
static int autoprueba(long long casos, long long semilla) {
    Rng g(semilla); static Cadena K; Viva viva;
    long long vivas = 0, muertas = 0, con = 0, sin = 0, mal = 0;
    for (long long it = 0; it < casos; ++it) {
        int m = al(g, 6, 8);                                  // letras de C; B tiene m+1 y E tiene m+2
        int parB[2][2], parE[2][2];
        for (int nivel = 0; nivel < 2; ++nivel) {
            int tope = nivel == 0 ? m : m + 1;                // letras 0..tope; la más pesada puede ir en una pareja
            int x[4]; bool rep = true;
            while (rep) { rep = false; for (int i = 0; i < 4; ++i) { x[i] = al(g, 0, tope); for (int j = 0; j < i; ++j) if (x[j] == x[i]) rep = true; } }
            int (*par)[2] = nivel == 0 ? parB : parE;
            par[0][0] = std::min(x[0], x[1]); par[0][1] = std::max(x[0], x[1]); par[1][0] = std::min(x[2], x[3]); par[1][1] = std::max(x[2], x[3]);
            if (nivel == 1 && (it & 1)) {                     // la mitad de los casos: parejas de E livianas y separadas
                rep = true;
                while (rep) { rep = false; for (int i = 0; i < 4; ++i) { x[i] = al(g, 0, 5); for (int j = 0; j < i; ++j) if (x[j] == x[i]) rep = true; } }
                std::sort(x, x + 4); par[0][0] = x[0]; par[0][1] = x[1]; par[1][0] = x[2]; par[1][1] = x[3];
            }
        }
        if (it & 1) {                                         // la mitad de los casos: parejas de B separadas
            int x[4]; bool rep = true;
            while (rep) { rep = false; for (int i = 0; i < 4; ++i) { x[i] = al(g, 0, m - 1); for (int j = 0; j < i; ++j) if (x[j] == x[i]) rep = true; } }
            std::sort(x, x + 4); parB[0][0] = x[0]; parB[0][1] = x[1]; parB[1][0] = x[2]; parB[1][1] = x[3];
        }
        Destino dB, dE; destino(m + 1, parB, dB); destino(m + 2, parE, dE); K.ventana(&dE);
        std::vector<mask> C;
        for (int intento = 0; intento < 2000; ++intento) {
            C.clear();
        std::vector<int> letras; for (int z = 0; z < m; ++z) letras.push_back(z);
        for (size_t i = letras.size() - 1; i > 0; --i) std::swap(letras[i], letras[(size_t)(g() % (i + 1))]);
        int np = al(g, 0, 2);
        while (np-- > 0 && letras.size() >= 2) { mask b = 1u << letras.back(); letras.pop_back(); b |= 1u << letras.back(); letras.pop_back(); C.push_back(b); }
        for (int z : letras) C.push_back(1u << z);
        for (size_t i = C.size() - 1; i > 0; --i) std::swap(C[i], C[(size_t)(g() % (i + 1))]);
            if (!(it & 1)) break;
            // En los casos impares C queda en la excepción: las letras de la pareja pesada, entre las de la liviana.
            int pos[32]; for (size_t q = 0; q < C.size(); ++q) for (int z = 0; z < m; ++z) if (C[q] >> z & 1) pos[z] = (int)q;
            int lo = std::min(pos[parB[0][0]], pos[parB[0][1]]), hi = std::max(pos[parB[0][0]], pos[parB[0][1]]); bool exc = true;
            for (int z = parB[1][0]; z <= parB[1][1] && z < m; ++z) if (!(lo < pos[z] && pos[z] < hi)) exc = false;
            if (exc) break;
        }
        Origen oC; origen(C.data(), (int)C.size(), oC); viva.prepara(&oC, &dB);
        bool v1 = viva.rec(0, 0); int c1 = v1 ? K.corre(&oC, &dB, &viva, 1LL << 60) : 0;
        // definición literal
        std::vector<mask> B(dB.bl, dB.bl + dB.nb), E0(dE.bl, dE.bl + dE.nb); std::sort(B.begin(), B.end()); std::sort(E0.begin(), E0.end());
        bool v2 = false, c2 = false;
        do {
            if (!transicion_lit(C, B, m)) continue;
            v2 = true; std::vector<mask> E = E0;
            do { if (transicion_lit(B, E, m + 1)) { c2 = true; break; } } while (std::next_permutation(E.begin(), E.end()));
        } while (!c2 && std::next_permutation(B.begin(), B.end()));
        if (v1 != v2 || (c1 == 1) != c2) { ++mal; std::printf("DIFERENCIA en el caso %lld\n", it); }
        if (v2) ++vivas; else ++muertas;
        if (v2) { if (c2) ++con; else ++sin; }
    }
    std::printf("autoprueba, semilla %lld: casos %lld; sin continuacion %lld; con continuacion %lld; con cadena %lld; sin cadena %lld; diferencias %lld\n", semilla, casos, muertas, vivas, con, sin, mal);
    std::printf(mal ? "HAY DIFERENCIAS\n" : "TODO BIEN\n");
    return mal ? 1 : 0;
}
// Segunda autoprueba: fallas de dos pasos. Ventanas de tipo L con cero o una pareja en W_{c-2}; C en el régimen.
// Cada C con continuación y sin cadena se repite con la definición literal.
static int fallas(int c, long long casos, long long semilla, int confirma) {
    Rng g(semilla); static Cadena K; Viva viva;
    long long vivas = 0, sin = 0, vistas = 0, mal = 0;
    for (long long it = 0; it < casos; ++it) {
        int h = al(g, 4, c - 5), r = al(g, h + 1, c - 3), s2 = al(g, h + 1, c - 3); if (r == s2) continue; if (r > s2) std::swap(r, s2);
        int t[4]; bool rep = false; for (int i = 0; i < 4; ++i) { t[i] = al(g, 0, h - 1); for (int j = 0; j < i; ++j) if (t[j] == t[i]) rep = true; }
        if (rep) continue; std::sort(t, t + 4); int p = al(g, 0, h - 1);
        int parB[2][2] = {{p, h}, {r, s2}}, parE[2][2] = {{t[0], t[1]}, {t[2], t[3]}};
        Destino dB, dE; destino(c - 1, parB, dB); destino(c, parE, dE); K.ventana(&dE);
        std::vector<int> letras; for (int z = 0; z <= c - 3; ++z) letras.push_back(z);
        for (size_t i = letras.size() - 1; i > 0; --i) std::swap(letras[i], letras[(size_t)(g() % (i + 1))]);
        std::vector<mask> C; if (al(g, 0, 1)) { mask b = 1u << letras.back(); letras.pop_back(); b |= 1u << letras.back(); letras.pop_back(); C.push_back(b); }
        for (int z : letras) C.push_back(1u << z);
        for (int k = 0; k < 40; ++k) {
            for (size_t i = C.size() - 1; i > 0; --i) std::swap(C[i], C[(size_t)(g() % (i + 1))]);
            int pos[32]; for (size_t q = 0; q < C.size(); ++q) for (int z = 0; z <= c - 3; ++z) if (C[q] >> z & 1) pos[z] = (int)q;
            int lo = std::min(pos[p], pos[h]), hi = std::max(pos[p], pos[h]);
            if (!(lo < pos[r] && pos[r] < hi && lo < pos[s2] && pos[s2] < hi)) continue;
            Origen oC; origen(C.data(), (int)C.size(), oC); viva.prepara(&oC, &dB);
            if (!viva.rec(0, 0)) continue;
            ++vivas;
            if (K.corre(&oC, &dB, &viva, 1LL << 60) != 0) continue;
            ++sin;
            if (vistas >= confirma) continue;
            ++vistas;
            std::vector<mask> B(dB.bl, dB.bl + dB.nb), E0(dE.bl, dE.bl + dE.nb); std::sort(B.begin(), B.end()); std::sort(E0.begin(), E0.end());
            long long nb = 0; bool cad = false;
            do {
                if (!transicion_lit(C, B, c - 2)) continue;
                ++nb; std::vector<mask> E = E0;
                do { if (transicion_lit(B, E, c - 1)) { cad = true; break; } } while (std::next_permutation(E.begin(), E.end()));
            } while (!cad && std::next_permutation(B.begin(), B.end()));
            std::printf("  falla: cima %d %d %d %d; p h r s = %d %d %d %d; C = ", t[0], t[1], t[2], t[3], p, h, r, s2); texto(C);
            std::printf("; literal: continuaciones %lld, cadena %s\n", nb, cad ? "SI" : "no"); std::fflush(stdout);
            if (cad || nb == 0) ++mal;
        }
    }
    std::printf("fallas, c=%d, semilla %lld: C con continuacion %lld; sin cadena %lld; repetidas con la definicion literal %lld; diferencias %lld\n", c, semilla, vivas, sin, vistas, mal);
    std::printf(mal ? "HAY DIFERENCIAS\n" : "TODO BIEN\n");
    return mal ? 1 : 0;
}
int main(int argc, char** argv) {
    if (argc >= 5 && std::strcmp(argv[1], "fallas") == 0) return fallas(std::atoi(argv[2]), std::atoll(argv[3]), std::atoll(argv[4]), argc > 5 ? std::atoi(argv[5]) : 5);
    if (argc >= 4 && std::strcmp(argv[1], "prueba") == 0) return autoprueba(std::atoll(argv[2]), std::atoll(argv[3]));
    if (argc < 5) { std::printf("uso: ./w cmin cmax ventanas semilla [modo] [esq] [ins] [tope]\n"); return 2; }
    int cmin = std::atoi(argv[1]), cmax = std::atoi(argv[2]); long long nv = std::atoll(argv[3]); Rng g(std::atoll(argv[4]));
    int modo = argc > 5 ? std::atoi(argv[5]) : 0, nesq = argc > 6 ? std::atoi(argv[6]) : 20, nins = argc > 7 ? std::atoi(argv[7]) : 20;
    long long tope = argc > 8 ? std::atoll(argv[8]) : 2000000;
    long long ventanas = 0, esqueletos = 0, sin_salida = 0, vivas = 0, con = 0, sin = 0, cortadas = 0;
    long long vivas_gen[8] = {0}, sinsal_gen[8] = {0};
    static Cadena K; Viva viva;
    int ver = std::getenv("VER") ? std::atoi(std::getenv("VER")) : 0;
    for (long long v = 0; v < nv; ++v) {
        Ventana w; int c = al(g, cmin, cmax);
        if (!ventana_al_azar(g, c, modo, w)) continue;
        ++ventanas;
        mask esp = 0; for (int i = 0; i < 4; ++i) esp |= 1u << w.cima[i];
        esp |= (1u << w.p) | (1u << w.h) | (1u << w.r) | (1u << w.s);
        for (int i = 0; i < 2; ++i) esp |= (1u << w.Q[i][0]) | (1u << w.Q[i][1]);
        std::vector<mask> esq; mask enQ = 0;
        for (int i = 0; i < 2; ++i) { mask b = (1u << w.Q[i][0]) | (1u << w.Q[i][1]); esq.push_back(b); enQ |= b; }
        std::vector<int> gen;
        for (int z = 0; z <= c - 3; ++z) { if (enQ >> z & 1) continue; if (esp >> z & 1) esq.push_back(1u << z); else gen.push_back(z); }
        Destino dB, dE; int parB[2][2] = {{w.p, w.h}, {w.r, w.s}}, parE[2][2] = {{w.cima[0], w.cima[1]}, {w.cima[2], w.cima[3]}};
        destino(c - 1, parB, dB); destino(c, parE, dE); K.ventana(&dE);
        int hechos = 0;
        for (int it = 0; it < 4000 * nesq && hechos < nesq; ++it) {
            for (size_t i = esq.size() - 1; i > 0; --i) std::swap(esq[i], esq[(size_t)(g() % (i + 1))]);
            int pos[32];
            for (size_t i = 0; i < esq.size(); ++i) for (int z = 0; z <= c - 3; ++z) if (esq[i] >> z & 1) pos[z] = (int)i;
            if (salida(pos, w)) continue;
            ++hechos; ++esqueletos;
            for (int k = 0; k < nins; ++k) {
                std::vector<mask> C = esq;
                for (int z : gen) C.insert(C.begin() + (long)(g() % (C.size() + 1)), 1u << z);
                ++sin_salida; ++sinsal_gen[std::min((int)gen.size(), 7)];
                Origen oC; origen(C.data(), (int)C.size(), oC);
                viva.prepara(&oC, &dB);
                if (!viva.rec(0, 0)) continue;
                ++vivas; ++vivas_gen[std::min((int)gen.size(), 7)];
                int res = K.corre(&oC, &dB, &viva, tope);
                if (res == 1 && ver > 0) { --ver; std::printf("VER c=%d cima=%d %d %d %d phrs=%d %d %d %d Q=%d %d %d %d C= ", c, w.cima[0], w.cima[1], w.cima[2], w.cima[3], w.p, w.h, w.r, w.s, w.Q[0][0], w.Q[0][1], w.Q[1][0], w.Q[1][1]); texto(C); std::printf("| B= "); for (int q = 0; q < K.nord; ++q) { mask x = K.ordenB[q]; if (pc(x) == 2) std::printf("[%d %d] ", __builtin_ctz(x), 31 - __builtin_clz(x)); else std::printf("%d ", __builtin_ctz(x)); } std::printf("\n"); }
                if (res == 1) ++con; else if (res < 0) ++cortadas; else {
                    ++sin;
                    std::printf("SIN CADENA c=%d cima=%d %d %d %d p h r s=%d %d %d %d Q={%d,%d} {%d,%d} C= ", c, w.cima[0], w.cima[1], w.cima[2], w.cima[3], w.p, w.h, w.r, w.s, w.Q[0][0], w.Q[0][1], w.Q[1][0], w.Q[1][1]);
                    texto(C); std::printf("\n"); std::fflush(stdout);
                }
            }
        }
    }
    std::printf("c=%d..%d modo=%d semilla=%s: ventanas %lld; esqueletos sin salida %lld; C sin salida %lld; con continuacion %lld; con cadena %lld; SIN CADENA %lld; cortadas %lld\n",
                cmin, cmax, modo, argv[4], ventanas, esqueletos, sin_salida, vivas, con, sin, cortadas);
    std::printf("  por cantidad de genericas (C sin salida / con continuacion):");
    for (int i = 0; i < 8; ++i) if (sinsal_gen[i]) std::printf(" %d: %lld / %lld;", i, sinsal_gen[i], vivas_gen[i]);
    std::printf("\n");
    return 0;
}
