// Control de TRES_PASOS_UNA_PAREJA.md. Ningún humano revisó este archivo.
// Comprueba casos finitos. La reducción a casos irreducibles está probada a mano en la nota.
//
// Modelo: orden por peso puro y pila de un lado. La palabra W_m tiene las letras 0..m-1 y un
// emparejamiento parcial. Una disposición es un orden de sus bloques. Los conjuntos son máscaras.
// Un prefijo nuevo V sirve a uno viejo P si (i) |V| = |P| y P <= V, o (ii) |V| = |P| + 1 y V <= P + g.
// Acá <= es el orden de Gale y g es la letra nueva.
//
// Caso: un número c, una pareja {p, q} con p < q <= c-3, y dos palabras W_{c-1} y W_c con a lo sumo
// dos parejas cada una. La palabra W_{c-2} tiene la sola pareja {p, q}.
// Lista ordenada L_S, con S un subconjunto de {0..p-1}: las letras de S en orden creciente, el bloque
// [p q], y las demás letras de W_{c-2} en orden creciente.
// Cadena: disposiciones B de W_{c-1} y E de W_c con L_S -> B -> E.
// Letra genérica: z <= c-4, distinta de p y de q, suelta en W_{c-1} y en W_c.
// Caso irreducible: sin letras genéricas. Caso excluido: {p, q} es una pareja de W_c.
//
// El programa recorre los casos y busca una cadena desde cada lista ordenada.
// Revisa cada cadena hallada con la definición literal de transición.
// Cuenta aparte los casos excluidos: ahí una lista sin cadena no es una falla del teorema.
//
// Uso: ./control_tres_pasos_una_pareja c [t] [mod res]
//   Sin la letra t recorre solo los casos irreducibles. Con t recorre todos los casos.
//   mod y res: reparte las palabras W_{c-1} entre procesos. Las cuentas se suman.
// Compilar: c++ -O2 -std=c++17 -o control_tres_pasos_una_pareja control_tres_pasos_una_pareja.cpp

#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <string>
#include <vector>
using namespace std;
typedef uint32_t M;
typedef vector<M> Disp;
typedef vector<pair<int, int>> Emp;

static inline int pc(M x) { return __builtin_popcount(x); }

// Orden de Gale: x <= y si, para todo umbral, x tiene a lo sumo tantas letras sobre el umbral como y.
static inline bool leq(M x, M y, int m) {
    for (int t = 0; t < m; t++) if (pc(x >> t) > pc(y >> t)) return false;
    return true;
}

// Prefijos propios y no vacíos de una disposición.
static vector<M> prefijos(const Disp& d) {
    vector<M> r; M acc = 0;
    for (size_t i = 0; i + 1 < d.size(); i++) { acc |= d[i]; r.push_back(acc); }
    return r;
}

// Definición literal: cada prefijo de D tiene un servidor entre los prefijos de E.
static bool sirve(M p, M v, int g, int m) {
    if (pc(v) == pc(p)) return leq(p, v, m);
    if (pc(v) == pc(p) + 1) return leq(v, p | (1u << g), m);
    return false;
}
static bool transicion(const Disp& D, const Disp& E, int g, int m) {
    vector<M> pd = prefijos(D), pe = prefijos(E);
    for (M p : pd) {
        bool hay = false;
        for (M v : pe) if (sirve(p, v, g, m)) { hay = true; break; }
        if (!hay) return false;
    }
    return true;
}

