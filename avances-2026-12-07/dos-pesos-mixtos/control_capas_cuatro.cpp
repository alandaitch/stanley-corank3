// Control de ONCE_PUNTOS_POR_CAPAS.md. Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Clasifica todos los sistemas de ternas rotulados de N puntos, con el orden puro y la pila de un lado.
// Usa el método de capas de DIEZ_PUNTOS_POR_CAPAS.md con cuatro emparejamientos:
// una base de N-4 puntos y las palabras de los cuatro puntos más pesados (mu0, mu1, mu2, mu3).
// Filas: sistemas de N-1 puntos (base, mu0, mu1, mu2). Celdas: sistemas de N puntos.
//
// Compilar: c++ -O2 -std=c++17 -pthread -o control_capas_cuatro control_capas_cuatro.cpp
// Uso: ./control_capas_cuatro N hilos [ventanas_malas] [salida_minimos]
//   N de 8 a 11. Con N = 11 y 6 hilos tarda unos 36 minutos y usa 3,5 GB.
//   ventanas_malas: optativo; "-" si falta. Es la salida de control_ventanas con cima N-1.
//     Con ese archivo cuenta los sistemas malos mínimos cuya ventana de arriba es buena.
//   salida_minimos: optativo. Archivo binario con un registro de 20 bytes por sistema malo mínimo
//     de N puntos: cinco enteros de 32 bits (base, mu0, mu1, mu2, mu3). Lo lee control_listas_once.
// Escribe líneas RESUMEN y, como ejemplo, las primeras 300 líneas MINIMO: un sistema malo mínimo por línea.
// La lista completa de sistemas malos mínimos sale solo en el archivo binario.

#include <chrono>
#include <unordered_set>
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <mutex>
#include <random>
#include <thread>
#include <vector>

using namespace std;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
static const u16 NADA = 0xFFFF;

static int N, C, NM, MT, HILOS;   // MT: puntos de la base
static vector<uint8_t> sI;    // sI[P * NM + V]: |V| = |P| y P <= V (Gale)
static vector<uint8_t> sII;   // sII[P * NM + V]: |V| = |P| + 1 y V <= P + g, con g la letra más pesada
static int pid_[16][16];

struct Disp {
    u16 porTam[12];   // porTam[k]: corte de k letras, o NADA
    u16 cortes[10];   // cortes propios no vacíos, en orden
    uint8_t nc;
};

struct Emp {          // emparejamiento de las letras 0..n-1
    int n;
    vector<pair<int, int>> pares;
    vector<u16> bloques;
    vector<uint8_t> tam;
    vector<u16> mascara;   // mascara[S]: unión de los bloques de S
    vector<Disp> disps;    // todas las disposiciones (solo si se pidieron)
    u64 bajos;             // pares dentro de los puntos de la base
};

static vector<vector<Emp>> EMP;               // EMP[n]: emparejamientos de n letras
static vector<map<vector<int>, int>> IDX;     // vector de compañeros -> índice

static void arma(Emp &e, int n, bool con_disps) {
    e.n = n;
    u32 usadas = 0;
    e.bajos = 0;
    for (auto &p : e.pares) {
        e.bloques.push_back((u16)((1u << p.first) | (1u << p.second)));
        e.tam.push_back(2);
        usadas |= (1u << p.first) | (1u << p.second);
        if (p.second < MT) e.bajos |= 1ull << pid_[p.first][p.second];
    }
    for (int x = 0; x < n; x++)
        if (!(usadas >> x & 1)) {
            e.bloques.push_back((u16)(1u << x));
            e.tam.push_back(1);
        }
    int b = e.bloques.size();
    e.mascara.assign(1u << b, 0);
    for (u32 s = 1; s < (1u << b); s++) {
        int j = __builtin_ctz(s);
        e.mascara[s] = e.mascara[s & (s - 1)] | e.bloques[j];
    }
    if (!con_disps) return;
    vector<int> perm(b);
    for (int i = 0; i < b; i++) perm[i] = i;
    do {
        Disp d;
        for (int k = 0; k < 12; k++) d.porTam[k] = NADA;
        d.porTam[0] = 0;
        d.nc = 0;
        u16 acc = 0;
        for (int i = 0; i < b; i++) {
            acc |= e.bloques[perm[i]];
            d.porTam[__builtin_popcount(acc)] = acc;
            if (i < b - 1) d.cortes[d.nc++] = acc;
        }
        e.disps.push_back(d);
    } while (next_permutation(perm.begin(), perm.end()));
}

