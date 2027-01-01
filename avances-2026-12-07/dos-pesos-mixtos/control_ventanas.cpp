// Control de ONCE_PUNTOS_POR_CAPAS.md. Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Ventanas de tres palabras en el modelo de dominancia de un lado, con el orden puro.
// Una ventana con cima c son tres palabras seguidas:
//   W1: letras 0..c-3, parejas mu1 (ternas por el punto c-2)
//   W2: letras 0..c-2, parejas mu2 (ternas por el punto c-1)
//   W3: letras 0..c-1, parejas mu3 (ternas por el punto c)
// La ventana es buena si hay disposiciones B, M, A con B -> M -> A (de un lado).
// La ventana es geométrica si sus ternas forman un sistema de ternas.
// El programa recorre todas las ventanas geométricas y lista las malas.
// Una ventana es el sistema de c+1 puntos con todas sus ternas por los tres puntos más pesados.
//
// Compilar: c++ -O2 -std=c++17 -pthread -o control_ventanas control_ventanas.cpp
// Uso: ./control_ventanas c parte partes [maximo_de_malas_a_listar]
//   Recorre los emparejamientos mu2 con índice congruente con parte módulo partes.
//   Con c = 10 tarda 13 segundos. Con c = 11 y cuatro partes, de 1 a 3 minutos por parte.
//   Con maximo = 0 no lista las ventanas malas.

#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>

using namespace std;
typedef uint32_t u32;

static int C;                 // cima: W3 tiene C letras
static vector<uint8_t> sI;    // sI[P * N + V]: |V| = |P| y P <= V (Gale)
static vector<uint8_t> sII;   // sII[P * N + V]: |V| = |P| + 1 y sh(V) <= P
static int NM;                // cantidad de máscaras

struct Emp {                  // emparejamiento de las letras 0..n-1
    vector<pair<int, int>> pares;
    vector<u32> bloques;      // máscaras de los bloques: parejas y sueltas
    vector<uint8_t> tam;      // tamaño de cada bloque
    vector<u32> mascara;      // mascara[S]: unión de los bloques del subconjunto S
};

static void arma(Emp &e, int n) {
    u32 usadas = 0;
    e.bloques.clear();
    e.tam.clear();
    for (auto &p : e.pares) {
        e.bloques.push_back((1u << p.first) | (1u << p.second));
        e.tam.push_back(2);
        usadas |= (1u << p.first) | (1u << p.second);
    }
    for (int x = 0; x < n; x++)
        if (!(usadas >> x & 1)) {
            e.bloques.push_back(1u << x);
            e.tam.push_back(1);
        }
    int b = e.bloques.size();
    e.mascara.assign(1u << b, 0);
    for (u32 s = 1; s < (1u << b); s++) {
        int j = __builtin_ctz(s);
        e.mascara[s] = e.mascara[s & (s - 1)] | e.bloques[j];
    }
}

static void todos(int n, vector<Emp> &res) {
    // todos los emparejamientos de 0..n-1 (incluido el vacío)
    vector<pair<int, int>> act;
    vector<char> usado(n, 0);
    struct R {
        static void rec(int x, int n, vector<pair<int, int>> &act, vector<char> &usado, vector<Emp> &res) {
            while (x < n && usado[x]) x++;
            if (x >= n) {
                Emp e;
                e.pares = act;
                arma(e, n);
                res.push_back(e);
                return;
            }
            // x suelta
            usado[x] = 1;
            rec(x + 1, n, act, usado, res);
            // x con y > x
            for (int y = x + 1; y < n; y++)
                if (!usado[y]) {
                    usado[y] = 1;
                    act.push_back({x, y});
                    rec(x + 1, n, act, usado, res);
                    act.pop_back();
                    usado[y] = 0;
                }
            usado[x] = 0;
        }
    };
    R::rec(0, n, act, usado, res);
}