// Recorre las continuaciones de una disposición: los órdenes de los bloques nuevos que sirven a
// todos sus prefijos. La función f devuelve true para cortar.
struct Busca {
    const vector<M>& viejos; const vector<M>& bl; int g, m;
    int nb, nv; vector<int> tam, tv; vector<char> usado; Disp orden;
    function<bool(const Disp&)> f; bool corte;
    Busca(const vector<M>& v, const vector<M>& b, int g_, int m_) : viejos(v), bl(b), g(g_), m(m_) {
        nb = bl.size(); nv = viejos.size();
        for (M x : bl) tam.push_back(pc(x));
        for (M x : viejos) tv.push_back(pc(x));
        usado.assign(nb, 0); corte = false;
    }
    void rec(M acc, int s, int q, int puestos) {
        if (corte) return;
        if (puestos == nb) { if (q == nv) { if (f(orden)) corte = true; } return; }
        for (int j = 0; j < nb && !corte; j++) {
            if (usado[j]) continue;
            M v = acc | bl[j]; int s2 = s + tam[j];
            int q2 = q; bool bien = true;
            // Los prefijos viejos más chicos que el nuevo: su última oportunidad es la regla (ii).
            while (q2 < nv && tv[q2] < s2) {
                if (tv[q2] == s2 - 1 && leq(v, viejos[q2] | (1u << g), m)) q2++;
                else { bien = false; break; }
            }
            if (!bien) continue;
            // El prefijo viejo del mismo tamaño: regla (i). Si no sirve, queda para el paso siguiente.
            if (q2 < nv && tv[q2] == s2 && puestos + 1 < nb && leq(viejos[q2], v, m)) q2++;
            usado[j] = 1; orden.push_back(bl[j]);
            rec(v, s2, q2, puestos + 1);
            orden.pop_back(); usado[j] = 0;
        }
    }
    void corre(function<bool(const Disp&)> ff) { f = ff; corte = false; orden.clear(); rec(0, 0, 0, 0); }
};

// Emparejamientos de las letras 0..m-1 con a lo sumo dos parejas.
static vector<Emp> hasta_dos(int m) {
    vector<Emp> out; out.push_back({});
    for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) {
        out.push_back({{a, b}});
        for (int a2 = a + 1; a2 < m; a2++) for (int b2 = a2 + 1; b2 < m; b2++)
            if (a2 != b && b2 != b) out.push_back({{a, b}, {a2, b2}});
    }
    return out;
}
static vector<M> bloques(int m, const Emp& e) {
    vector<M> r; M en = 0;
    for (auto& p : e) { r.push_back((1u << p.first) | (1u << p.second)); en |= r.back(); }
    for (int z = 0; z < m; z++) if (!(en >> z & 1)) r.push_back(1u << z);
    return r;
}
static M letras_en(const Emp& e) { M en = 0; for (auto& p : e) en |= (1u << p.first) | (1u << p.second); return en; }
static bool tiene(const Emp& e, int a, int b) { for (auto& p : e) if (p.first == a && p.second == b) return true; return false; }

static string texto(const Disp& d, int m) {
    string s;
    for (size_t i = 0; i < d.size(); i++) {
        if (i) s += ' ';
        if (pc(d[i]) == 1) s += to_string(__builtin_ctz(d[i]));
        else {
            s += '['; bool pr = true;
            for (int z = 0; z < m; z++) if (d[i] >> z & 1) { if (!pr) s += ' '; s += to_string(z); pr = false; }
            s += ']';
        }
    }
    return s;
}
static string texto(const Emp& e) {
    if (e.empty()) return "sin parejas";
    string s;
    for (auto& p : e) { if (!s.empty()) s += ' '; s += "{" + to_string(p.first) + "," + to_string(p.second) + "}"; }
    return s;
}

