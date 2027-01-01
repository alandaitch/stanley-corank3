// Control de DOS_PAREJAS_EN_EL_MEDIO.md, §6. Ningún humano revisó este archivo.
// Usa la Consecuencia 12 de DOS_PASOS_PAREJA_ALTA.md, §5.
// Comprueba casos. No prueba ningún enunciado general.
//
// Busca las fallas de dos pasos con dos parejas separadas en la palabra de arriba.
// Modelo: orden por peso puro y pila de un lado. La palabra W_m tiene las letras 0..m-1 y un
// emparejamiento parcial. Una disposición es un orden de sus bloques. Los conjuntos son máscaras.
// C es una disposición de W_{c-2}, B una de W_{c-1} y E una de W_c. Letras nuevas: n = c-2 y g = c-1.
// W_c tiene exactamente dos parejas separadas: {u, v} liviana y {x, y} pesada, con u < v < x < y.
// Hipótesis (H): si y = g, la letra x es suelta en W_{c-1}; si y <= n, {x, y} no es pareja de W_{c-1}.
// «B viva» = B tiene continuación en W_c. «B muerta» = no la tiene.
// Falla de dos pasos = una C con alguna continuación en W_{c-1} y sin continuación viva.
// Las palabras son abstractas. El programa marca las fallas que vienen de un sistema de ternas.
//
// Modo directo (letra d). No usa ningún lema. Para cada W_{c-1} guarda, para cada B que aparece,
//   las cimas con (H) para las que B es viva. Recorre toda W_{c-2}, toda C y toda continuación.
// Modo inverso (por defecto). Usa la Consecuencia 12 de la nota: en una falla, toda continuación
//   cumple (E0) a (E3), está rodeada y tiene y <= c-4. Primero junta, para cada W_{c-1} y cada cima,
//   las B muertas con esa forma. Después recorre toda W_{c-2} y toda C, y mira si todas las
//   continuaciones de C están en ese conjunto. Corta cuando una continuación queda afuera.
// Los dos modos escriben la cantidad de fallas, una suma de control y las clases de fallas.
// La suma no depende del orden. Con el mismo c, los dos modos tienen que dar lo mismo.
//
// Reducción (Lema D de la nota). Una letra z es genérica si z <= c-3 y z está suelta en las tres palabras.
//   Quitar z: se borra de C y de las palabras, y las letras mayores bajan un rótulo.
//   z es borrable si C sin z tiene alguna continuación. Una falla es reducida si no tiene letras borrables.
//   El programa cuenta las fallas reducidas y da sus clases.
//   Con la letra r comprueba además el Lema D: en cada falla, para cada letra borrable z, toda
//   continuación de C sin z tiene que ser muerta. O sea: C sin z es otra falla, con c - 1.
//
// Uso: ./control_fallas_inverso c [d] [r] [mod res] [tmin] [tmax]
//   mod y res: reparte las palabras W_{c-1} entre procesos. Las cuentas y las sumas de control se suman.
//   tmin y tmax: mira solo las W_{c-1} con esa cantidad de parejas. Por defecto, todas.
// Compilar: c++ -O2 -std=c++17 -o control_fallas_inverso control_fallas_inverso.cpp

#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <string>
#include <unordered_map>
#include <unordered_set>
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

// Recorre las continuaciones de una disposición: los órdenes de los bloques nuevos que sirven a
// todos sus prefijos. Un prefijo nuevo V sirve a uno viejo P si (i) |V| = |P| y P <= V, o
// (ii) |V| = |P| + 1 y V <= P + g. La función f devuelve true para cortar.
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

static void emp_rec(vector<int> libres, Emp& act, vector<Emp>& out) {
    out.push_back(act);
    for (size_t i = 0; i < libres.size(); i++)
        for (size_t j = i + 1; j < libres.size(); j++) {
            vector<int> resto;
            for (size_t k = i + 1; k < libres.size(); k++) if (k != j) resto.push_back(libres[k]);
            act.push_back({libres[i], libres[j]});
            emp_rec(resto, act, out);
            act.pop_back();
        }
}
static vector<Emp> emparejamientos(int m) {
    vector<int> l; for (int i = 0; i < m; i++) l.push_back(i);
    vector<Emp> out; Emp act; emp_rec(l, act, out); return out;
}
static vector<M> bloques(int m, const Emp& e) {
    vector<M> r; M en = 0;
    for (auto& p : e) { r.push_back((1u << p.first) | (1u << p.second)); en |= r.back(); }
    for (int z = 0; z < m; z++) if (!(en >> z & 1)) r.push_back(1u << z);
    return r;
}
static M letras_en(const Emp& e) { M en = 0; for (auto& p : e) en |= (1u << p.first) | (1u << p.second); return en; }
static bool tiene(const Emp& e, int a, int b) { for (auto& p : e) if (p.first == a && p.second == b) return true; return false; }

