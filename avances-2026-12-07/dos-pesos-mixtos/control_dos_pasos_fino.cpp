// Control de ONCE_PUNTOS_POR_CAPAS.md, §7 («Forma de las fallas»). Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Lema de dos pasos con dos parejas SEPARADAS en la palabra de arriba. Es el mismo recorrido que
// control_dos_pasos.cpp en modo 2, con otro programa: no guarda las continuaciones y corta antes.
// Tres palabras seguidas W_{c-2}, W_{c-1}, W_c del orden puro, con la transición de un lado.
// Las letras de W_c son 0, ..., c - 1. El programa escribe g = c - 1.
// Un caso es: una terna de emparejamientos compatibles (m1 de W_{c-2}, m2 de W_{c-1}, m3 de W_c),
// con m3 de exactamente dos parejas separadas, y una disposición C de W_{c-2} con alguna continuación
// en W_{c-1} (C «viva»). El caso falla si ninguna cadena C -> B -> E existe.
//
// Para cada C recorre sus continuaciones B una por una. Lleva la lista de las palabras de arriba que
// todavía no tienen cadena. Corta cuando la lista queda vacía.
// Atajo (Lema P de la nota, punto 2): sean {u, v} la pareja liviana y {x, y} la pesada. Si alguna letra
// z de B con x <= z <= y no tiene su bloque estrictamente entre los de u y v, B tiene continuación.
// Fuera de ese atajo busca la continuación E de forma exhaustiva.
// Con el tercer argumento en 1 no usa el atajo: busca siempre. Sirve para controlar el atajo.
//
// Uso: ./control_dos_pasos_fino g hilos [sin_atajo]
// Compilar: c++ -O2 -std=c++17 -pthread -o control_dos_pasos_fino control_dos_pasos_fino.cpp
// Cada falla sale en una línea «FALLA c=... m1: ... | m2: ... | m3: ... | C (prefijos): ...».
// Un prefijo se escribe en hexadecimal como máscara de letras: 1c es {2, 3, 4}.

#include <algorithm>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <thread>
#include <vector>
using namespace std;
typedef uint32_t u32;
typedef vector<pair<int, int>> Emp;

static int G;
static vector<uint8_t> DOM;
static int NB;
static inline bool dom(u32 x, u32 y) { return DOM[((size_t)x << NB) | y]; }
static inline bool sirve(u32 P, u32 V, int gp) {
    int a = __builtin_popcount(P), b = __builtin_popcount(V);
    if (a == b) return dom(P, V);
    if (b == a + 1) return dom(V, P | (1u << gp));
    return false;
}

static void rec_emp(int m, u32 libres, Emp &act, vector<Emp> &res) {
    if (!libres) {
        res.push_back(act);
        return;
    }
    int x = __builtin_ctz(libres);
    rec_emp(m, libres & ~(1u << x), act, res);
    for (int y = x + 1; y < m; y++)
        if (libres >> y & 1) {
            act.push_back({x, y});
            rec_emp(m, libres & ~(1u << x) & ~(1u << y), act, res);
            act.pop_back();
        }
}
static void emparejamientos(int m, vector<Emp> &res) {
    Emp act;
    rec_emp(m, (1u << m) - 1, act, res);
}

static vector<u32> bloques(int m, const Emp &e) {
    vector<u32> b;
    u32 us = 0;
    for (auto &p : e) {
        b.push_back(1u << p.first | 1u << p.second);
        us |= 1u << p.first | 1u << p.second;
    }
    for (int x = 0; x < m; x++)
        if (!(us >> x & 1)) b.push_back(1u << x);
    return b;
}

// ¿comparten dos puntos una terna (a, b, c1) de e1 y una (c, d, c2) de e2?  c1 < c2.
static bool compatibles(const Emp &e1, int c1, const Emp &e2, int c2) {
    (void)c2;
    for (auto &p : e1)
        for (auto &q : e2) {
            int com = (p.first == q.first) + (p.first == q.second) + (p.second == q.first) + (p.second == q.second);
            com += (q.first == c1) + (q.second == c1);
            if (com > 1) return false;
        }
    return true;
}

