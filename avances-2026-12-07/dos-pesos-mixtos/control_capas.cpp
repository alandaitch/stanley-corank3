// Control de DIEZ_PUNTOS_POR_CAPAS.md. Ningún humano revisó este archivo.
//
// Clasifica todos los sistemas de ternas rotulados de N puntos, con 7 <= N <= 10,
// según si su orden por peso puro admite pila.
// Modo uno: pila de dominancia de un lado (DOMINANCIA_DE_UN_LADO.md, §3).
// Modo dos: pila de dominancia de PEGADOS_Y_DOMINANCIA.md, §6 (P <= V y V <= P + g).
// Comprueba casos. No prueba ningún enunciado general.
//
// Método de capas. Un sistema de N puntos es una base T (ternas dentro de los N-3 puntos
// más livianos) más tres emparejamientos parciales mu1, mu2 y mu3: las ternas que cierran
// los tres puntos más pesados. El programa no recorre los sistemas uno por uno.
// Para cada par (mu1, mu2) lleva una tabla de bits con una celda por cada (T, mu3) compatible.
// Cada disposición M de la palabra de mu2 tacha un rectángulo:
//   las bases T donde M es alcanzable  x  los mu3 donde M tiene continuación.
// Las celdas sin tachar son los sistemas sin pila.
//
// Compilar: c++ -O2 -std=c++17 -pthread -o control_capas control_capas.cpp
// Uso:      ./control_capas N hilos [uno|dos]
//   N: cantidad de puntos, de 7 a 10. hilos: cantidad de hilos. Sin tercer argumento usa el modo uno.
//   Antes de empezar compara la búsqueda de continuación con la búsqueda directa (AUTOPRUEBA).
//
// Salida: una línea MINIMO por cada sistema malo mínimo de N puntos (sin pila, con pila
// al quitar el punto más pesado) y cuatro líneas RESUMEN.
// Las ternas van en hexadecimal: 05a es la terna {0, 5, 10}.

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

static int N, C, NM, MT, HILOS, DOS = 0;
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

// Búsqueda directa: recorre todas las disposiciones de la palabra nueva.
static bool directo(const Disp &M, const Emp &nuevo) {
    int b = nuevo.bloques.size();
    vector<int> perm(b);
    for (int i = 0; i < b; i++) perm[i] = i;
    do {
        Disp A;
        for (int k = 0; k < 12; k++) A.porTam[k] = NADA;
        A.porTam[0] = 0;
        A.nc = 0;
        u16 acc = 0;
        for (int i = 0; i < b; i++) {
            acc |= nuevo.bloques[perm[i]];
            A.porTam[__builtin_popcount(acc)] = acc;
        }
        if (sirve(M, A)) return true;
    } while (next_permutation(perm.begin(), perm.end()));
    return false;
}