// Compatibilidad de dos palabras de un sistema de ternas. La palabra de centro a tiene las parejas ea.
// La de centro b > a tiene las parejas eb. Dos ternas comparten a lo sumo un punto.
static bool compatibles(const Emp& ea, int a, const Emp& eb) {
    M en = letras_en(ea);
    for (auto& q : eb) {
        if (tiene(ea, q.first, q.second)) return false;
        if (q.second == a && (en >> q.first & 1)) return false;
    }
    return true;
}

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

struct Cima { int u, v, x, y; };
static int c, n, g;

// Resultados. La suma de control junta una cifra por falla y no depende del orden.
static long long nfallas = 0, nternas = 0, con_m2_raro = 0, con_m1_raro = 0, ternas_m2 = 0;
static uint64_t suma = 0;
static map<string, long long> clases;
static map<string, string> ejemplo;

static uint64_t mezcla(uint64_t h, uint64_t x) {
    h ^= x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2);
    h *= 0xff51afd7ed558ccdULL; h ^= h >> 33;
    return h;
}

// Reducción.
static bool comprueba_d = false;
static long long nreducidas = 0, nreducidas_ternas = 0, nborrados = 0, fallas_lema_d = 0;
static map<string, long long> clases_red;
static map<string, string> ejemplo_red;
static map<pair<int, int>, long long> por_genericas;

static inline M quita(M x, int z) { return (x & ((1u << z) - 1)) | ((x >> (z + 1)) << z); }

// ¿C sin z tiene continuación? Con comprueba_d, mira además que todas sean muertas.
static bool borrable(const Emp& m1, const Cima& ci, const Disp& C, int z, bool& lema_d_bien) {
    Disp Cz;
    for (M b : C) if (b != (1u << z)) Cz.push_back(quita(b, z));
    vector<M> bz;
    for (M b : bloques(c - 1, m1)) if (b != (1u << z)) bz.push_back(quita(b, z));
    vector<M> pz = prefijos(Cz);
    bool hay = false;
    lema_d_bien = true;
    Busca e(pz, bz, n - 1, c - 1);
    if (!comprueba_d) {
        e.corre([&](const Disp&) { hay = true; return true; });
        return hay;
    }
    auto baja = [&](int w) { return w > z ? w - 1 : w; };
    vector<M> b3 = bloques(c - 1, Emp{{baja(ci.u), baja(ci.v)}, {baja(ci.x), baja(ci.y)}});
    e.corre([&](const Disp& B) {
        hay = true;
        vector<M> pB = prefijos(B);
        bool viva = false;
        Busca e2(pB, b3, g - 1, c - 1);
        e2.corre([&](const Disp&) { viva = true; return true; });
        if (viva) lema_d_bien = false;
        return viva;
    });
    return hay;
}

