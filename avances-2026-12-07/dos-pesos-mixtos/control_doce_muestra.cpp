// Control de ONCE_PUNTOS_POR_CAPAS.md, §5 («Doce puntos»). Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general. Es una muestra, no un recorrido completo.
//
// Búsqueda general de pilas de un lado para un orden de inserción cualquiera. No usa el método
// de capas ni sus listas. Un sistema es bueno si su orden puro (0, 1, 2, ...) admite pila.
//
// Modo A: ./control_doce_muestra A archivo semilla variantes
//   archivo: líneas "k | ternas". Cada línea es un sistema malo de 11 puntos; k es el tamaño de
//   su primer prefijo malo. El programa agrega el punto 11 con ternas al azar sobre pares libres
//   (de 2 a 5 ternas). Queda un sistema malo S de 12 puntos con primer prefijo malo de k puntos.
//   Comprueba, para cada f de 0 a 10: el orden con último punto f admite pila si y solo si f < k
//   (Conjetura M original). Comprueba, para cada z < k: S sin z es bueno (criticidad).
// Modo D: ./control_doce_muestra D archivo
//   archivo: líneas "ternas". Cada línea es un sistema de 11 puntos (una fila). Si la fila es
//   buena, el programa arma TODAS las cimas maximales: emparejamientos maximales de pares libres
//   de la fila, con 2 parejas o más. Cuenta las cimas que dan un sistema malo de 12 puntos.
//   Ese sistema sería malo mínimo. Por la monotonía de la cima (nota, §5), alcanza con las maximales.
//
// Compilar: c++ -O2 -std=c++17 -o control_doce_muestra control_doce_muestra.cpp
// Las ternas van en hexadecimal: 05a es {0, 5, 10}. El modo A tarda un par de minutos; el D, uno.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <random>
#include <string>
#include <unordered_set>
#include <vector>

using namespace std;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
static const u16 NADA = 0xFFFF;

static int DOS = 1;
static vector<uint8_t> DOM;   // DOM[X * 4096 + Y]: X <= Y en el orden de Gale (cualquier tamaño)
static const int NMASK = 4096;

static inline bool dom(u32 x, u32 y) { return DOM[(size_t)x * NMASK + y]; }
static inline bool s1(u32 P, u32 V, int g) {   // |V| = |P|
    return DOS ? (dom(P, V) && dom(V, P | (1u << g))) : dom(P, V);
}
static inline bool s2(u32 P, u32 V, int g) {   // |V| = |P| + 1
    return DOS ? (dom(P, V) && dom(V, P | (1u << g))) : dom(V, P | (1u << g));
}

struct Palabra {
    int nb;
    u16 bl[12];
    uint8_t tam[12];
    int g;
    vector<u16> masc;
};

struct Buscador {
    int n;
    int ord[12];
    vector<array<int, 3>> ternas;
    Palabra W[12];
    unordered_set<u64> muertos;
    long nodos, tope;
    bool agotado;
    mt19937 rng;
    vector<int8_t> memo_ultimo;

    void arma(bool baraja) {
        u32 previos = 1u << ord[0];
        for (int i = 1; i < n; i++) {
            Palabra &w = W[i];
            int c = ord[i];
            w.nb = 0;
            w.g = ord[i - 1];
            u32 usadas = 0;
            for (auto &t : ternas) {
                if (t[0] != c && t[1] != c && t[2] != c) continue;
                u32 b = 0;
                for (int k = 0; k < 3; k++)
                    if (t[k] != c && (previos >> t[k] & 1)) b |= 1u << t[k];
                if (!b) continue;
                w.bl[w.nb] = (u16)b;
                w.tam[w.nb] = (uint8_t)__builtin_popcount(b);
                w.nb++;
                usadas |= b;
            }
            for (int x = 0; x < 12; x++)
                if ((previos >> x & 1) && !(usadas >> x & 1)) {
                    w.bl[w.nb] = (u16)(1u << x);
                    w.tam[w.nb] = 1;
                    w.nb++;
                }
            if (baraja) {
                for (int a = w.nb - 1; a > 0; a--) {
                    int b = rng() % (a + 1);
                    swap(w.bl[a], w.bl[b]);
                    swap(w.tam[a], w.tam[b]);
                }
            }
            w.masc.assign(1u << w.nb, 0);
            for (u32 s = 1; s < (1u << w.nb); s++) {
                int j = __builtin_ctz(s);
                w.masc[s] = w.masc[s & (s - 1)] | w.bl[j];
            }
            previos |= 1u << c;
        }
    }

