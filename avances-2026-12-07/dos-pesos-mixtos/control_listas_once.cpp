// Control de ONCE_PUNTOS_POR_CAPAS.md. Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Arma la lista completa de sistemas malos de 7 a N puntos (orden puro, pila de un lado) y decide
// por búsqueda en esa lista: la Conjetura M, los últimos puntos buenos, la quita de un punto.
// Es control_listas_malos.cpp con máscaras de 192 bits, para llegar a 11 puntos.
//
// Compilar: c++ -O2 -std=c++17 -pthread -o control_listas_once control_listas_once.cpp
// Uso: ./control_listas_once N min7 min8 min9 min10 [minimos11.bin] [residuo.txt]
//   N de 7 a 11. Cada min es un archivo con líneas "MINIMO t1 t2 ..." (ternas en hexadecimal),
//   o "-" si no hay sistemas malos mínimos de ese tamaño.
//   minimos11.bin: la salida binaria de control_capas_cuatro con N = 11.
//   Con N = 11 tarda unos 5 minutos y usa 2,3 GB.
//   Si la variable de entorno FALLAS_M nombra un archivo, escribe ahí cada falla de la Conjetura M.
// Líneas de salida:
//   LISTA: sistemas malos por tamaño. M: casos y fallas de la Conjetura M.
//   ULTIMO: cantidad de últimos puntos buenos. CRITICO: quita de un punto del primer prefijo malo.
//   LLENO: puntos que están en una terna con cada otro punto. QUITAR: quita de un punto de grado 0, 1 o 2.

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

static int N, C, NM, MT, HILOS;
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


struct Sis {
    u64 m[3];
    bool operator<(const Sis &o) const {
        if (m[0] != o.m[0]) return m[0] < o.m[0];
        if (m[1] != o.m[1]) return m[1] < o.m[1];
        return m[2] < o.m[2];
    }
    bool operator==(const Sis &o) const { return m[0] == o.m[0] && m[1] == o.m[1] && m[2] == o.m[2]; }
};
static int tid[12][12][12];
static int tr_de[220][3];
static int NTR;