static void anota(const Emp& m2, const Emp& m1, const Cima& ci, const Disp& C) {
    bool comp = compatibles(m2, c - 2, m1);
    Emp cima = {{ci.u, ci.v}, {ci.x, ci.y}};
    if (!compatibles(m1, c - 1, cima)) comp = false;
    for (auto& q : cima) {
        if (tiene(m2, q.first, q.second)) comp = false;
        if (q.second == c - 2 && (letras_en(m2) >> q.first & 1)) comp = false;
    }
    nfallas++; if (comp) nternas++;
    bool m2_raro = false;
    for (auto& p : m2) if (!(p.first == ci.u && p.second == ci.v)) m2_raro = true;
    if (m2_raro) con_m2_raro++;
    if (m1.size() != 2) con_m1_raro++;
    if (comp && !m2.empty()) ternas_m2++;
    uint64_t h = 1469598103934665603ULL;
    for (auto& p : m2) h = mezcla(h, 100 + p.first * 32 + p.second);
    h = mezcla(h, 7);
    for (auto& p : m1) h = mezcla(h, 100 + p.first * 32 + p.second);
    h = mezcla(h, ci.u * 32768 + ci.v * 1024 + ci.x * 32 + ci.y);
    for (M b : C) h = mezcla(h, b);
    suma += h;
    string s = "W_{c-2}:";
    for (auto& p : m2) s += " {" + to_string(p.first) + "," + to_string(p.second) + "}";
    if (m2.empty()) s += " sin parejas";
    s += " | W_{c-1}:";
    for (auto& p : m1) s += " {" + to_string(p.first) + "," + to_string(p.second) + "}";
    if (m1.empty()) s += " sin parejas";
    s += " | W_c: {" + to_string(ci.u) + "," + to_string(ci.v) + "} {" + to_string(ci.x) + "," + to_string(ci.y) + "} | ";
    s += comp ? "sistema de ternas" : "abstracta";
    if (!clases.count(s)) ejemplo[s] = texto(C, c);
    clases[s]++;
    // Reducción: letras genéricas y letras borrables de esta falla.
    int ngen = 0, nborr = 0;
    M en2 = letras_en(m2), en1 = letras_en(m1);
    for (int z = 0; z <= c - 3; z++) {
        if ((en2 >> z & 1) || (en1 >> z & 1) || z == ci.u || z == ci.v || z == ci.x || z == ci.y) continue;
        ngen++;
        bool bien = true;
        if (borrable(m1, ci, C, z, bien)) { nborr++; nborrados++; if (!bien) fallas_lema_d++; }
    }
    por_genericas[{ngen, nborr}]++;
    if (nborr == 0) {
        nreducidas++; if (comp) nreducidas_ternas++;
        if (!clases_red.count(s)) ejemplo_red[s] = texto(C, c);
        clases_red[s]++;
    }
}

