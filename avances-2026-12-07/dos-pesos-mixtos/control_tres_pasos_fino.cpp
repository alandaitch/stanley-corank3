// Control de ONCE_PUNTOS_POR_CAPAS.md, §7 («Tres pasos»). Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Lema de tres pasos con dos parejas separadas en la palabra de arriba. Orden puro, transición de un lado.
// Cuatro palabras seguidas W_{c-3}, W_{c-2}, W_{c-1}, W_c. Las letras de W_c son 0, ..., c - 1. El programa escribe g = c - 1.
// Primera parte: las fallas de dos pasos, como en control_dos_pasos_fino.cpp (mismo recorrido, mismo atajo del Lema P).
//   Una disposición C de W_{c-2} es «viva» si tiene alguna continuación en W_{c-1}. Falla en dos pasos si es viva
//   y ninguna cadena C -> B -> E existe.
// Segunda parte, en cada terna de palabras (m1, m2, m3) con fallas de dos pasos: recorre todo emparejamiento m0
//   de W_{c-3} compatible con las otras ternas y toda disposición C0 de W_{c-3} con alguna continuación viva.
//   C0 falla en tres pasos si todas sus continuaciones vivas fallan en dos pasos.
//
// Uso: ./control_tres_pasos_fino g hilos [archivo_de_fallas]
//   Sin archivo recorre todas las ternas de palabras con dos parejas separadas arriba.
//   Con archivo recorre solo las ternas de palabras (m2, m3) que aparecen en sus líneas «FALLA c=...» o «c=...»,
//   con W_{c-2} sin parejas. Recalcula sus fallas de dos pasos y las compara, terna por terna, con las del archivo.
//   Sirve para c = 10: ./control_tres_pasos_fino 9 6 dos_pasos_fallas_c10.txt
// Compilar: c++ -O2 -std=c++17 -pthread -o control_tres_pasos_fino control_tres_pasos_fino.cpp
// Salida: una línea TERNA por terna de palabras con fallas de dos pasos, y los totales.
// Un prefijo se escribe en hexadecimal como máscara de letras: 1c es {2, 3, 4}.