static inline void pon(Sis &s, int a, int b, int c) {
    int t = tid[a][b][c];
    s.m[t >> 6] |= 1ull << (t & 63);
}
static vector<array<int, 3>> ternas_de(const Sis &s) {
    vector<array<int, 3>> r;
    for (int t = 0; t < NTR; t++)
        if (s.m[t >> 6] >> (t & 63) & 1) r.push_back({tr_de[t][0], tr_de[t][1], tr_de[t][2]});
    return r;
}
static Sis lee_linea(const char *linea) {
    Sis s = {{0, 0, 0}};
    char buf[4096];
    strncpy(buf, linea, sizeof(buf) - 1);
    buf[sizeof(buf) - 1] = 0;
    for (char *tok = strtok(buf, " \n"); tok; tok = strtok(nullptr, " \n")) {
        if (strlen(tok) != 3 || !isxdigit(tok[0])) continue;
        int v[3];
        for (int k = 0; k < 3; k++) v[k] = (tok[k] >= 'a') ? tok[k] - 'a' + 10 : tok[k] - '0';
        sort(v, v + 3);
        pon(s, v[0], v[1], v[2]);
    }
    return s;
}
// extensiones: el sistema s de n puntos más ternas {x,y,n} con pares libres disjuntos
static void extiende(const Sis &s, int n, vector<Sis> &res) {
    bool cubierto[12][12] = {{false}};
    for (auto &t : ternas_de(s)) {
        cubierto[t[0]][t[1]] = cubierto[t[1]][t[0]] = true;
        cubierto[t[0]][t[2]] = cubierto[t[2]][t[0]] = true;
        cubierto[t[1]][t[2]] = cubierto[t[2]][t[1]] = true;
    }
    vector<char> usado(n, 0);
    Sis act = s;
    struct R {
        static void rec(int x, int n, bool cub[12][12], vector<char> &usado, Sis &act, vector<Sis> &res) {
            while (x < n && usado[x]) x++;
            if (x >= n) {
                res.push_back(act);
                return;
            }
            usado[x] = 1;
            rec(x + 1, n, cub, usado, act, res);
            for (int y = x + 1; y < n; y++)
                if (!usado[y] && !cub[x][y]) {
                    usado[y] = 1;
                    Sis guarda = act;
                    pon(act, x, y, n);
                    rec(x + 1, n, cub, usado, act, res);
                    act = guarda;
                    usado[y] = 0;
                }
            usado[x] = 0;
        }
    };
    R::rec(0, n, cubierto, usado, act, res);
}
// sube el punto f al rango más alto de un sistema de n puntos
static Sis sube(const Sis &s, int f, int n) {
    Sis r = {{0, 0, 0}};
    for (auto &t : ternas_de(s)) {
        int v[3];
        for (int k = 0; k < 3; k++) v[k] = (t[k] == f) ? n - 1 : (t[k] > f ? t[k] - 1 : t[k]);
        sort(v, v + 3);
        pon(r, v[0], v[1], v[2]);
    }
    return r;
}
// quita el punto z (y sus ternas) y baja los rótulos mayores
static Sis quita(const Sis &s, int z) {
    Sis r = {{0, 0, 0}};
    for (auto &t : ternas_de(s)) {
        if (t[0] == z || t[1] == z || t[2] == z) continue;
        int v[3];
        for (int k = 0; k < 3; k++) v[k] = (t[k] > z ? t[k] - 1 : t[k]);
        pon(r, v[0], v[1], v[2]);
    }
    return r;
}

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "uso: control_listas_once N min7 min8 min9 min10 [minimos11.bin] [residuo.txt]\n");
        return 1;
    }
    N = atoi(argv[1]);
    NTR = 0;
    // ternas ordenadas por su punto mayor: las 165 ternas de 11 puntos caben en 192 bits
    for (int c = 2; c < 11; c++)
        for (int a = 0; a < c; a++)
            for (int b = a + 1; b < c; b++) {
                tid[a][b][c] = NTR;
                tr_de[NTR][0] = a, tr_de[NTR][1] = b, tr_de[NTR][2] = c;
                NTR++;
            }
    if (NTR != 165) return 2;
    vector<vector<Sis>> malos(12);     // malos[n]: sistemas malos de n puntos
    vector<vector<int>> kprim(12);     // tamaño del primer prefijo malo
    auto lee = [&](const char *ruta, int n) {
        FILE *f = fopen(ruta, "r");
        if (!f) {
            fprintf(stderr, "no abre %s\n", ruta);
            exit(1);
        }
        char linea[4096];
        long c = 0;
        while (fgets(linea, sizeof(linea), f))
            if (strncmp(linea, "MINIMO", 6) == 0) {
                malos[n].push_back(lee_linea(linea + 6));
                kprim[n].push_back(n);
                c++;
            }
        fclose(f);
        return c;
    };
    // argumentos: N min7 min8 min9 min10 [minimos11.bin] [residuo.txt]   ("-" = no hay)
    long m7 = lee(argv[2], 7);
    for (int n = 8; n <= N; n++) {
        for (size_t i = 0; i < malos[n - 1].size(); i++) {
            vector<Sis> ext;
            extiende(malos[n - 1][i], n - 1, ext);
            for (auto &s : ext) {
                malos[n].push_back(s);
                kprim[n].push_back(kprim[n - 1][i]);
            }
        }
        long heredados = malos[n].size(), minimos = 0;
        if (n >= 8 && n <= 10 && argc > n - 5 && strcmp(argv[n - 5], "-") != 0) minimos = lee(argv[n - 5], n);
        if (n == 11 && argc > 6 && strcmp(argv[6], "-") != 0) {
            // decodifica los registros de capas4 con N = 11: base de 7 puntos y cuatro emparejamientos
            C = 10;
            MT = 7;
            NM = 1 << C;
            for (int x = 0; x < 16; x++)
                for (int y = 0; y < 16; y++) pid_[x][y] = 63;
            int np = 0;
            for (int x = 0; x < MT; x++)
                for (int y = x + 1; y < MT; y++) pid_[x][y] = pid_[y][x] = np++;
            EMP.assign(C + 1, {});
            for (int k = 7; k <= C; k++) {
                vector<pair<int, int>> act;
                vector<char> usado(k, 0);
                rec_emp(0, k, act, usado, EMP[k], false);
            }
            vector<array<int, 3>> todas;
            for (int a = 0; a < MT; a++)
                for (int b = a + 1; b < MT; b++)
                    for (int c = b + 1; c < MT; c++) todas.push_back({a, b, c});
            vector<array<int, 3>> act;
            BASES.clear();
            rec_base(0, todas, act, 0);
            FILE *f = fopen(argv[6], "rb");
            if (!f) {
                fprintf(stderr, "no abre %s\n", argv[6]);
                exit(1);
            }
            u32 reg[5];
            while (fread(reg, sizeof(u32), 5, f) == 5) {
                Sis s = {{0, 0, 0}};
                for (auto &t : BASES[reg[0]].ternas) pon(s, t[0], t[1], t[2]);
                for (int k = 0; k < 4; k++)
                    for (auto &p : EMP[7 + k][reg[1 + k]].pares) pon(s, p.first, p.second, 7 + k);
                malos[11].push_back(s);
                kprim[11].push_back(11);
                minimos++;
            }
            fclose(f);
        }
        printf("LISTA n=%d malos=%zu heredados=%ld minimos=%ld\n", n, malos[n].size(), heredados, minimos);
    }
    printf("LISTA n=7 malos=%ld\n", m7);
    // índices ordenados para buscar
    vector<vector<Sis>> ord(12);
    for (int n = 7; n <= N; n++) {
        ord[n] = malos[n];
        sort(ord[n].begin(), ord[n].end());
        long rep = 0;
        for (size_t i = 1; i < ord[n].size(); i++)
            if (ord[n][i] == ord[n][i - 1]) rep++;
        if (rep) printf("OJO n=%d repetidos=%ld\n", n, rep);
    }
    auto esta = [&](const Sis &s, int n) { return binary_search(ord[n].begin(), ord[n].end(), s); };
    // Conjetura M: para f < min(k, n-1), el sistema con f subido debe ser bueno
    for (int n = 7; n <= N; n++) {
        long casos = 0, fallas = 0, por_k[12] = {0}, falla_kf[12][12] = {{0}}, sistemas_con_falla = 0;
        FILE *ffm = (n == N && getenv("FALLAS_M")) ? fopen(getenv("FALLAS_M"), "w") : nullptr;
        for (size_t i = 0; i < malos[n].size(); i++) {
            int k = kprim[n][i];
            por_k[k]++;
            for (int f = 0; f < min(k, n - 1); f++) {
                casos++;
                if (esta(sube(malos[n][i], f, n), n)) {
                    fallas++;
                    falla_kf[k][f]++;
                    if (ffm) {
                        fprintf(ffm, "%d %d |", k, f);
                        for (auto &t : ternas_de(malos[n][i])) fprintf(ffm, " %x%x%x", t[0], t[1], t[2]);
                        fprintf(ffm, "\n");
                    }
                    if (fallas <= 5) {
                        printf("FALLA_M n=%d f=%d k=%d:", n, f, k);
                        for (auto &t : ternas_de(malos[n][i])) printf(" %x%x%x", t[0], t[1], t[2]);
                        printf("\n");
                    }
                }
            }
        }
        printf("M n=%d sistemas_malos=%zu (k=7: %ld, k=9: %ld, k=11: %ld) casos=%ld fallas=%ld\n", n, malos[n].size(),
               por_k[7], por_k[9], por_k[11], casos, fallas);
        if (ffm) fclose(ffm);
        if (fallas) {
            printf("M n=%d fallas por (k, f):", n);
            for (int k = 0; k < 12; k++)
                for (int f = 0; f < 12; f++)
                    if (falla_kf[k][f]) printf(" (%d,%d): %ld;", k, f, falla_kf[k][f]);
            printf("\n");
        }
    }
    // residuo: sistemas malos de N puntos que ningún último punto arregla (para el modelo de dos lados)
    {
        FILE *fr = (argc > 7) ? fopen(argv[7], "w") : nullptr;
        for (int n = 7; n <= N; n++) {
            long sin = 0, hist[12] = {0};
            for (size_t i = 0; i < malos[n].size(); i++) {
                int buenos = 0;
                for (int f = 0; f < n - 1; f++)
                    if (!esta(sube(malos[n][i], f, n), n)) buenos++;
                hist[buenos]++;
                if (buenos == 0) {
                    sin++;
                    if (fr && n == N) {
                        for (auto &tr : ternas_de(malos[n][i])) fprintf(fr, "%x%x%x ", tr[0], tr[1], tr[2]);
                        fprintf(fr, "\n");
                    }
                }
            }
            printf("ULTIMO n=%d malos=%zu sin_ningun_ultimo_punto=%ld | por cantidad de ultimos puntos buenos:", n, malos[n].size(), sin);
            for (int b = 0; b < 12; b++)
                if (hist[b]) printf(" %d: %ld;", b, hist[b]);
            printf("\n");
        }
        if (fr) fclose(fr);
    }
    // criticidad: quitar un punto z del primer prefijo malo (no el más pesado del sistema). ¿Queda un sistema malo?
    for (int n = 8; n <= N; n++) {
        long pares_min[8] = {0}, malos_min[8] = {0}, pares_otros[12] = {0}, malos_otros[12] = {0};
        long lleno_pares = 0, lleno_falla_m = 0, falla_m_no_lleno = 0;
        for (size_t i = 0; i < malos[n].size(); i++) {
            int k = kprim[n][i];
            int grado[12] = {0};
            bool junto[12][12] = {{false}};
            auto ts = ternas_de(malos[n][i]);
            for (auto &t : ts) {
                grado[t[0]]++, grado[t[1]]++, grado[t[2]]++;
                for (int a = 0; a < 3; a++)
                    for (int b = 0; b < 3; b++) junto[t[a]][t[b]] = true;
            }
            for (int z = 0; z < min(k, n - 1); z++) {
                bool malo = esta(quita(malos[n][i], z), n - 1);
                if (k == n) {
                    pares_min[min(grado[z], 7)]++;
                    if (malo) malos_min[min(grado[z], 7)]++;
                    bool lleno = true;
                    for (int y = 0; y < n; y++)
                        if (y != z && !junto[z][y]) lleno = false;
                    bool falla_m = esta(sube(malos[n][i], z, n), n);
                    if (lleno) {
                        lleno_pares++;
                        if (falla_m) lleno_falla_m++;
                    } else if (falla_m) falla_m_no_lleno++;
                } else {
                    pares_otros[k]++;
                    if (malo) malos_otros[k]++;
                }
            }
        }
        printf("CRITICO n=%d minimos (grado de z: pares, queda malo):", n);
        for (int g = 0; g < 8; g++)
            if (pares_min[g]) printf(" %d: %ld, %ld;", g, pares_min[g], malos_min[g]);
        printf(" | no minimos (k: pares con z < k, queda malo):");
        for (int k = 0; k < 12; k++)
            if (pares_otros[k]) printf(" %d: %ld, %ld;", k, pares_otros[k], malos_otros[k]);
        printf("\n");
        printf("LLENO n=%d minimos: pares (S, z) con z lleno y z < n-1: %ld; de ellos con z ultimo sin pila: %ld; fallas de M con z no lleno: %ld\n",
               n, lleno_pares, lleno_falla_m, falla_m_no_lleno);
    }
    // forma pura de G1 y grado 0: quitar un punto z de grado <= 1 (no el más pesado) de un sistema malo deja uno malo
    for (int n = 8; n <= N; n++) {
        long pares[3] = {0, 0, 0}, fallas[3] = {0, 0, 0};
        for (size_t i = 0; i < malos[n].size(); i++) {
            int grado[12] = {0};
            auto ts = ternas_de(malos[n][i]);
            for (auto &t : ts) grado[t[0]]++, grado[t[1]]++, grado[t[2]]++;
            for (int z = 0; z < n - 1; z++) {
                if (grado[z] > 2) continue;
                pares[grado[z]]++;
                if (!esta(quita(malos[n][i], z), n - 1)) {
                    fallas[grado[z]]++;
                    if (grado[z] == 1 && fallas[1] <= 5) {
                        printf("FALLA_G1 n=%d z=%d:", n, z);
                        for (auto &t : ts) printf(" %x%x%x", t[0], t[1], t[2]);
                        printf("\n");
                    }
                }
            }
        }
        printf("QUITAR n=%d grado0: pares=%ld arregla=%ld | grado1: pares=%ld arregla=%ld | grado2: pares=%ld arregla=%ld\n", n,
               pares[0], fallas[0], pares[1], fallas[1], pares[2], fallas[2]);
    }
    return 0;
}