static void rec_emp(int x, int n, vector<pair<int, int>> &act, vector<char> &usado, vector<Emp> &res, bool con_disps) {
    while (x < n && usado[x]) x++;
    if (x >= n) {
        Emp e;
        e.pares = act;
        arma(e, n, con_disps);
        res.push_back(e);
        return;
    }
    usado[x] = 1;
    rec_emp(x + 1, n, act, usado, res, con_disps);
    for (int y = x + 1; y < n; y++)
        if (!usado[y]) {
            usado[y] = 1;
            act.push_back({x, y});
            rec_emp(x + 1, n, act, usado, res, con_disps);
            act.pop_back();
            usado[y] = 0;
        }
    usado[x] = 0;
}

static vector<int> companeros(const vector<pair<int, int>> &pares, int n) {
    vector<int> v(n, -1);
    for (auto &p : pares) {
        v[p.first] = p.second;
        v[p.second] = p.first;
    }
    return v;
}

// ¿La disposición vieja B se continúa en la disposición nueva M? (dominancia de un lado)
static inline bool sirve(const Disp &B, const Disp &M) {
    for (int i = 0; i < B.nc; i++) {
        u32 P = B.cortes[i];
        int k = __builtin_popcount(P);
        u16 v = M.porTam[k];
        if (v != NADA && sI[(size_t)P * NM + v]) continue;
        v = M.porTam[k + 1];
        if (v != NADA && sII[(size_t)P * NM + v]) continue;
        return false;
    }
    return true;
}

// ¿Hay disposición nueva A de e3 que continúe a la vieja M?  viejo = M.porTam
struct Sucesor {
    vector<int8_t> memo;
    const Emp *e;
    const u16 *viejo;
    u32 total;
    bool rec(u32 S, int pend) {
        if (S == total) return true;
        int8_t &m = memo[2 * S + pend];
        if (m >= 0) return m;
        u32 P = e->mascara[S];
        int s = __builtin_popcount(P);
        bool res = false;
        for (u32 r = total & ~S; r && !res; r &= r - 1) {
            int j = __builtin_ctz(r);
            u32 V = P | e->bloques[j];
            int t = s + e->tam[j];
            // el corte viejo de tamaño s quedó pendiente: pide un corte nuevo de tamaño s+1 con (ii)
            if (pend && (e->tam[j] != 1 || !sII[(size_t)viejo[s] * NM + V])) continue;
            // sin corte nuevo de tamaño s+1: el corte viejo de tamaño s+1 pide (ii) con V
            if (e->tam[j] == 2 && viejo[s + 1] != NADA && !sII[(size_t)viejo[s + 1] * NM + V]) continue;
            int pend2 = 0;
            if (viejo[t] != NADA && !sI[(size_t)viejo[t] * NM + V]) pend2 = 1;
            if (rec(S | (1u << j), pend2)) res = true;
        }
        m = res;
        return res;
    }
    bool hay(const Emp &e3, const u16 *v) {
        e = &e3;
        viejo = v;
        int b = e3.bloques.size();
        total = (1u << b) - 1;
        memo.assign(2u << b, -1);
        return rec(0, 0);
    }
};

// Las ternas {x,y,ca} de a y {x,y,cb} de b: ¿ningún par de puntos dos veces?
static bool geom2(const Emp &a, int ca, const Emp &b, int cb) {
    uint8_t visto[16][16];
    memset(visto, 0, sizeof(visto));
    const Emp *es[2] = {&a, &b};
    int centros[2] = {ca, cb};
    for (int k = 0; k < 2; k++)
        for (auto &p : es[k]->pares) {
            int t[3] = {p.first, p.second, centros[k]};
            for (int i = 0; i < 3; i++)
                for (int j = i + 1; j < 3; j++) {
                    int u = min(t[i], t[j]), v = max(t[i], t[j]);
                    if (visto[u][v]) return false;
                    visto[u][v] = 1;
                }
        }
    return true;
}

struct Base {
    vector<array<int, 3>> ternas;
    u64 pares;
    int cima;              // índice del emparejamiento de su palabra de arriba
    vector<int> alcanza;   // disposiciones alcanzables de su palabra de arriba
};
static vector<Base> BASES;