static uint64_t clave(const Disp& B, const int* idx) {
    uint64_t k = 0;
    for (M b : B) k = k * 16 + idx[__builtin_ctz(b)];
    return k;
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "Uso: %s c [d] [r] [mod res] [tmin] [tmax]\n", argv[0]); return 2; }
    c = atoi(argv[1]); n = c - 2; g = c - 1;
    if (c < 5 || c > 13) { fprintf(stderr, "c fuera de rango\n"); return 2; }
    int a = 2; bool directo = false;
    if (argc > a && !strcmp(argv[a], "d")) { directo = true; a++; }
    if (argc > a && !strcmp(argv[a], "r")) { comprueba_d = true; a++; }
    int mod = 1, res = 0, tmin = 0, tmax = 99;
    if (argc > a + 1) { mod = atoi(argv[a]); res = atoi(argv[a + 1]); a += 2; }
    if (argc > a) tmin = atoi(argv[a++]);
    if (argc > a) tmax = atoi(argv[a++]);
    auto M1 = emparejamientos(c - 1);
    auto M2 = emparejamientos(c - 2);
    vector<Cima> todas;
    for (int u = 0; u < c; u++) for (int v = u + 1; v < c; v++) for (int x = v + 1; x < c; x++)
        for (int y = x + 1; y < c; y++) todas.push_back({u, v, x, y});
    long long npal = 0, nforma = 0, nmuertas = 0, nC = 0;
    for (size_t i1 = 0; i1 < M1.size(); i1++) {
        if ((int)(i1 % mod) != res) continue;
        const Emp& m1 = M1[i1];
        if ((int)m1.size() < tmin || (int)m1.size() > tmax) continue;
        vector<M> b1 = bloques(c - 1, m1);
        int nb = b1.size();
        M en1 = letras_en(m1);
        int idx[32]; for (int i = 0; i < nb; i++) idx[__builtin_ctz(b1[i])] = i;
        // Cimas con (H). En el modo inverso, además: y <= c-4, el intervalo suelto en W_{c-1},
        // {u, v} no es pareja de W_{c-1} y toda pareja sin letras pesadas tiene sus letras menores que v.
        vector<Cima> cimas;
        for (auto& ci : todas) {
            bool ok = true;
            if (ci.y == g) { if (en1 >> ci.x & 1) ok = false; }
            else if (tiene(m1, ci.x, ci.y)) ok = false;
            if (ok && !directo) {
                if (ci.y > c - 4) ok = false;
                for (int z = ci.x; z <= ci.y && ok; z++) if (en1 >> z & 1) ok = false;
                if (tiene(m1, ci.u, ci.v)) ok = false;
                for (auto& p : m1) if (p.second <= ci.y && p.second >= ci.v) ok = false;
            }
            if (ok) cimas.push_back(ci);
        }
        if (cimas.empty()) continue;
        int nc = cimas.size();
        vector<vector<M>> b3(nc);
        for (int k = 0; k < nc; k++) b3[k] = bloques(c, Emp{{cimas[k].u, cimas[k].v}, {cimas[k].x, cimas[k].y}});

        if (directo) {
            // viva[B] = cimas para las que B es viva. Se calcula la primera vez que B aparece.
            unordered_map<uint64_t, vector<uint64_t>> viva;
            int pal = (nc + 63) / 64;
            auto vivas_de = [&](const Disp& B) -> const vector<uint64_t>& {
                uint64_t k = clave(B, idx);
                auto it = viva.find(k);
                if (it != viva.end()) return it->second;
                vector<uint64_t> bits(pal, 0);
                vector<M> pB = prefijos(B);
                for (int q = 0; q < nc; q++) {
                    bool v = false;
                    Busca e(pB, b3[q], g, c);
                    e.corre([&](const Disp&) { v = true; return true; });
                    if (v) bits[q / 64] |= 1ULL << (q % 64);
                }
                return viva.emplace(k, bits).first->second;
            };
            for (auto& m2 : M2) {
                vector<M> b2 = bloques(c - 2, m2);
                int nb2 = b2.size();
                vector<int> p2(nb2); for (int i = 0; i < nb2; i++) p2[i] = i;
                do {
                    Disp C(nb2); for (int i = 0; i < nb2; i++) C[i] = b2[p2[i]];
                    vector<M> pC = prefijos(C);
                    vector<uint64_t> alguna(pal, 0); bool hay = false; int llenas = 0;
                    Busca ext(pC, b1, n, c);
                    ext.corre([&](const Disp& B) {
                        hay = true;
                        const vector<uint64_t>& bits = vivas_de(B);
                        llenas = 0;
                        for (int w = 0; w < pal; w++) { alguna[w] |= bits[w]; llenas += pc((M)alguna[w]) + pc((M)(alguna[w] >> 32)); }
                        return llenas == nc;
                    });
                    if (hay) {
                        nC++;
                        for (int q = 0; q < nc; q++) if (!(alguna[q / 64] >> (q % 64) & 1)) anota(m2, m1, cimas[q], C);
                    }
                } while (next_permutation(p2.begin(), p2.end()));
            }
            continue;
        }

        // Modo inverso, primera mitad: las B muertas con la forma de la Consecuencia 12.
        vector<unordered_set<uint64_t>> malas(nc);
        vector<int> perm(nb); for (int i = 0; i < nb; i++) perm[i] = i;
        int pos[32]; bool alguna = false;
        do {
            for (int i = 0; i < nb; i++) { M bl = b1[perm[i]]; while (bl) { int z = __builtin_ctz(bl); pos[z] = i; bl &= bl - 1; } }
            Disp B; bool armado = false; vector<M> pB;
            for (int k = 0; k < nc; k++) {
                const Cima& ci = cimas[k];
                // (E0): u y v en bloques distintos y todo el intervalo en la zona.
                int lo = min(pos[ci.u], pos[ci.v]), hi = max(pos[ci.u], pos[ci.v]);
                bool ok = true; int p1 = 99, p2 = -1;
                for (int z = ci.x; z <= ci.y; z++) {
                    int p = pos[z];
                    if (!(lo < p && p < hi)) { ok = false; break; }
                    p1 = min(p1, p); p2 = max(p2, p);
                }
                if (!ok) continue;
                // Rodeada: una letra pesada antes de todo el intervalo y otra después.
                bool antes = false, desp = false;
                for (int z = ci.y + 1; z <= n; z++) { if (pos[z] < p1) antes = true; if (pos[z] > p2) desp = true; }
                if (!antes || !desp) continue;
                // (E2) y (E3). (E1) ya vale: el intervalo es suelto en W_{c-1}.
                int l1 = pos[ci.u] < pos[ci.v] ? ci.u : ci.v, l2 = l1 == ci.u ? ci.v : ci.u;
                int j1 = min(pos[ci.x], pos[ci.y]), j2 = max(pos[ci.x], pos[ci.y]);
                for (int i = 0; i < nb && ok; i++) {
                    M bl = b1[perm[i]]; if (pc(bl) != 2) continue;
                    int b = 31 - __builtin_clz(bl);
                    if (b > ci.y) continue;
                    if (!(lo < i && i < hi)) { ok = false; break; }
                    int tope = i < j1 ? l1 : (i > j2 ? l2 : min(l1, l2));
                    if (b > tope) ok = false;
                }
                if (!ok) continue;
                nforma++;
                if (!armado) { B.resize(nb); for (int i = 0; i < nb; i++) B[i] = b1[perm[i]]; pB = prefijos(B); armado = true; }
                bool v = false;
                Busca e(pB, b3[k], g, c);
                e.corre([&](const Disp&) { v = true; return true; });
                if (!v) { malas[k].insert(clave(B, idx)); nmuertas++; alguna = true; }
            }
        } while (next_permutation(perm.begin(), perm.end()));
        if (!alguna) continue;
        npal++;
        vector<int> vivos; for (int k = 0; k < nc; k++) if (!malas[k].empty()) vivos.push_back(k);
        // Segunda mitad: las C con todas sus continuaciones en el conjunto de una cima.
        for (auto& m2 : M2) {
            vector<M> b2 = bloques(c - 2, m2);
            int nb2 = b2.size();
            vector<int> p2(nb2); for (int i = 0; i < nb2; i++) p2[i] = i;
            do {
                Disp C(nb2); for (int i = 0; i < nb2; i++) C[i] = b2[p2[i]];
                vector<M> pC = prefijos(C);
                vector<int> quedan = vivos; bool hay = false;
                Busca ext(pC, b1, n, c);
                ext.corre([&](const Disp& B) {
                    hay = true;
                    uint64_t k = clave(B, idx);
                    size_t w = 0;
                    for (size_t q = 0; q < quedan.size(); q++) if (malas[quedan[q]].count(k)) quedan[w++] = quedan[q];
                    quedan.resize(w);
                    return quedan.empty();
                });
                if (hay) { nC++; for (int k : quedan) anota(m2, m1, cimas[k], C); }
            } while (next_permutation(p2.begin(), p2.end()));
        }
    }
    printf("c=%d, modo %s, reparto %d de %d, W_{c-1} con %d a %d parejas\n", c, directo ? "directo" : "inverso", res, mod, tmin, tmax == 99 ? (c - 1) / 2 : tmax);
    if (!directo) printf("   palabras W_{c-1} con B muertas de la forma: %lld; B con la forma: %lld; muertas: %lld\n", npal, nforma, nmuertas);
    printf("   pares (C, palabras) con continuación mirados: %lld\n", nC);
    printf("   fallas de dos pasos: %lld; en sistemas de ternas: %lld; suma de control: %016llx\n", nfallas, nternas, (unsigned long long)suma);
    printf("   fallas con una pareja de W_{c-2} distinta de {u,v}: %lld\n", con_m2_raro);
    printf("   fallas con W_{c-1} de una cantidad de parejas distinta de 2: %lld\n", con_m1_raro);
    printf("   fallas en sistemas de ternas con alguna pareja en W_{c-2}: %lld\n", ternas_m2);
    printf("   clases de fallas (palabras y cima), con la cantidad de C y un ejemplo:\n");
    for (auto& kv : clases) printf("      %s : %lld ; C = %s\n", kv.first.c_str(), kv.second, ejemplo[kv.first].c_str());
    printf("   reducción: fallas reducidas (sin letra borrable): %lld; en sistemas de ternas: %lld\n", nreducidas, nreducidas_ternas);
    printf("   fallas por (letras genéricas, letras borrables):");
    for (auto& kv : por_genericas) printf(" (%d,%d): %lld;", kv.first.first, kv.first.second, kv.second);
    printf("\n");
    if (comprueba_d) printf("   Lema D: borrados comprobados: %lld; con alguna continuación viva: %lld\n", nborrados, fallas_lema_d);
    printf("   clases de fallas reducidas:\n");
    for (auto& kv : clases_red) printf("      %s : %lld ; C = %s\n", kv.first.c_str(), kv.second, ejemplo_red[kv.first].c_str());
    return 0;
}