// Enumera las disposiciones nuevas (cadenas de prefijos) que siguen a `viejos`. Llama a f(cadena); si f devuelve true, corta.
template <class F>
static bool extensiones(const vector<u32> &viejos, const vector<u32> &bl, int gp, F &&f) {
    int m = bl.size();
    vector<u32> pref;
    pref.reserve(m);
    u32 usado = 0;
    struct Rec {
        const vector<u32> &viejos, &bl;
        int gp, m;
        vector<u32> &pref;
        u32 &usado;
        F &f;
        bool rec(int pend, u32 actual) {
            if ((int)pref.size() == m) {
                if (pend == (int)viejos.size()) return f(pref);
                return false;
            }
            for (int j = 0; j < m; j++) {
                if (usado >> j & 1) continue;
                u32 v = actual | bl[j];
                int s = __builtin_popcount(v);
                int q = pend;
                bool bien = true;
                while (q < (int)viejos.size() && __builtin_popcount(viejos[q]) < s) {
                    if (__builtin_popcount(viejos[q]) == s - 1 && sirve(viejos[q], v, gp)) q++;
                    else {
                        bien = false;
                        break;
                    }
                }
                if (!bien) continue;
                if (q < (int)viejos.size() && __builtin_popcount(viejos[q]) == s && sirve(viejos[q], v, gp)) q++;
                usado |= 1u << j;
                pref.push_back(v);
                bool r = rec(q, v);
                pref.pop_back();
                usado &= ~(1u << j);
                if (r) return true;
            }
            return false;
        }
    } R{viejos, bl, gp, m, pref, usado, f};
    return R.rec(0, 0);
}

struct Arriba {
    Emp m3;
    int u, v;        // pareja liviana
    u32 rango;       // letras z de B con x <= z <= y
    vector<u32> b3;
};