static void rec_base(size_t i, const vector<array<int, 3>> &todas, vector<array<int, 3>> &act, u64 pares) {
    if (i == todas.size()) {
        Base b;
        b.ternas = act;
        b.pares = pares;
        BASES.push_back(b);
        return;
    }
    rec_base(i + 1, todas, act, pares);
    const auto &t = todas[i];
    u64 m = (1ull << pid_[t[0]][t[1]]) | (1ull << pid_[t[0]][t[2]]) | (1ull << pid_[t[1]][t[2]]);
    if (!(pares & m)) {
        act.push_back(t);
        rec_base(i + 1, todas, act, pares | m);
        act.pop_back();
    }
}

static void alcance_base(Base &b) {
    // palabras de los centros 1..MT-1 de la base
    vector<char> prev;
    int prev_idx = -1;
    for (int j = 1; j <= MT - 1; j++) {
        vector<pair<int, int>> pares;
        for (auto &t : b.ternas)
            if (t[2] == j) pares.push_back({t[0], t[1]});
        int idx = IDX[j][companeros(pares, j)];
        const Emp &e = EMP[j][idx];
        vector<char> cur(e.disps.size(), 0);
        if (j == 1) {
            cur[0] = 1;
        } else {
            const Emp &ant = EMP[j - 1][prev_idx];
            for (size_t a = 0; a < e.disps.size(); a++)
                for (size_t m = 0; m < ant.disps.size(); m++)
                    if (prev[m] && sirve(ant.disps[m], e.disps[a])) {
                        cur[a] = 1;
                        break;
                    }
        }
        prev.swap(cur);
        prev_idx = idx;
    }
    b.cima = prev_idx;
    b.alcanza.clear();
    for (size_t a = 0; a < prev.size(); a++)
        if (prev[a]) b.alcanza.push_back((int)a);
}

static void autoprueba() {
    // compara Sucesor con la búsqueda directa en palabras de hasta 7 letras
    mt19937 rng(777);
    Sucesor suc;
    long casos = 0, con = 0;
    for (int n = 2; n <= min(C - 1, 7); n++) {
        for (int rep = 0; rep < 20000; rep++) {
            const Emp &viejo = EMP[n - 1][rng() % EMP[n - 1].size()];
            const Emp &nuevo = EMP[n][rng() % EMP[n].size()];
            const Disp &M = viejo.disps[rng() % viejo.disps.size()];
            bool directo = false;
            for (auto &A : nuevo.disps)
                if (sirve(M, A)) {
                    directo = true;
                    break;
                }
            bool rapido = suc.hay(nuevo, M.porTam);
            casos++;
            con += directo;
            if (directo != rapido) {
                printf("AUTOPRUEBA FALLA n=%d\n", n);
                exit(1);
            }
        }
    }
    printf("AUTOPRUEBA bien: %ld casos, %ld con continuación\n", casos, con);
}


