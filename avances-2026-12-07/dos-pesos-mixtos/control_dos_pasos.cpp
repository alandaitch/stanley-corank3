// Control de ONCE_PUNTOS_POR_CAPAS.md, §7 («Segundo intento»). Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Lema de dos pasos (FALSO desde c = 7): tres palabras seguidas W_{c-2}, W_{c-1}, W_c del orden puro,
// con la transición de un lado. Las letras de W_c son 0, ..., c - 1. El programa escribe g = c - 1.
// Un caso es: una terna de emparejamientos compatibles (m1 de W_{c-2}, m2 de W_{c-1}, m3 de W_c)
// y una disposición C de W_{c-2} con alguna continuación en W_{c-1} (C «viva»).
// El caso falla si ninguna cadena C -> B -> E existe, con B de W_{c-1} y E de W_c.
// Compatibles: las ternas {x, y, centro} de las tres palabras comparten de a dos a lo sumo un punto.
// Cuenta los casos y las fallas por cantidad de parejas de W_c.
//
// Uso: ./control_dos_pasos g hilos [cada] [ejemplos] [modo]
//   cada = 1 recorre todo; cada = M recorre una de cada M parejas (m1, m2).
//   modo = 0 (por defecto): todas las palabras W_c. modo = 2: solo las W_c con exactamente dos parejas
//   separadas (las dos letras de una son más livianas que las dos de la otra). Por el Lema P de la nota,
//   con dos parejas no separadas alcanza un paso: ahí no hay fallas de dos pasos.
// Compilar: c++ -O2 -std=c++17 -pthread -o control_dos_pasos control_dos_pasos.cpp
// Un prefijo se escribe en hexadecimal como máscara de letras: 1c es {2, 3, 4}.

#include <algorithm>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <mutex>
#include <thread>
#include <vector>
using namespace std;
typedef uint32_t u32;
typedef vector<pair<int, int>> Emp;

static int G;
static vector<uint8_t> DOM;
static int NB;
static int TOPE_EJ = 6;
static int MODO = 0;
static inline bool dom(u32 x, u32 y) { return DOM[((size_t)x << NB) | y]; }
static inline bool sirve(u32 P, u32 V, int gp) {
    int a = __builtin_popcount(P), b = __builtin_popcount(V);
    if (a == b) return dom(P, V);
    if (b == a + 1) return dom(V, P | (1u << gp));
    return false;
}