#include <algorithm>
#include <map>
#include <set>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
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
    bool sin_atajo = false;
    int modo = argc > 3 ? 4 : 0;   // 0: todas las ternas de palabras; 4: solo las del archivo, con W_{c-2} sin parejas
    map<pair<Emp, Emp>, long> lista4;   // (m2, m3) -> cantidad de fallas en el archivo
    if (modo == 4) {
        FILE *fl = fopen(argv[3], "r");
        if (!fl) {
            fprintf(stderr, "no se pudo leer %s\n", argv[3]);
            return 1;
        }
        char linea[4096], rotulo[32];
        snprintf(rotulo, sizeof rotulo, "c=%d ", G + 1);
        while (fgets(linea, sizeof linea, fl)) {
            char *pc = strstr(linea, rotulo);
            if (!pc || pc > linea + 6) continue;
            char *p1 = strstr(linea, "m1:"), *p2 = strstr(linea, "| m2:"), *p3 = strstr(linea, "| m3:");
            if (!p1 || !p2 || !p3) continue;
            auto lee = [](char *p, int salto) {   // parejas «ab» o «a,b», hasta la barra
                Emp e;
                p += salto;
                for (;;) {
                    while (*p == ' ') p++;
                    if (*p < '0' || *p > '9') break;
                    int x, y, n;
                    if (sscanf(p, "%d,%d%n", &x, &y, &n) == 2) p += n;
                    else {
                        x = p[0] - '0';
                        y = p[1] - '0';
                        p += 2;
                    }
                    e.push_back({min(x, y), max(x, y)});
                }
                sort(e.begin(), e.end());
                return e;
            };
            if (!lee(p1, 3).empty()) {
                fprintf(stderr, "el archivo tiene una terna con parejas en W_{c-2}: no la recorro\n");
                return 1;
            }
            lista4[{lee(p2, 5), lee(p3, 5)}]++;
        }
        fclose(fl);
    }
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
    vector<Emp> M0;
    emparejamientos(G - 2, M0);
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
            if (compatibles(M1[i], G - 1, M2[j], G)) {
                if (modo == 4) {
                    if (!M1[i].empty()) continue;
                    Emp e2 = M2[j];
                    sort(e2.begin(), e2.end());
                    bool esta = false;
                    for (auto &x : lista4)
                        if (x.first.first == e2) esta = true;
                    if (!esta) continue;
                }
                pares.push_back({i, j});
            }
    vector<long> tpal(hilos, 0), tcas(hilos, 0), tfal(hilos, 0), tcas3(hilos, 0), tfal3(hilos, 0), tter(hilos, 0), tdif(hilos, 0);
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
                if (compatibles(m1, G - 1, SEP[t].m3, T) && compatibles(m2, G, SEP[t].m3, T)) {
                    if (modo == 4) {
                        Emp e2 = m2, e3 = SEP[t].m3;
                        sort(e2.begin(), e2.end());
                        sort(e3.begin(), e3.end());
                        if (!lista4.count({e2, e3})) continue;
                    }
                    comp.push_back(t);
                }
            tpal[h] += comp.size();
            if (comp.empty()) continue;
            vector<u32> b1 = bloques(G - 1, m1), b2 = bloques(G, m2);
            map<int, set<vector<u32>>> malas;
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
                    for (int t : pend) malas[t].insert(C);
                }
            } while (next_permutation(ord.begin(), ord.end()));
            if (malas.empty()) continue;
            // Tres pasos, en cada terna de palabras con fallas de dos pasos.
            map<vector<u32>, bool> viva3;
            for (auto &par : malas) {
                int t = par.first;
                const set<vector<u32>> &F = par.second;
                long casos = 0, f3 = 0;
                for (auto &m0 : M0) {
                    if (!compatibles(m0, G - 2, m1, G - 1) || !compatibles(m0, G - 2, m2, G) || !compatibles(m0, G - 2, SEP[t].m3, T)) continue;
                    vector<u32> b0 = bloques(G - 2, m0);
                    vector<int> o0(b0.size());
                    for (size_t i = 0; i < o0.size(); i++) o0[i] = i;
                    do {
                        vector<u32> C0;
                        u32 a = 0;
                        for (int i : o0) {
                            a |= b0[i];
                            C0.push_back(a);
                        }
                        bool tieneViva = false, tieneBuena = false;
                        extensiones(C0, b1, G - 2, [&](const vector<u32> &C) {
                            bool v;
                            auto it = viva3.find(C);
                            if (it == viva3.end()) {
                                v = extensiones(C, b2, G - 1, [](const vector<u32> &) { return true; });
                                viva3[C] = v;
                            } else v = it->second;
                            if (!v) return false;
                            tieneViva = true;
                            if (!F.count(C)) {
                                tieneBuena = true;
                                return true;
                            }
                            return false;
                        });
                        if (tieneViva) {
                            casos++;
                            if (!tieneBuena) {
                                f3++;
                                lock_guard<mutex> lk(mu);
                                printf("FALLA3 m0:");
                                for (auto &q : m0) printf(" %d,%d", q.first, q.second);
                                printf(" | C0 (prefijos):");
                                for (u32 x : C0) printf(" %x", x);
                                printf(" | m2:");
                                for (auto &q : m2) printf(" %d,%d", q.first, q.second);
                                printf(" | m3:");
                                for (auto &q : SEP[t].m3) printf(" %d,%d", q.first, q.second);
                                printf("\n");
                            }
                        }
                    } while (next_permutation(o0.begin(), o0.end()));
                }
                tcas3[h] += casos;
                tfal3[h] += f3;
                tter[h]++;
                lock_guard<mutex> lk(mu);
                printf("TERNA c=%d m1:", G + 1);
                for (auto &q : m1) printf(" %d,%d", q.first, q.second);
                printf(" | m2:");
                for (auto &q : m2) printf(" %d,%d", q.first, q.second);
                printf(" | m3:");
                for (auto &q : SEP[t].m3) printf(" %d,%d", q.first, q.second);
                printf(" | fallas2=%zu", F.size());
                if (modo == 4) {
                    Emp e2 = m2, e3 = SEP[t].m3;
                    sort(e2.begin(), e2.end());
                    sort(e3.begin(), e3.end());
                    long n = lista4[{e2, e3}];
                    printf(" (archivo: %ld)", n);
                    if (n != (long)F.size()) tdif[h]++;
                }
                printf(" casos3=%ld fallas3=%ld | ejemplo C:", casos, f3);
                for (u32 x : *F.begin()) printf(" %x", x);
                printf("\n");
                fflush(stdout);
            }
        }
    };
    vector<thread> ths;
    for (int h = 0; h < hilos; h++) ths.emplace_back(trabajo, h);
    for (auto &t : ths) t.join();
    long pal = 0, cas = 0, fal = 0, cas3 = 0, fal3 = 0, ter = 0, dif = 0;
    for (int h = 0; h < hilos; h++) {
        pal += tpal[h];
        cas += tcas[h];
        fal += tfal[h];
        cas3 += tcas3[h];
        fal3 += tfal3[h];
        ter += tter[h];
        dif += tdif[h];
    }
    printf("c=%d g=%d (letras de W_c: 0..%d) parejas (m1,m2) recorridas=%zu; palabras W_c con dos parejas separadas=%zu%s\n", G + 1, G, G,
           pares.size(), SEP.size(), modo == 4 ? "; solo las ternas de palabras del archivo" : "");
    printf("DOS_PASOS: ternas_de_palabras=%ld casos_(palabras,C_viva)=%ld fallas_de_dos_pasos=%ld\n", pal, cas, fal);
    if (modo == 4) {
        long enarch = 0;
        for (auto &x : lista4) enarch += x.second;
        printf("ARCHIVO: ternas_de_palabras=%zu fallas=%ld ternas_con_otra_cuenta=%ld ternas_del_archivo_sin_fallas_halladas=%ld\n", lista4.size(), enarch, dif,
               (long)lista4.size() - ter);
    }
    printf("TRES_PASOS: ternas_de_palabras_con_fallas_de_dos_pasos=%ld casos_(m0,C0_con_continuacion_viva)=%ld fallas_de_tres_pasos=%ld\n", ter, cas3, fal3);
    return 0;
}