static double ahora() {
    using namespace std::chrono;
    return duration<double>(steady_clock::now().time_since_epoch()).count();
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "uso: control_capas_cuatro N hilos [ventanas_malas] [salida_minimos]\n");
        return 1;
    }
    N = atoi(argv[1]);
    HILOS = atoi(argv[2]);
    C = N - 1;
    MT = N - 4;
    NM = 1 << C;
    if (N < 8 || N > 11) {
        fprintf(stderr, "N entre 8 y 11\n");
        return 1;
    }
    double t0 = ahora();
    for (int x = 0; x < 16; x++)
        for (int y = 0; y < 16; y++) pid_[x][y] = 63;
    int np = 0;
    for (int x = 0; x < MT; x++)
        for (int y = x + 1; y < MT; y++) pid_[x][y] = pid_[y][x] = np++;
    sI.assign((size_t)NM * NM, 0);
    sII.assign((size_t)NM * NM, 0);
    for (u32 P = 0; P < (u32)NM; P++)
        for (u32 V = 0; V < (u32)NM; V++) {
            int kp = __builtin_popcount(P), kv = __builtin_popcount(V);
            if (kv == kp) {
                bool bien = true;
                for (int w = 0; w < C && bien; w++)
                    if (__builtin_popcount(P >> w) > __builtin_popcount(V >> w)) bien = false;
                sI[(size_t)P * NM + V] = bien;
            } else if (kv == kp + 1) {
                bool bien = true;
                for (int w = 0; w < C && bien; w++)
                    if (__builtin_popcount(V >> w) > __builtin_popcount(P >> w) + 1) bien = false;
                sII[(size_t)P * NM + V] = bien;
            }
        }
    EMP.resize(C + 1);
    IDX.resize(C + 1);
    for (int n = 1; n <= C; n++) {
        vector<pair<int, int>> act;
        vector<char> usado(n, 0);
        rec_emp(0, n, act, usado, EMP[n], n <= C - 1);
        for (size_t i = 0; i < EMP[n].size(); i++) IDX[n][companeros(EMP[n][i].pares, n)] = (int)i;
    }
    autoprueba();
    {
        vector<array<int, 3>> todas;
        for (int a = 0; a < MT; a++)
            for (int b = a + 1; b < MT; b++)
                for (int c = b + 1; c < MT; c++) todas.push_back({a, b, c});
        vector<array<int, 3>> act;
        rec_base(0, todas, act, 0);
    }
    int nT = BASES.size();
    {
        atomic<int> sig(0);
        vector<thread> hs;
        for (int h = 0; h < HILOS; h++)
            hs.emplace_back([&]() {
                for (;;) {
                    int i = sig++;
                    if (i >= nT) break;
                    alcance_base(BASES[i]);
                }
            });
        for (auto &t : hs) t.join();
    }
    vector<Emp> &E0 = EMP[MT], &E1 = EMP[C - 2], &E2 = EMP[C - 1], &E3 = EMP[C];
    int n0 = E0.size(), n1 = E1.size(), n2 = E2.size(), n3 = E3.size();
    int pal = (n3 + 63) / 64;

    // bloques de filas: por cada mu0, las bases compatibles
    vector<vector<int>> lista(n0);
    vector<int> off(n0), wb(n0);
    int WT = 0;
    for (int i0 = 0; i0 < n0; i0++) {
        for (int t = 0; t < nT; t++)
            if (!(BASES[t].pares & E0[i0].bajos)) lista[i0].push_back(t);
        wb[i0] = ((int)lista[i0].size() + 63) / 64;
        off[i0] = WT;
        WT += wb[i0];
    }
    long NF = (long)WT * 64;
    vector<int> fila_i0(NF, -1), fila_T(NF, -1);
    for (int i0 = 0; i0 < n0; i0++)
        for (size_t p = 0; p < lista[i0].size(); p++) {
            fila_i0[(long)off[i0] * 64 + p] = i0;
            fila_T[(long)off[i0] * 64 + p] = lista[i0][p];
        }
    // PRE0[i0][d * wb + w]: bases del bloque donde la disposición d de mu0 es alcanzable
    vector<vector<u64>> PRE0(n0);
    {
        atomic<int> sig(0);
        vector<thread> hs;
        for (int h = 0; h < HILOS; h++)
            hs.emplace_back([&]() {
                for (;;) {
                    int i0 = sig++;
                    if (i0 >= n0) break;
                    const Emp &e0 = E0[i0];
                    int nd = e0.disps.size();
                    PRE0[i0].assign((size_t)nd * wb[i0], 0);
                    for (size_t p = 0; p < lista[i0].size(); p++) {
                        const Base &b = BASES[lista[i0][p]];
                        const Emp &eb = EMP[MT - 1][b.cima];
                        for (int d = 0; d < nd; d++)
                            for (int a : b.alcanza)
                                if (sirve(eb.disps[a], e0.disps[d])) {
                                    PRE0[i0][(size_t)d * wb[i0] + (p >> 6)] |= 1ull << (p & 63);
                                    break;
                                }
                    }
                }
            });
        for (auto &t : hs) t.join();
    }
    // compatibilidades
    vector<vector<char>> g01(n0, vector<char>(n1)), g02(n0, vector<char>(n2)), g12(n1, vector<char>(n2));
    for (int i0 = 0; i0 < n0; i0++) {
        for (int i1 = 0; i1 < n1; i1++) g01[i0][i1] = geom2(E0[i0], MT, E1[i1], C - 2);
        for (int i2 = 0; i2 < n2; i2++) g02[i0][i2] = geom2(E0[i0], MT, E2[i2], C - 1);
    }
    vector<vector<u64>> c03(n0, vector<u64>(pal, 0)), c13(n1, vector<u64>(pal, 0)), c23(n2, vector<u64>(pal, 0)),
        cT3(nT, vector<u64>(pal, 0));
    {
        atomic<int> sig(0);
        vector<thread> hs;
        for (int h = 0; h < HILOS; h++)
            hs.emplace_back([&]() {
                for (;;) {
                    int i = sig++;
                    if (i >= n0 + n1 + n2 + nT) break;
                    if (i < n0) {
                        for (int i3 = 0; i3 < n3; i3++)
                            if (geom2(E0[i], MT, E3[i3], C)) c03[i][i3 >> 6] |= 1ull << (i3 & 63);
                    } else if (i < n0 + n1) {
                        int i1 = i - n0;
                        for (int i3 = 0; i3 < n3; i3++)
                            if (geom2(E1[i1], C - 2, E3[i3], C)) c13[i1][i3 >> 6] |= 1ull << (i3 & 63);
                        for (int i2 = 0; i2 < n2; i2++) g12[i1][i2] = geom2(E1[i1], C - 2, E2[i2], C - 1);
                    } else if (i < n0 + n1 + n2) {
                        int i2 = i - n0 - n1;
                        for (int i3 = 0; i3 < n3; i3++)
                            if (geom2(E2[i2], C - 1, E3[i3], C)) c23[i2][i3 >> 6] |= 1ull << (i3 & 63);
                    } else {
                        int t = i - n0 - n1 - n2;
                        for (int i3 = 0; i3 < n3; i3++)
                            if (!(BASES[t].pares & E3[i3].bajos)) cT3[t][i3 >> 6] |= 1ull << (i3 & 63);
                    }
                }
            });
        for (auto &t : hs) t.join();
    }
    // mask2[i2]: filas compatibles con mu2
    vector<u64> mask2((size_t)n2 * WT, 0);
    for (int i2 = 0; i2 < n2; i2++)
        for (int i0 = 0; i0 < n0; i0++) {
            if (!g02[i0][i2]) continue;
            for (size_t p = 0; p < lista[i0].size(); p++)
                if (!(BASES[lista[i0][p]].pares & E2[i2].bajos))
                    mask2[(size_t)i2 * WT + off[i0] + (p >> 6)] |= 1ull << (p & 63);
        }
    // ventanas malas conocidas (para contar los mínimos con ventana buena)
    unordered_set<u64> ventanas_malas;
    bool hay_ventanas = false;
    if (argc > 3 && strcmp(argv[3], "-") != 0) {
        FILE *f = fopen(argv[3], "r");
        if (f) {
            hay_ventanas = true;
            char linea[4096];
            while (fgets(linea, sizeof(linea), f)) {
                if (strncmp(linea, "MALA", 4) != 0) continue;
                vector<pair<int, int>> ps[3];
                for (char *tok = strtok(linea + 4, " \n"); tok; tok = strtok(nullptr, " \n")) {
                    int v[3];
                    for (int k = 0; k < 3; k++) v[k] = (tok[k] >= 'a') ? tok[k] - 'a' + 10 : tok[k] - '0';
                    ps[v[2] - (C - 2)].push_back({v[0], v[1]});
                }
                u64 k1 = IDX[C - 2][companeros(ps[0], C - 2)], k2 = IDX[C - 1][companeros(ps[1], C - 1)],
                    k3 = IDX[C][companeros(ps[2], C)];
                ventanas_malas.insert((k1 << 40) | (k2 << 20) | k3);
            }
            fclose(f);
        }
    }
    FILE *fsal = (argc > 4) ? fopen(argv[4], "wb") : nullptr;
    fprintf(stderr, "preparado en %.1f s: bases=%d filas_posibles=%d WT=%d ventanas_malas=%zu\n", ahora() - t0, nT,
            0, WT, ventanas_malas.size());

    const int K = 32;   // disposiciones con caché de continuaciones por mu2
    vector<vector<int>> ORDEN(n2);
    vector<vector<u64>> CACHE(n2);   // [im * 2 * pal]: sabe, bits
    atomic<long> filas(0), filas_muertas_antes(0), filas_muertas_minimas(0);
    atomic<long> celdas(0), celdas_muertas(0), minimos(0), disps_usadas(0), sucesores(0), filas_fase2(0);
    atomic<long> min_cima_no_llena(0), min_ventana_buena(0);
    vector<atomic<long>> por_grado(8), por_parejas(4096);
    for (auto &x : por_grado) x = 0;
    for (auto &x : por_parejas) x = 0;
    mutex mtx;
    long impresos = 0;

    vector<vector<u64>> Us(HILOS);
    for (int h = 0; h < HILOS; h++) Us[h].assign((size_t)NF * pal, 0);

    for (int i1 = 0; i1 < n1; i1++) {
        const Emp &e1 = E1[i1];
        int nd1 = e1.disps.size();
        // PRE1[d * WT + w]: filas donde la disposición d de mu1 es alcanzable
        vector<u64> PRE1((size_t)nd1 * WT, 0);
        {
            atomic<int> sig(0);
            vector<thread> hs;
            for (int h = 0; h < HILOS; h++)
                hs.emplace_back([&]() {
                    for (;;) {
                        int d = sig++;
                        if (d >= nd1) break;
                        u64 *dest = &PRE1[(size_t)d * WT];
                        for (int i0 = 0; i0 < n0; i0++) {
                            if (!g01[i0][i1]) continue;
                            const Emp &e0 = E0[i0];
                            int nd0 = e0.disps.size();
                            for (int d0 = 0; d0 < nd0; d0++)
                                if (sirve(e0.disps[d0], e1.disps[d])) {
                                    const u64 *src = &PRE0[i0][(size_t)d0 * wb[i0]];
                                    for (int w = 0; w < wb[i0]; w++) dest[off[i0] + w] |= src[w];
                                }
                        }
                    }
                });
            for (auto &t : hs) t.join();
        }
        vector<u64> VIVA1(WT, 0), mask1(WT, 0);
        for (int d = 0; d < nd1; d++)
            for (int w = 0; w < WT; w++) VIVA1[w] |= PRE1[(size_t)d * WT + w];
        for (int i0 = 0; i0 < n0; i0++) {
            if (!g01[i0][i1]) continue;
            for (size_t p = 0; p < lista[i0].size(); p++)
                if (!(BASES[lista[i0][p]].pares & e1.bajos)) mask1[off[i0] + (p >> 6)] |= 1ull << (p & 63);
        }
        atomic<int> sig2(0);
        vector<thread> hs;
        for (int h = 0; h < HILOS; h++)
            hs.emplace_back([&, h]() {
                Sucesor suc;
                vector<u64> &U = Us[h];
                vector<u64> activa(WT), vivio(WT), PU(WT), base(pal);
                vector<int> alc;
                mt19937 rng;
                long l_filas = 0, l_celdas = 0, l_fma = 0, l_cm = 0, l_du = 0, l_suc = 0, l_f2 = 0;
                for (;;) {
                    int i2 = sig2++;
                    if (i2 >= n2) break;
                    if (!g12[i1][i2]) continue;
                    const Emp &e2 = E2[i2];
                    int nd2 = e2.disps.size();
                    if (ORDEN[i2].empty()) {
                        ORDEN[i2].resize(nd2);
                        for (int i = 0; i < nd2; i++) ORDEN[i2][i] = i;
                        rng.seed(1000 + i2);
                        shuffle(ORDEN[i2].begin(), ORDEN[i2].end(), rng);
                        CACHE[i2].assign((size_t)min(K, nd2) * 2 * pal, 0);
                    }
                    const vector<int> &orden = ORDEN[i2];
                    for (int w = 0; w < pal; w++) base[w] = c13[i1][w] & c23[i2][w];
                    const u64 *m2 = &mask2[(size_t)i2 * WT];
                    long nact = 0;
                    for (int w = 0; w < WT; w++) {
                        vivio[w] = 0;
                        u64 val = mask1[w] & m2[w];
                        u64 act = 0;
                        while (val) {
                            int bit = __builtin_ctzll(val);
                            val &= val - 1;
                            long r = ((long)w << 6) | bit;
                            int t = fila_T[r], i0 = fila_i0[r];
                            l_filas++;
                            long cuenta = 0;
                            u64 *u = &U[(size_t)r * pal];
                            const u64 *a = cT3[t].data(), *b = c03[i0].data();
                            for (int x = 0; x < pal; x++) {
                                u[x] = base[x] & a[x] & b[x];
                                cuenta += __builtin_popcountll(u[x]);
                            }
                            l_celdas += cuenta;
                            if (!(VIVA1[w] >> bit & 1)) {
                                l_fma++;
                                l_cm += cuenta;
                                continue;
                            }
                            act |= 1ull << bit;
                            nact++;
                        }
                        activa[w] = act;
                    }
                    int im = 0;
                    int tope = min(K, nd2);
                    for (; im < tope && nact > 0 && (nact > 32 || im < 6); im++) {
                        const Disp &M = e2.disps[orden[im]];
                        l_du++;
                        fill(PU.begin(), PU.end(), 0);
                        for (int d = 0; d < nd1; d++)
                            if (sirve(e1.disps[d], M)) {
                                const u64 *fila = &PRE1[(size_t)d * WT];
                                for (int w = 0; w < WT; w++) PU[w] |= fila[w];
                            }
                        u64 *sa = &CACHE[i2][(size_t)im * 2 * pal], *sb = sa + pal;
                        for (int w = 0; w < WT; w++) {
                            u64 bits = PU[w] & activa[w];
                            vivio[w] |= bits;
                            while (bits) {
                                int bit = __builtin_ctzll(bits);
                                bits &= bits - 1;
                                u64 *u = &U[(size_t)(((long)w << 6) | bit) * pal];
                                bool queda = false;
                                for (int x = 0; x < pal; x++) {
                                    u64 ux = u[x];
                                    if (!ux) continue;
                                    u64 falta = ux & ~sa[x];
                                    if (falta) {
                                        sa[x] |= falta;
                                        while (falta) {
                                            int i3 = (x << 6) | __builtin_ctzll(falta);
                                            falta &= falta - 1;
                                            l_suc++;
                                            if (suc.hay(E3[i3], M.porTam)) sb[x] |= 1ull << (i3 & 63);
                                        }
                                    }
                                    ux &= ~sb[x];
                                    u[x] = ux;
                                    if (ux) queda = true;
                                }
                                if (!queda) {
                                    activa[w] &= ~(1ull << bit);
                                    nact--;
                                }
                            }
                        }
                    }
                    if (nact == 0) continue;
                    // fase 2: fila por fila
                    for (int w = 0; w < WT; w++) {
                        u64 bits = activa[w];
                        while (bits) {
                            int bit = __builtin_ctzll(bits);
                            bits &= bits - 1;
                            long r = ((long)w << 6) | bit;
                            l_f2++;
                            u64 *u = &U[(size_t)r * pal];
                            alc.clear();
                            for (int d = 0; d < nd1; d++)
                                if (PRE1[(size_t)d * WT + w] >> bit & 1) alc.push_back(d);
                            bool viva = (vivio[w] >> bit & 1);
                            bool queda = true;
                            for (int j = im; j < nd2 && queda; j++) {
                                const Disp &M = e2.disps[orden[j]];
                                bool llega = false;
                                for (int d : alc)
                                    if (sirve(e1.disps[d], M)) {
                                        llega = true;
                                        break;
                                    }
                                if (!llega) continue;
                                viva = true;
                                l_du++;
                                queda = false;
                                u64 *sa = nullptr, *sb = nullptr;
                                if (j < tope) {
                                    sa = &CACHE[i2][(size_t)j * 2 * pal];
                                    sb = sa + pal;
                                }
                                for (int x = 0; x < pal; x++) {
                                    u64 ux = u[x];
                                    if (!ux) continue;
                                    if (sa) {
                                        u64 falta = ux & ~sa[x];
                                        if (falta) {
                                            sa[x] |= falta;
                                            while (falta) {
                                                int i3 = (x << 6) | __builtin_ctzll(falta);
                                                falta &= falta - 1;
                                                l_suc++;
                                                if (suc.hay(E3[i3], M.porTam)) sb[x] |= 1ull << (i3 & 63);
                                            }
                                        }
                                        ux &= ~sb[x];
                                    } else {
                                        u64 prueba = ux;
                                        while (prueba) {
                                            int i3 = (x << 6) | __builtin_ctzll(prueba);
                                            prueba &= prueba - 1;
                                            l_suc++;
                                            if (suc.hay(E3[i3], M.porTam)) ux &= ~(1ull << (i3 & 63));
                                        }
                                    }
                                    u[x] = ux;
                                    if (ux) queda = true;
                                }
                            }
                            if (!queda) continue;
                            long cuenta = 0;
                            for (int x = 0; x < pal; x++) cuenta += __builtin_popcountll(u[x]);
                            if (!viva) {
                                filas_muertas_minimas++;
                                l_cm += cuenta;
                                continue;
                            }
                            // sistemas malos mínimos de N puntos
                            int t = fila_T[r], i0 = fila_i0[r];
                            const Emp &e0 = E0[i0];
                            for (int i3 = 0; i3 < n3; i3++) {
                                if (!(u[i3 >> 6] >> (i3 & 63) & 1)) continue;
                                const Emp &e3 = E3[i3];
                                minimos++;
                                if ((int)e3.pares.size() * 2 != C) min_cima_no_llena++;
                                bool vmala = ventanas_malas.count(((u64)i1 << 40) | ((u64)i2 << 20) | (u64)i3) > 0;
                                if (hay_ventanas && !vmala) min_ventana_buena++;
                                int grado[16] = {0};
                                for (auto &tr : BASES[t].ternas) grado[tr[0]]++, grado[tr[1]]++, grado[tr[2]]++;
                                const Emp *es[4] = {&e0, &e1, &e2, &e3};
                                int centros[4] = {MT, C - 2, C - 1, C};
                                for (int k = 0; k < 4; k++)
                                    for (auto &p : es[k]->pares) grado[p.first]++, grado[p.second]++, grado[centros[k]]++;
                                int gmin = 99;
                                for (int x = 0; x < N; x++) gmin = min(gmin, grado[x]);
                                por_grado[min(gmin, 7)]++;
                                por_parejas[(e0.pares.size() << 9) | (e1.pares.size() << 6) | (e2.pares.size() << 3) | e3.pares.size()]++;
                                lock_guard<mutex> g(mtx);
                                if (fsal) {
                                    u32 reg[5] = {(u32)t, (u32)i0, (u32)i1, (u32)i2, (u32)i3};
                                    fwrite(reg, sizeof(u32), 5, fsal);
                                }
                                if (impresos < 300) {
                                    impresos++;
                                    printf("MINIMO");
                                    for (auto &tr : BASES[t].ternas) printf(" %x%x%x", tr[0], tr[1], tr[2]);
                                    for (int k = 0; k < 4; k++)
                                        for (auto &p : es[k]->pares) printf(" %x%x%x", p.first, p.second, centros[k]);
                                    printf("%s\n", vmala ? "" : (hay_ventanas ? "  VENTANA_BUENA" : ""));
                                }
                            }
                        }
                    }
                }
                filas += l_filas;
                celdas += l_celdas;
                filas_muertas_antes += l_fma;
                celdas_muertas += l_cm;
                disps_usadas += l_du;
                sucesores += l_suc;
                filas_fase2 += l_f2;
            });
        for (auto &t : hs) t.join();
        if (i1 % 20 == 0 || i1 == n1 - 1)
            fprintf(stderr, "mu1 %d de %d (disposiciones %d): %.0f s, filas %ld, minimos %ld, fase2 %ld\n", i1 + 1, n1, nd1,
                    ahora() - t0, filas.load(), minimos.load(), filas_fase2.load());
    }
    if (fsal) fclose(fsal);
    printf("RESUMEN N=%d bases=%d emparejamientos=%d,%d,%d,%d tiempo=%.0f s\n", N, nT, n0, n1, n2, n3, ahora() - t0);
    printf("RESUMEN sistemas_de_%d_puntos=%ld malos_con_prefijo_malo_menor=%ld malos_minimos=%ld\n", N - 1, filas.load(),
           filas_muertas_antes.load(), filas_muertas_minimas.load());
    printf("RESUMEN sistemas_de_%d_puntos=%ld malos_con_prefijo_malo_de_%d_puntos_o_menos=%ld malos_minimos=%ld\n", N,
           celdas.load(), N - 1, celdas_muertas.load(), minimos.load());
    printf("RESUMEN minimos_con_cima_no_llena=%ld minimos_con_ventana_buena=%ld (ventanas leidas: %zu)\n",
           min_cima_no_llena.load(), min_ventana_buena.load(), ventanas_malas.size());
    printf("RESUMEN minimos_por_grado_minimo:");
    for (int g = 0; g < 8; g++)
        if (por_grado[g]) printf(" %d: %ld;", g, por_grado[g].load());
    printf("\nRESUMEN minimos_por_parejas (mu0,mu1,mu2,mu3):");
    for (int k = 0; k < 4096; k++)
        if (por_parejas[k]) printf(" (%d,%d,%d,%d): %ld;", k >> 9, (k >> 6) & 7, (k >> 3) & 7, k & 7, por_parejas[k].load());
    printf("\nRESUMEN disposiciones_usadas=%ld busquedas_de_continuacion=%ld filas_en_fase_2=%ld\n", disps_usadas.load(),
           sucesores.load(), filas_fase2.load());
    return 0;
}