    bool ultimo(const Palabra &w, const u16 *viejo, u32 S, int pend) {
        u32 total = (1u << w.nb) - 1;
        if (S == total) return true;
        int8_t &m = memo_ultimo[2 * S + pend];
        if (m >= 0) return m;
        u32 P = w.masc[S];
        int s = __builtin_popcount(P);
        bool res = false;
        for (u32 r = total & ~S; r && !res; r &= r - 1) {
            int j = __builtin_ctz(r);
            u32 V = P | w.bl[j];
            int t = s + w.tam[j];
            if (pend && (w.tam[j] != 1 || !s2(viejo[s], V, w.g))) continue;
            if (w.tam[j] == 2 && viejo[s + 1] != NADA && !s2(viejo[s + 1], V, w.g)) continue;
            int pend2 = (viejo[t] != NADA && !s1(viejo[t], V, w.g)) ? 1 : 0;
            if (ultimo(w, viejo, S | (1u << j), pend2)) res = true;
        }
        m = res;
        return res;
    }

    bool gen(int i, u32 S, int pend, u16 *nuevo, const u16 *viejo) {
        const Palabra &w = W[i];
        u32 total = (1u << w.nb) - 1;
        if (S == total) return rec(i + 1, nuevo);
        u32 P = w.masc[S];
        int s = __builtin_popcount(P);
        for (u32 r = total & ~S; r; r &= r - 1) {
            int j = __builtin_ctz(r);
            u32 V = P | w.bl[j];
            int t = s + w.tam[j];
            if (pend && (w.tam[j] != 1 || !s2(viejo[s], V, w.g))) continue;
            if (w.tam[j] == 2 && viejo[s + 1] != NADA && !s2(viejo[s + 1], V, w.g)) continue;
            int pend2 = (viejo[t] != NADA && !s1(viejo[t], V, w.g)) ? 1 : 0;
            if (w.tam[j] == 2) nuevo[s + 1] = NADA;
            nuevo[t] = (u16)V;
            if (gen(i, S | (1u << j), pend2, nuevo, viejo)) return true;
            if (agotado) return false;
        }
        return false;
    }

    bool rec(int i, const u16 *viejo) {
        if (i == n) return true;
        u64 h = 1469598103934665603ull ^ (u64)i;
        for (int k = 0; k <= i; k++) h = (h ^ viejo[k]) * 1099511628211ull;
        if (muertos.count(h)) return false;
        if (++nodos > tope) {
            agotado = true;
            return false;
        }
        bool res;
        if (i == n - 1) {
            memo_ultimo.assign(2u << W[i].nb, -1);
            res = ultimo(W[i], viejo, 0, 0);
        } else {
            u16 nuevo[14];
            for (int k = 0; k < 14; k++) nuevo[k] = NADA;
            nuevo[0] = 0;
            res = gen(i, 0, 0, nuevo, viejo);
        }
        if (!res && !agotado) muertos.insert(h);
        return res;
    }

    // 1: hay pila. 0: no hay. -1: no se supo con el tope dado.
    int admite(long tope_nodos, bool baraja) {
        arma(baraja);
        muertos.clear();
        nodos = 0;
        tope = tope_nodos;
        agotado = false;
        if (n < 2) return 1;
        u16 viejo[14];
        for (int k = 0; k < 14; k++) viejo[k] = NADA;
        viejo[0] = 0;
        viejo[1] = (u16)(1u << ord[0]);
        bool r = rec(2, viejo);
        if (r) return 1;
        return agotado ? -1 : 0;
    }