// La lista ordenada L_S.
static Disp lista(M S, int p, int q, int c) {
    Disp L;
    for (int z = 0; z < p; z++) if (S >> z & 1) L.push_back(1u << z);
    L.push_back((1u << p) | (1u << q));
    for (int z = 0; z < c - 2; z++) if (z != p && z != q && !(S >> z & 1)) L.push_back(1u << z);
    return L;
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "uso: %s c [t] [mod res]\n", argv[0]); return 2; }
    int c = atoi(argv[1]);
    bool todos = false; int mod = 1, res = 0;
    vector<int> nums;
    for (int i = 2; i < argc; i++) { if (!strcmp(argv[i], "t")) todos = true; else nums.push_back(atoi(argv[i])); }
    if (nums.size() >= 2) { mod = nums[0]; res = nums[1]; }
    int n = c - 2, g = c - 1;
    auto t0 = chrono::steady_clock::now();

    vector<Emp> W1s = hasta_dos(c - 1), W0s = hasta_dos(c);
    long long casos = 0, listas = 0, sin_cadena = 0, cadenas_invalidas = 0;
    long long casos_exc = 0, listas_exc = 0, sin_cadena_exc = 0;
    map<int, long long> casos_p, listas_p;
    string ej_falla, ej_exc;
    M bajas = (c >= 4) ? ((1u << (c - 3)) - 1) : 0;         // letras 0..c-4

    for (size_t i1 = 0; i1 < W1s.size(); i1++) {
        if ((int)(i1 % mod) != res) continue;
        const Emp& W1 = W1s[i1];
        M en1 = letras_en(W1);
        if (!todos && pc(bajas & ~en1) > 6) continue;        // W_c cubre a lo sumo cuatro letras más
        vector<M> bl1 = bloques(c - 1, W1);
        for (const Emp& W0 : W0s) {
            M en = en1 | letras_en(W0);
            M faltan = bajas & ~en;                           // letras de 0 a c-4 fuera de las parejas
            if (!todos && pc(faltan) > 2) continue;
            vector<M> blE = bloques(c, W0);
            map<Disp, Disp> cache;                            // B -> una E con B -> E, o vacío
            for (int p = 0; p <= c - 4; p++) for (int q = p + 1; q <= c - 3; q++) {
                M pq = (1u << p) | (1u << q);
                if (!todos && (faltan & ~pq)) continue;       // queda una letra genérica
                bool excluido = tiene(W0, p, q);
                (excluido ? casos_exc : casos)++;
                if (!excluido) casos_p[p]++;
                for (M S = 0; S < (1u << p); S++) {
                    Disp L = lista(S, p, q, c);
                    (excluido ? listas_exc : listas)++;
                    if (!excluido) listas_p[p]++;
                    vector<M> pl = prefijos(L);
                    Busca b1(pl, bl1, n, c);
                    bool hay = false; Disp Bh, Eh;
                    b1.corre([&](const Disp& B) {
                        auto it = cache.find(B);
                        if (it == cache.end()) {
                            vector<M> pb = prefijos(B);
                            Busca b2(pb, blE, g, c);
                            Disp E;
                            b2.corre([&](const Disp& E2) { E = E2; return true; });
                            it = cache.emplace(B, E).first;
                        }
                        if (!it->second.empty()) { hay = true; Bh = B; Eh = it->second; return true; }
                        return false;
                    });
                    if (hay) {
                        if (!transicion(L, Bh, n, c) || !transicion(Bh, Eh, g, c)) cadenas_invalidas++;
                    } else {
                        string s = "W_" + to_string(c - 2) + ": {" + to_string(p) + "," + to_string(q) + "} | W_" +
                                   to_string(c - 1) + ": " + texto(W1) + " | W_" + to_string(c) + ": " + texto(W0) +
                                   " | lista " + texto(L, c);
                        if (excluido) { sin_cadena_exc++; if (ej_exc.empty()) ej_exc = s; }
                        else { sin_cadena++; if (ej_falla.empty()) ej_falla = s; }
                    }
                }
            }
        }
    }
    double seg = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("c=%d, %s", c, todos ? "todos los casos" : "casos irreducibles");
    if (mod > 1) printf(", reparto %d de %d", res, mod);
    printf(": %lld casos y %lld listas ordenadas; sin cadena: %lld; cadenas inválidas: %lld; %.0f s\n",
           casos, listas, sin_cadena, cadenas_invalidas, seg);
    printf("   casos por p:");
    for (auto& kv : casos_p) printf(" %d: %lld;", kv.first, kv.second);
    printf("\n   listas por p:");
    for (auto& kv : listas_p) printf(" %d: %lld;", kv.first, kv.second);
    printf("\n   casos excluidos, con {p,q} en W_c: %lld casos y %lld listas; sin cadena: %lld\n",
           casos_exc, listas_exc, sin_cadena_exc);
    if (!ej_exc.empty()) printf("      ejemplo excluido sin cadena: %s\n", ej_exc.c_str());
    if (!ej_falla.empty()) printf("   FALLA: %s\n", ej_falla.c_str());
    printf("   %s\n", (sin_cadena == 0 && cadenas_invalidas == 0) ? "sin fallas" : "HAY FALLAS");
    return (sin_cadena == 0 && cadenas_invalidas == 0) ? 0 : 1;
}