int main(int argc, char **argv) {
    G = atoi(argv[1]);
    int hilos = argc > 2 ? atoi(argv[2]) : 1;
    bool sin_atajo = argc > 3 && atoi(argv[3]) == 1;
    int T = G + 1;
    NB = T;   // letras 0..G
    DOM.assign((size_t)1 << (2 * NB), 0);
    for (u32 x = 0; x < (1u << NB); x++)
        for (u32 y = 0; y < (1u << NB); y++) {
            bool bien = true;
            for (int w = 0; w < NB && bien; w++)
                if (__builtin_popcount(x >> w) > __builtin_popcount(y >> w)) bien = false;
            DOM[((size_t)x << NB) | y] = bien;
        }
    vector<Emp> M1, M2, M3;
    emparejamientos(G - 1, M1);
    emparejamientos(G, M2);
    emparejamientos(G + 1, M3);
    vector<Arriba> SEP;   // cada pareja se guarda como (menor, mayor)
    for (auto &m3 : M3) {
        if (m3.size() != 2) continue;
        int liv;
        if (m3[0].second < m3[1].first) liv = 0;
        else if (m3[1].second < m3[0].first) liv = 1;
        else continue;
        Arriba a;
        a.m3 = m3;
        a.u = m3[liv].first;
        a.v = m3[liv].second;
        int x = m3[1 - liv].first, y = m3[1 - liv].second;
        a.rango = 0;
        for (int z = x; z <= y; z++)
            if (z != G) a.rango |= 1u << z;
        a.b3 = bloques(G + 1, m3);
        SEP.push_back(a);
    }
    vector<pair<int, int>> pares;
    for (int i = 0; i < (int)M1.size(); i++)
        for (int j = 0; j < (int)M2.size(); j++)
            if (compatibles(M1[i], G - 1, M2[j], G)) pares.push_back({i, j});
    vector<long> tpal(hilos, 0), tcas(hilos, 0), tfal(hilos, 0);
    atomic<size_t> sig(0);
    mutex mu;
    auto trabajo = [&](int h) {
        vector<int> comp, pend;
        vector<int> lugar(NB);
        for (;;) {
            size_t k = sig.fetch_add(1);
            if (k >= pares.size()) break;
            const Emp &m1 = M1[pares[k].first], &m2 = M2[pares[k].second];
            comp.clear();
            for (int t = 0; t < (int)SEP.size(); t++)
                if (compatibles(m1, G - 1, SEP[t].m3, T) && compatibles(m2, G, SEP[t].m3, T)) comp.push_back(t);
            tpal[h] += comp.size();
            if (comp.empty()) continue;
            vector<u32> b1 = bloques(G - 1, m1), b2 = bloques(G, m2);
            vector<int> ord(b1.size());
            for (size_t i = 0; i < ord.size(); i++) ord[i] = i;
            do {
                vector<u32> C;
                u32 a = 0;
                for (int i : ord) {
                    a |= b1[i];
                    C.push_back(a);
                }
                pend = comp;
                bool viva = false;
                extensiones(C, b2, G - 1, [&](const vector<u32> &B) {
                    viva = true;
                    u32 ant = 0;
                    for (int i = 0; i < (int)B.size(); i++) {
                        u32 bl = B[i] & ~ant;
                        while (bl) {
                            int z = __builtin_ctz(bl);
                            lugar[z] = i;
                            bl &= bl - 1;
                        }
                        ant = B[i];
                    }
                    size_t w = 0;
                    for (size_t r = 0; r < pend.size(); r++) {
                        const Arriba &A = SEP[pend[r]];
                        int lo = lugar[A.u], hi = lugar[A.v];
                        if (lo > hi) swap(lo, hi);
                        u32 entre = (hi > 0 ? B[hi - 1] : 0) & ~B[lo];
                        bool hay;
                        if (!sin_atajo && (A.rango & ~entre)) hay = true;
                        else hay = extensiones(B, A.b3, G, [](const vector<u32> &) { return true; });
                        if (!hay) pend[w++] = pend[r];
                    }
                    pend.resize(w);
                    return pend.empty();
                });
                if (!viva) continue;
                tcas[h] += comp.size();
                if (!pend.empty()) {
                    tfal[h] += pend.size();
                    lock_guard<mutex> lk(mu);
                    for (int t : pend) {
                        const char *fmt = G >= 10 ? " %d,%d" : " %d%d";   // con letras de dos cifras, una coma
                        printf("FALLA c=%d m1:", G + 1);
                        for (auto &q : m1) printf(fmt, q.first, q.second);
                        printf(" | m2:");
                        for (auto &q : m2) printf(fmt, q.first, q.second);
                        printf(" | m3:");
                        for (auto &q : SEP[t].m3) printf(fmt, q.first, q.second);
                        printf(" | C (prefijos):");
                        for (u32 x : C) printf(" %x", x);
                        printf("\n");
                    }
                }
            } while (next_permutation(ord.begin(), ord.end()));
        }
    };
    vector<thread> ths;
    for (int h = 0; h < hilos; h++) ths.emplace_back(trabajo, h);
    for (auto &t : ths) t.join();
    long pal = 0, cas = 0, fal = 0;
    for (int h = 0; h < hilos; h++) {
        pal += tpal[h];
        cas += tcas[h];
        fal += tfal[h];
    }
    printf("c=%d g=%d (letras de W_c: 0..%d) parejas (m1,m2) compatibles=%zu; palabras W_c con dos parejas separadas=%zu%s\n", G + 1, G, G,
           pares.size(), SEP.size(), sin_atajo ? "; sin atajo" : "");
    printf("DOS_PAREJAS_SEPARADAS: ternas_de_palabras=%ld casos_(palabras,C_viva)=%ld fallas_de_dos_pasos=%ld\n", pal, cas, fal);
    return 0;
}