    int admite_exacto() {
        for (int intento = 0; intento < 12; intento++) {
            int r = admite(2000L * (intento + 1), intento > 0);
            if (r >= 0) return r;
        }
        return admite(1L << 60, false);
    }
};

static Buscador B;
static int admite(const vector<array<int, 3>> &ternas, const vector<int> &orden) {
    B.n = orden.size();
    for (int i = 0; i < B.n; i++) B.ord[i] = orden[i];
    B.ternas.clear();
    u32 presentes = 0;
    for (int x : orden) presentes |= 1u << x;
    for (auto &t : ternas)
        if ((presentes >> t[0] & 1) && (presentes >> t[1] & 1) && (presentes >> t[2] & 1)) B.ternas.push_back(t);
    return B.admite_exacto();
}

static vector<array<int, 3>> lee(const char *s) {
    vector<array<int, 3>> r;
    char buf[4096];
    strncpy(buf, s, sizeof(buf) - 1);
    buf[sizeof(buf) - 1] = 0;
    for (char *tok = strtok(buf, " \n"); tok; tok = strtok(nullptr, " \n")) {
        if (strlen(tok) != 3) continue;
        array<int, 3> t;
        for (int k = 0; k < 3; k++) t[k] = (tok[k] >= 'a') ? tok[k] - 'a' + 10 : tok[k] - '0';
        sort(t.begin(), t.end());
        r.push_back(t);
    }
    return r;
}