static void emparejamientos(int m, vector<Emp> &res) {
    Emp act;
    // recursión sobre la letra más chica sin decidir
    struct R {
        static void rec(int m, u32 libres, Emp &act, vector<Emp> &res) {
            if (!libres) {
                res.push_back(act);
                return;
            }
            int x = __builtin_ctz(libres);
            rec(m, libres & ~(1u << x), act, res);
            for (int y = x + 1; y < m; y++)
                if (libres >> y & 1) {
                    act.push_back({x, y});
                    rec(m, libres & ~(1u << x) & ~(1u << y), act, res);
                    act.pop_back();
                }
        }
    };
    R::rec(m, (1u << m) - 1, act, res);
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

struct Cuenta {
    long palabras = 0, casos = 0, fallas = 0;
};

int main(int argc, char **argv) {
    G = atoi(argv[1]);
    int hilos = argc > 2 ? atoi(argv[2]) : 1;
    int cada = argc > 3 ? atoi(argv[3]) : 1;
    int T = G + 1;
    if (argc > 4) TOPE_EJ = atoi(argv[4]);
    if (argc > 5) MODO = atoi(argv[5]);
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
    if (MODO == 2) {   // cada pareja se guarda como (menor, mayor)
        vector<Emp> sep;
        for (auto &m3 : M3)
            if (m3.size() == 2 && (m3[0].second < m3[1].first || m3[1].second < m3[0].first)) sep.push_back(m3);
        M3 = sep;
    }
    vector<pair<int, int>> pares;
    for (int i = 0; i < (int)M1.size(); i++)
        for (int j = 0; j < (int)M2.size(); j++)
            if (compatibles(M1[i], G - 1, M2[j], G)) pares.push_back({i, j});
    int maxp = (G + 1) / 2;
    vector<vector<Cuenta>> tot(hilos, vector<Cuenta>(maxp + 1));
    atomic<size_t> sig(0);
    mutex mu;
    vector<int> impresos(maxp + 1, 0);
    auto trabajo = [&](int h) {
        for (;;) {
            size_t k = sig.fetch_add(1);
            if (k >= pares.size()) break;
            if (k % cada) continue;
            const Emp &m1 = M1[pares[k].first], &m2 = M2[pares[k].second];
            vector<u32> b1 = bloques(G - 1, m1), b2 = bloques(G, m2);
            // todas las C y sus continuaciones B (índices en una tabla de cadenas distintas)
            map<vector<u32>, int> idB;
            vector<vector<u32>> cadenasB;
            vector<vector<u32>> listaC;
            vector<vector<int>> contC;
            vector<int> ord(b1.size());
            for (size_t i = 0; i < ord.size(); i++) ord[i] = i;
            do {
                vector<u32> C;
                u32 a = 0;
                for (int i : ord) {
                    a |= b1[i];
                    C.push_back(a);
                }
                vector<int> cs;
                extensiones(C, b2, G - 1, [&](const vector<u32> &B) {
                    auto it = idB.find(B);
                    int id;
                    if (it == idB.end()) {
                        id = cadenasB.size();
                        idB[B] = id;
                        cadenasB.push_back(B);
                    } else id = it->second;
                    cs.push_back(id);
                    return false;
                });
                listaC.push_back(C);
                contC.push_back(cs);
            } while (next_permutation(ord.begin(), ord.end()));
            vector<int8_t> memo(cadenasB.size());
            for (auto &m3 : M3) {
                if (!compatibles(m1, G - 1, m3, T) || !compatibles(m2, G, m3, T)) continue;
                int p = m3.size();
                vector<u32> b3 = bloques(G + 1, m3);
                Cuenta &c = tot[h][p];
                c.palabras++;
                fill(memo.begin(), memo.end(), -1);
                for (size_t ic = 0; ic < listaC.size(); ic++) {
                    if (contC[ic].empty()) continue;
                    c.casos++;
                    bool bien = false;
                    for (int id : contC[ic]) {
                        if (memo[id] < 0) memo[id] = extensiones(cadenasB[id], b3, G, [](const vector<u32> &) { return true; }) ? 1 : 0;
                        if (memo[id]) {
                            bien = true;
                            break;
                        }
                    }
                    if (!bien) {
                        c.fallas++;
                        lock_guard<mutex> lk(mu);
                        if (impresos[p] < TOPE_EJ) {
                            impresos[p]++;
                            printf("EJEMPLO parejas_arriba=%d m1:", p);
                            for (auto &q : m1) printf(" %d%d", q.first, q.second);
                            printf(" | m2:");
                            for (auto &q : m2) printf(" %d%d", q.first, q.second);
                            printf(" | m3:");
                            for (auto &q : m3) printf(" %d%d", q.first, q.second);
                            printf(" | C (prefijos):");
                            for (u32 x : listaC[ic]) printf(" %x", x);
                            printf("\n");
                        }
                    }
                }
            }
        }
    };
    vector<thread> ths;
    for (int h = 0; h < hilos; h++) ths.emplace_back(trabajo, h);
    for (auto &t : ths) t.join();
    printf("c=%d g=%d (letras de W_c: 0..%d) parejas (m1,m2) compatibles=%zu, una de cada %d\n", G + 1, G, G, pares.size(), cada);
    if (MODO == 2) printf("MODO 2: solo palabras W_c con exactamente dos parejas separadas (%zu emparejamientos)\n", M3.size());
    for (int p = 0; p <= maxp; p++) {
        Cuenta s;
        for (int h = 0; h < hilos; h++) {
            s.palabras += tot[h][p].palabras;
            s.casos += tot[h][p].casos;
            s.fallas += tot[h][p].fallas;
        }
        printf("PAREJAS_ARRIBA %d sueltas %d: ternas_de_palabras=%ld casos_(palabras,C_viva)=%ld fallas_de_dos_pasos=%ld\n", p, G + 1 - 2 * p, s.palabras,
               s.casos, s.fallas);
    }
    return 0;
}