static void autoprueba() {
    // compara Sucesor con la búsqueda directa, en palabras nuevas de 2 a C letras
    mt19937 rng(777);
    Sucesor suc;
    long casos = 0, con = 0;
    for (int n = 2; n <= C; n++) {
        int reps = n <= 7 ? 20000 : 4000;
        for (int rep = 0; rep < reps; rep++) {
            const Emp &viejo = EMP[n - 1][rng() % EMP[n - 1].size()];
            const Emp &nuevo = EMP[n][rng() % EMP[n].size()];
            const Disp &M = viejo.disps[rng() % viejo.disps.size()];
            bool lento = directo(M, nuevo);
            bool rapido = suc.hay(nuevo, M.porTam);
            casos++;
            con += lento;
            if (lento != rapido) {
                printf("AUTOPRUEBA FALLA n=%d\n", n);
                exit(1);
            }
        }
    }
    printf("AUTOPRUEBA bien: %ld casos con palabras de hasta %d letras, %ld con continuación\n", casos, C, con);
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "uso: control_capas N hilos [uno|dos]\n");
        return 1;
    }
    N = atoi(argv[1]);
    HILOS = atoi(argv[2]);
    DOS = (argc > 3 && strcmp(argv[3], "dos") == 0);
    C = N - 1;
    MT = N - 3;
    NM = 1 << C;
    if (N < 7 || N > 10) {
        fprintf(stderr, "N entre 7 y 10\n");
        return 1;
    }
    int np = 0;
    for (int x = 0; x < 16; x++)
        for (int y = x + 1; y < 16; y++) pid_[x][y] = pid_[y][x] = (np < 63 ? np++ : 63);
    // con MT <= 8 puntos de base hay a lo sumo 28 pares: caben. Los pares con un punto >= MT no se usan.
    np = 0;
    for (int x = 0; x < MT; x++)
        for (int y = x + 1; y < MT; y++) pid_[x][y] = pid_[y][x] = np++;
    sI.assign((size_t)NM * NM, 0);
    sII.assign((size_t)NM * NM, 0);
    for (u32 P = 0; P < (u32)NM; P++)
        for (u32 V = 0; V < (u32)NM; V++) {
            int kp = __builtin_popcount(P), kv = __builtin_popcount(V);
            // modo dos lados: P <= V y V <= P + g, con |V| = |P| o |P| + 1
            bool abajo = true, arriba = true;
            for (int w = 0; w < C; w++) {
                if (__builtin_popcount(P >> w) > __builtin_popcount(V >> w)) abajo = false;
                if (__builtin_popcount(V >> w) > __builtin_popcount(P >> w) + 1) arriba = false;
            }
            if (kv == kp) sI[(size_t)P * NM + V] = DOS ? (abajo && arriba) : abajo;
            else if (kv == kp + 1) sII[(size_t)P * NM + V] = DOS ? (abajo && arriba) : arriba;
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

    // bases: sistemas de ternas en los puntos 0..MT-1
    {
        vector<array<int, 3>> todas;
        for (int a = 0; a < MT; a++)
            for (int b = a + 1; b < MT; b++)
                for (int c = b + 1; c < MT; c++) todas.push_back({a, b, c});
        vector<array<int, 3>> act;
        rec_base(0, todas, act, 0);
    }
    int nT = BASES.size();
    int WT = (nT + 63) / 64;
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
    long bases_malas = 0;
    for (auto &b : BASES)
        if (b.alcanza.empty()) bases_malas++;

    vector<Emp> &E1 = EMP[C - 2], &E2 = EMP[C - 1], &E3 = EMP[C];
    int n1 = E1.size(), n2 = E2.size(), n3 = E3.size();
    int pal = (n3 + 63) / 64;

    // PRE[i1][B * WT + w]: bases donde la disposición B de mu1 es alcanzable
    vector<vector<u64>> PRE(n1);
    vector<vector<u64>> VIVA1(n1, vector<u64>(WT, 0));   // bases con alguna B alcanzable
    {
        atomic<int> sig(0);
        vector<thread> hs;
        for (int h = 0; h < HILOS; h++)
            hs.emplace_back([&]() {
                for (;;) {
                    int i1 = sig++;
                    if (i1 >= n1) break;
                    const Emp &e1 = E1[i1];
                    int nd = e1.disps.size();
                    PRE[i1].assign((size_t)nd * WT, 0);
                    for (int t = 0; t < nT; t++) {
                        const Base &b = BASES[t];
                        if (b.pares & e1.bajos) continue;
                        const Emp &eb = EMP[MT - 1][b.cima];
                        for (int d = 0; d < nd; d++) {
                            for (int a : b.alcanza)
                                if (sirve(eb.disps[a], e1.disps[d])) {
                                    PRE[i1][(size_t)d * WT + (t >> 6)] |= 1ull << (t & 63);
                                    VIVA1[i1][t >> 6] |= 1ull << (t & 63);
                                    break;
                                }
                        }
                    }
                }
            });
        for (auto &t : hs) t.join();
    }

    // compatibilidad geométrica con mu3
    vector<vector<u64>> c13(n1, vector<u64>(pal, 0)), cT3(nT, vector<u64>(pal, 0));
    for (int i1 = 0; i1 < n1; i1++)
        for (int i3 = 0; i3 < n3; i3++)
            if (geom2(E1[i1], C - 2, E3[i3], C)) c13[i1][i3 >> 6] |= 1ull << (i3 & 63);
    for (int t = 0; t < nT; t++)
        for (int i3 = 0; i3 < n3; i3++)
            if (!(BASES[t].pares & E3[i3].bajos)) cT3[t][i3 >> 6] |= 1ull << (i3 & 63);

    atomic<long> filas(0), filas_muertas_antes(0), filas_muertas_minimas(0);
    atomic<long> celdas(0), celdas_muertas(0), minimos(0), disps_usadas(0), sucesores(0);
    mutex mtx;
    {
        atomic<int> sig(0);
        vector<thread> hs;
        for (int h = 0; h < HILOS; h++)
            hs.emplace_back([&]() {
                Sucesor suc;
                vector<u64> U((size_t)nT * pal), activa(WT), vivio(WT), PU(WT), c23(pal), base(pal);
                vector<u64> sbits, sabe;
                mt19937 rng;
                for (;;) {
                    int i2 = sig++;
                    if (i2 >= n2) break;
                    const Emp &e2 = E2[i2];
                    int nd2 = e2.disps.size();
                    fill(c23.begin(), c23.end(), 0);
                    for (int i3 = 0; i3 < n3; i3++)
                        if (geom2(e2, C - 1, E3[i3], C)) c23[i3 >> 6] |= 1ull << (i3 & 63);
                    vector<int> orden(nd2);
                    for (int i = 0; i < nd2; i++) orden[i] = i;
                    rng.seed(1000 + i2);
                    shuffle(orden.begin(), orden.end(), rng);
                    sbits.assign((size_t)nd2 * pal, 0);
                    sabe.assign((size_t)nd2 * pal, 0);
                    for (int i1 = 0; i1 < n1; i1++) {
                        const Emp &e1 = E1[i1];
                        if (!geom2(e1, C - 2, e2, C - 1)) continue;
                        int nd1 = e1.disps.size();
                        for (int w = 0; w < pal; w++) base[w] = c13[i1][w] & c23[w];
                        fill(activa.begin(), activa.end(), 0);
                        fill(vivio.begin(), vivio.end(), 0);
                        long nact = 0;
                        for (int t = 0; t < nT; t++) {
                            const Base &b = BASES[t];
                            if ((b.pares & e1.bajos) || (b.pares & e2.bajos)) continue;
                            filas++;
                            long cuenta = 0;
                            u64 *u = &U[(size_t)t * pal];
                            for (int w = 0; w < pal; w++) {
                                u[w] = base[w] & cT3[t][w];
                                cuenta += __builtin_popcountll(u[w]);
                            }
                            celdas += cuenta;
                            if (!(VIVA1[i1][t >> 6] >> (t & 63) & 1)) {
                                filas_muertas_antes++;
                                celdas_muertas += cuenta;
                                continue;
                            }
                            activa[t >> 6] |= 1ull << (t & 63);
                            nact++;
                        }
                        for (int im = 0; im < nd2 && nact > 0; im++) {
                            int m = orden[im];
                            const Disp &M = e2.disps[m];
                            disps_usadas++;
                            fill(PU.begin(), PU.end(), 0);
                            const u64 *pre = PRE[i1].data();
                            for (int d = 0; d < nd1; d++)
                                if (sirve(e1.disps[d], M)) {
                                    const u64 *fila = pre + (size_t)d * WT;
                                    for (int w = 0; w < WT; w++) PU[w] |= fila[w];
                                }
                            u64 *sb = &sbits[(size_t)m * pal], *sa = &sabe[(size_t)m * pal];
                            for (int w = 0; w < WT; w++) {
                                u64 bits = PU[w] & activa[w];
                                vivio[w] |= bits;
                                while (bits) {
                                    int t = (w << 6) | __builtin_ctzll(bits);
                                    bits &= bits - 1;
                                    u64 *u = &U[(size_t)t * pal];
                                    bool queda = false;
                                    for (int x = 0; x < pal; x++) {
                                        u64 falta = u[x] & ~sa[x];
                                        while (falta) {
                                            int i3 = (x << 6) | __builtin_ctzll(falta);
                                            falta &= falta - 1;
                                            sucesores++;
                                            if (suc.hay(E3[i3], M.porTam)) sb[x] |= 1ull << (i3 & 63);
                                        }
                                        sa[x] |= u[x];
                                        u[x] &= ~sb[x];
                                        if (u[x]) queda = true;
                                    }
                                    if (!queda) {
                                        activa[t >> 6] &= ~(1ull << (t & 63));
                                        nact--;
                                    }
                                }
                            }
                        }
                        if (nact == 0) continue;
                        for (int t = 0; t < nT; t++) {
                            if (!(activa[t >> 6] >> (t & 63) & 1)) continue;
                            u64 *u = &U[(size_t)t * pal];
                            long cuenta = 0;
                            for (int w = 0; w < pal; w++) cuenta += __builtin_popcountll(u[w]);
                            if (!(vivio[t >> 6] >> (t & 63) & 1)) {
                                filas_muertas_minimas++;
                                celdas_muertas += cuenta;
                                continue;
                            }
                            lock_guard<mutex> g(mtx);
                            for (int i3 = 0; i3 < n3; i3++)
                                if (u[i3 >> 6] >> (i3 & 63) & 1) {
                                    minimos++;
                                    printf("MINIMO");
                                    for (auto &tr : BASES[t].ternas) printf(" %x%x%x", tr[0], tr[1], tr[2]);
                                    for (auto &p : e1.pares) printf(" %x%x%x", p.first, p.second, C - 2);
                                    for (auto &p : e2.pares) printf(" %x%x%x", p.first, p.second, C - 1);
                                    for (auto &p : E3[i3].pares) printf(" %x%x%x", p.first, p.second, C);
                                    printf("\n");
                                }
                        }
                    }
                }
            });
        for (auto &t : hs) t.join();
    }
    printf("RESUMEN modo=%s N=%d bases=%d bases_malas=%ld emparejamientos=%d,%d,%d\n", DOS ? "dos" : "uno", N, nT, bases_malas, n1,
           n2, n3);
    printf("RESUMEN sistemas_de_%d_puntos=%ld malos_con_prefijo_malo_menor=%ld malos_minimos=%ld\n", N - 1, filas.load(),
           filas_muertas_antes.load(), filas_muertas_minimas.load());
    printf("RESUMEN sistemas_de_%d_puntos=%ld malos_con_prefijo_malo_de_%d_puntos_o_menos=%ld malos_minimos=%ld\n", N,
           celdas.load(), N - 1, celdas_muertas.load(), minimos.load());
    printf("RESUMEN disposiciones_usadas=%ld busquedas_de_continuacion=%ld\n", disps_usadas.load(), sucesores.load());
    return 0;
}