static void imprime(const vector<array<int, 3>> &ts) {
    for (auto &t : ts) printf(" %x%x%x", t[0], t[1], t[2]);
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "uso: control_doce_muestra A archivo semilla variantes | control_doce_muestra D archivo\n");
        return 1;
    }
    DOS = 0;
    DOM.assign((size_t)NMASK * NMASK, 0);
    for (u32 x = 0; x < (u32)NMASK; x++)
        for (u32 y = 0; y < (u32)NMASK; y++) {
            bool bien = true;
            for (int w = 0; w < 12 && bien; w++)
                if (__builtin_popcount(x >> w) > __builtin_popcount(y >> w)) bien = false;
            DOM[(size_t)x * NMASK + y] = bien;
        }
    char modo = argv[1][0];
    FILE *f = fopen(argv[2], "r");
    if (!f) {
        fprintf(stderr, "no abre %s\n", argv[2]);
        return 1;
    }
    char linea[4096];
    vector<int> puro;
    for (int x = 0; x < 12; x++) puro.push_back(x);
    if (modo == 'A') {
        mt19937 rng(argc > 3 ? atoi(argv[3]) : 1);
        int variantes = argc > 4 ? atoi(argv[4]) : 1;
        long sistemas = 0, no_malos = 0, sin_ultimo = 0, fallas_m0 = 0, raros = 0;
        long casos[12] = {0}, fallas_m[12] = {0}, fallas_c[12] = {0};
        while (fgets(linea, sizeof(linea), f)) {
            char *barra = strchr(linea, '|');
            if (!barra) continue;
            int k = atoi(linea);
            auto base = lee(barra + 1);
            bool usado[12][12] = {{false}};
            for (auto &t : base)
                for (int a = 0; a < 3; a++)
                    for (int b = 0; b < 3; b++) usado[t[a]][t[b]] = true;
            vector<pair<int, int>> libres;
            for (int a = 0; a < 11; a++)
                for (int b = a + 1; b < 11; b++)
                    if (!usado[a][b]) libres.push_back({a, b});
            for (int v = 0; v < variantes; v++) {
                auto ts = base;
                for (int a = (int)libres.size() - 1; a > 0; a--) swap(libres[a], libres[rng() % (a + 1)]);
                bool tomado[12] = {false};
                int tope = 2 + rng() % 4, puestos = 0;
                for (auto &p : libres) {
                    if (puestos >= tope) break;
                    if (tomado[p.first] || tomado[p.second]) continue;
                    tomado[p.first] = tomado[p.second] = true;
                    ts.push_back({p.first, p.second, 11});
                    puestos++;
                }
                sistemas++;
                if (admite(ts, puro) != 0) {
                    no_malos++;
                    continue;
                }
                int buenos = 0;
                for (int fz = 0; fz < 11; fz++) {
                    vector<int> o;
                    for (int x = 0; x < 12; x++)
                        if (x != fz) o.push_back(x);
                    o.push_back(fz);
                    int r = admite(ts, o);
                    if (r) buenos++;
                    if (fz < k) {
                        casos[k]++;
                        if (!r) {
                            fallas_m[k]++;
                            if (fz == 0) fallas_m0++;
                            printf("FALLA_M k=%d f=%d:", k, fz);
                            imprime(ts);
                            printf("\n");
                        }
                    } else if (r) {
                        raros++;
                        printf("RARO pila con f=%d >= k=%d:", fz, k);
                        imprime(ts);
                        printf("\n");
                    }
                }
                if (!buenos) sin_ultimo++;
                for (int z = 0; z < k; z++) {
                    vector<int> o;
                    for (int x = 0; x < 12; x++)
                        if (x != z) o.push_back(x);
                    if (!admite(ts, o)) {
                        fallas_c[k]++;
                        printf("FALLA_CRITICIDAD k=%d z=%d:", k, z);
                        imprime(ts);
                        printf("\n");
                    }
                }
            }
        }
        printf("A sistemas_de_12_puntos=%ld no_malos=%ld sin_ultimo_punto_bueno=%ld fallas_de_M0=%ld pila_con_f_fuera_del_prefijo=%ld\n",
               sistemas, no_malos, sin_ultimo, fallas_m0, raros);
        for (int k = 0; k < 12; k++)
            if (casos[k])
                printf("A k=%d pares_(S,f)_con_f<k=%ld sin_pila_con_ultimo_punto_f=%ld con_(S_sin_f)_malo=%ld\n", k, casos[k], fallas_m[k],
                       fallas_c[k]);
    } else {
        long filas = 0, filas_buenas = 0, cimas = 0, malos = 0, por_parejas[8] = {0};
        vector<int> puro11;
        for (int x = 0; x < 11; x++) puro11.push_back(x);
        while (fgets(linea, sizeof(linea), f)) {
            auto base = lee(linea);
            if (base.empty()) continue;
            filas++;
            if (!admite(base, puro11)) continue;
            filas_buenas++;
            bool usado[12][12] = {{false}};
            for (auto &t : base)
                for (int a = 0; a < 3; a++)
                    for (int b = 0; b < 3; b++) usado[t[a]][t[b]] = true;
            vector<pair<int, int>> act;
            function<void(u32, u32)> rec = [&](u32 tom, u32 sueltas) {
                int x = 0;
                while (x < 11 && ((tom | sueltas) >> x & 1)) x++;
                if (x >= 11) {
                    if (act.size() < 2) return;
                    for (int a = 0; a < 11; a++)
                        if (sueltas >> a & 1)
                            for (int b = a + 1; b < 11; b++)
                                if ((sueltas >> b & 1) && !usado[a][b]) return;   // no es maximal
                    auto ts = base;
                    for (auto &p : act) ts.push_back({p.first, p.second, 11});
                    cimas++;
                    por_parejas[act.size()]++;
                    if (!admite(ts, puro)) {
                        malos++;
                        printf("MALO_MINIMO_12:");
                        imprime(ts);
                        printf("\n");
                    }
                    return;
                }
                rec(tom, sueltas | 1u << x);
                for (int y = x + 1; y < 11; y++)
                    if (!((tom | sueltas) >> y & 1) && !usado[x][y]) {
                        act.push_back({x, y});
                        rec(tom | 1u << x | 1u << y, sueltas);
                        act.pop_back();
                    }
            };
            rec(0, 0);
        }
        printf("D filas=%ld filas_buenas=%ld cimas_maximales=%ld (por cantidad de parejas:", filas, filas_buenas, cimas);
        for (int p = 2; p < 8; p++)
            if (por_parejas[p]) printf(" %d: %ld;", p, por_parejas[p]);
        printf(") sistemas_malos_minimos_de_12_puntos=%ld\n", malos);
    }
    return 0;
}