static bool geom2(const Emp &a, int ca, const Emp &b, int cb) {
    // las ternas {x,y,ca} de a y {x,y,cb} de b: ningún par de puntos dos veces
    uint8_t visto[16][16];
    for (int i = 0; i <= C; i++)
        for (int j = 0; j <= C; j++) visto[i][j] = 0;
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

// ¿Hay disposición B de e1 con B -> M?  nuevo[s] = máscara del corte de tamaño s de M, o ~0u.
static bool predecesor(const Emp &e1, const vector<u32> &nuevo) {
    int b = e1.bloques.size();
    static vector<uint8_t> alc;
    alc.assign(1u << b, 0);
    alc[0] = 1;
    u32 total = (1u << b) - 1;
    for (u32 s = 1; s <= total; s++) {
        u32 P = e1.mascara[s];
        int k = __builtin_popcount(P);
        bool bien = false;
        if (nuevo[k] != ~0u && sI[(size_t)P * NM + nuevo[k]]) bien = true;
        else if (nuevo[k + 1] != ~0u && sII[(size_t)P * NM + nuevo[k + 1]]) bien = true;
        if (!bien) continue;
        for (u32 r = s; r; r &= r - 1) {
            int j = __builtin_ctz(r);
            if (alc[s & ~(1u << j)]) {
                alc[s] = 1;
                break;
            }
        }
    }
    return alc[total];
}

// ¿Hay disposición A de e3 con M -> A?  viejo[k] = máscara del corte de tamaño k de M, o ~0u.
static vector<int8_t> memo;   // memo[2 * S + pendiente]: -1 sin calcular, 0 no, 1 sí
static bool sucesor_rec(const Emp &e3, const vector<u32> &viejo, u32 S, int pend) {
    int b = e3.bloques.size();
    u32 total = (1u << b) - 1;
    if (S == total) return true;   // el corte completo viejo siempre se sirve (ver abajo)
    int8_t &m = memo[2 * S + pend];
    if (m >= 0) return m;
    u32 P = e3.mascara[S];
    int s = __builtin_popcount(P);
    bool res = false;
    for (u32 r = total & ~S; r && !res; r &= r - 1) {
        int j = __builtin_ctz(r);
        u32 V = P | e3.bloques[j];
        int t = s + e3.tam[j];
        if (pend) {
            // el corte viejo de tamaño s sigue pendiente: pide un corte nuevo de tamaño s+1 con (ii)
            if (e3.tam[j] != 1 || !sII[(size_t)viejo[s] * NM + V]) continue;
        }
        if (e3.tam[j] == 2 && viejo[s + 1] != ~0u) {
            // no hay corte nuevo de tamaño s+1: el corte viejo s+1 pide (ii) con V
            if (!sII[(size_t)viejo[s + 1] * NM + V]) continue;
        }
        int pend2 = 0;
        if (t < (int)viejo.size() && viejo[t] != ~0u && !sI[(size_t)viejo[t] * NM + V]) pend2 = 1;
        if (sucesor_rec(e3, viejo, S | (1u << j), pend2)) res = true;
    }
    m = res;
    return res;
}

static bool sucesor(const Emp &e3, const vector<u32> &viejo) {
    int b = e3.bloques.size();
    memo.assign(2u << b, -1);
    return sucesor_rec(e3, viejo, 0, 0);
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "uso: control_ventanas c parte partes [maximo]\n");
        return 1;
    }
    C = atoi(argv[1]);
    int parte = atoi(argv[2]), partes = atoi(argv[3]);
    long maximo = argc > 4 ? atol(argv[4]) : 1000000;
    NM = 1 << C;
    // tablas de servicio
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
    vector<Emp> E1, E2, E3;
    todos(C - 2, E1);
    todos(C - 1, E2);
    todos(C, E3);
    int n1 = E1.size(), n2 = E2.size(), n3 = E3.size();
    int pal = (n3 + 63) / 64;
    long validas = 0, malas = 0, listadas = 0;
    long disp_total = 0;
    vector<long> malas_por_sueltas(C + 1, 0), validas_por_sueltas(C + 1, 0);
    // compatibilidad geométrica por pares de emparejamientos (un conflicto siempre es entre dos centros)
    vector<vector<uint64_t>> c13(n1, vector<uint64_t>(pal, 0)), c23(n2, vector<uint64_t>(pal, 0));
    vector<vector<uint64_t>> clase(C + 1, vector<uint64_t>(pal, 0));
    for (int i3 = 0; i3 < n3; i3++) clase[C - 2 * (int)E3[i3].pares.size()][i3 >> 6] |= 1ull << (i3 & 63);
    for (int i1 = 0; i1 < n1; i1++)
        for (int i3 = 0; i3 < n3; i3++)
            if (geom2(E1[i1], C - 2, E3[i3], C)) c13[i1][i3 >> 6] |= 1ull << (i3 & 63);
    for (int i2 = 0; i2 < n2; i2++) {
        if (i2 % partes != parte) continue;
        for (int i3 = 0; i3 < n3; i3++)
            if (geom2(E2[i2], C - 1, E3[i3], C)) c23[i2][i3 >> 6] |= 1ull << (i3 & 63);
    }
    mt19937 rng(12345);
    for (int i2 = 0; i2 < n2; i2++) {
        if (i2 % partes != parte) continue;
        const Emp &e2 = E2[i2];
        // pares (mu1, mu3) válidos todavía sin cubrir
        vector<vector<uint64_t>> U(n1, vector<uint64_t>(pal, 0));
        vector<int> filas;
        long pend_total = 0;
        for (int i1 = 0; i1 < n1; i1++) {
            if (!geom2(E1[i1], C - 2, e2, C - 1)) continue;
            bool alguna = false;
            for (int w = 0; w < pal; w++) {
                uint64_t bits = c13[i1][w] & c23[i2][w];
                U[i1][w] = bits;
                if (bits) alguna = true;
                validas += __builtin_popcountll(bits);
                pend_total += __builtin_popcountll(bits);
                for (int s = 0; s <= C; s++) validas_por_sueltas[s] += __builtin_popcountll(bits & clase[s][w]);
            }
            if (alguna) filas.push_back(i1);
        }
        // disposiciones de W2 en orden barajado
        int b2 = e2.bloques.size();
        vector<int> perm(b2);
        for (int i = 0; i < b2; i++) perm[i] = i;
        vector<vector<int>> perms;
        do {
            perms.push_back(perm);
        } while (next_permutation(perm.begin(), perm.end()));
        shuffle(perms.begin(), perms.end(), rng);
        vector<int8_t> suc(n3);
        for (auto &pm : perms) {
            if (pend_total == 0) break;
            disp_total++;
            // cortes de M
            vector<u32> corte(C + 2, ~0u);
            u32 acc = 0;
            for (int i = 0; i < b2; i++) {
                acc |= e2.bloques[pm[i]];
                corte[__builtin_popcount(acc)] = acc;
            }
            fill(suc.begin(), suc.end(), -1);
            for (int i1 : filas) {
                bool queda = false;
                for (int w = 0; w < pal; w++)
                    if (U[i1][w]) {
                        queda = true;
                        break;
                    }
                if (!queda) continue;
                if (!predecesor(E1[i1], corte)) continue;
                for (int w = 0; w < pal; w++) {
                    uint64_t bits = U[i1][w];
                    while (bits) {
                        int i3 = (w << 6) | __builtin_ctzll(bits);
                        bits &= bits - 1;
                        if (suc[i3] < 0) suc[i3] = sucesor(E3[i3], corte);
                        if (suc[i3]) {
                            U[i1][w] &= ~(1ull << (i3 & 63));
                            pend_total--;
                        }
                    }
                }
            }
        }
        // lo que queda son ventanas malas
        for (int i1 : filas)
            for (int i3 = 0; i3 < n3; i3++)
                if (U[i1][i3 >> 6] >> (i3 & 63) & 1) {
                    malas++;
                    malas_por_sueltas[C - 2 * (int)E3[i3].pares.size()]++;
                    if (listadas < maximo) {
                        listadas++;
                        printf("MALA");
                        for (auto &p : E1[i1].pares) printf(" %x%x%x", p.first, p.second, C - 2);
                        for (auto &p : e2.pares) printf(" %x%x%x", p.first, p.second, C - 1);
                        for (auto &p : E3[i3].pares) printf(" %x%x%x", p.first, p.second, C);
                        printf("\n");
                    }
                }
        fflush(stdout);
    }
    printf("RESUMEN c=%d parte=%d/%d emparejamientos=%d,%d,%d ventanas_geometricas=%ld malas=%ld disposiciones_usadas=%ld\n",
           C, parte, partes, n1, n2, n3, validas, malas, disp_total);
    printf("POR_SUELTAS_DE_LA_CIMA (sueltas: geometricas, malas):");
    for (int s = 0; s <= C; s++)
        if (validas_por_sueltas[s]) printf(" %d: %ld, %ld;", s, validas_por_sueltas[s], malas_por_sueltas[s]);
    printf("\n");
    return 0;
}
