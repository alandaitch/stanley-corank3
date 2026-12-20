// Control de B3_DIEZ_PUNTOS.md y de DIEZ_PUNTOS_POR_CAPAS.md. Ningún humano revisó este archivo.
//
// Arma la lista completa de sistemas de ternas rotulados sin pila en el orden puro,
// de 7 a N puntos (N <= 10), y responde preguntas buscando en esa lista.
// Comprueba casos. No prueba ningún enunciado general.
//
// Entrada: las listas de sistemas malos mínimos que escribe control_capas (líneas MINIMO),
// una por tamaño. Un sistema malo de n puntos es malo mínimo, o es un sistema malo de n-1
// puntos más ternas por el punto nuevo. El programa agrega esas ternas de todos los modos.
//
// Búsquedas (valen en los dos modos de control_capas):
//   - ULTIMO: el orden por peso con último punto f admite pila si y solo si el sistema con f
//     subido al rango más alto no está en la lista. Cuenta los últimos puntos buenos de cada
//     sistema malo. Escribe en un archivo los sistemas de N puntos sin ningún último punto bueno.
//   - M: en el modo uno, la Conjetura M pide que sirvan exactamente los f < min(k, n-1),
//     con k el tamaño del primer prefijo malo. Cuenta los casos y las fallas.
//   - QUITAR: quita un punto z de grado 0, 1 o 2, distinto del más pesado, y mira si el
//     sistema que queda está en la lista. «arregla» cuenta los que dejan de ser malos.
//
// Compilar: c++ -O2 -std=c++17 -o control_listas_malos control_listas_malos.cpp
// Uso:      ./control_listas_malos N min7 min8 min9 min10 [residuo]
//   Cada min es un archivo con líneas MINIMO, o un guion si no hay sistemas malos mínimos.
//   Las ternas van en hexadecimal.

#include <algorithm>
#include <array>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

using namespace std;
typedef uint64_t u64;

struct Sis {
    u64 m[2];   // las 120 ternas de 10 puntos caben en 128 bits
    bool operator<(const Sis &o) const { return m[0] != o.m[0] ? m[0] < o.m[0] : m[1] < o.m[1]; }
    bool operator==(const Sis &o) const { return m[0] == o.m[0] && m[1] == o.m[1]; }
};
static int tid[10][10][10];
static int tr_de[120][3];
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
    Sis s = {{0, 0}};
    char buf[4096];
    strncpy(buf, linea, sizeof(buf) - 1);
    buf[sizeof(buf) - 1] = 0;
    for (char *tok = strtok(buf, " \n"); tok; tok = strtok(nullptr, " \n")) {
        if (strlen(tok) != 3 || !isxdigit((unsigned char)tok[0])) continue;
        int v[3];
        for (int k = 0; k < 3; k++) v[k] = (tok[k] >= 'a') ? tok[k] - 'a' + 10 : tok[k] - '0';
        sort(v, v + 3);
        pon(s, v[0], v[1], v[2]);
    }
    return s;
}
static void rec_ext(int x, int n, bool cub[10][10], vector<char> &usado, Sis &act, vector<Sis> &res) {
    while (x < n && usado[x]) x++;
    if (x >= n) {
        res.push_back(act);
        return;
    }
    usado[x] = 1;
    rec_ext(x + 1, n, cub, usado, act, res);
    for (int y = x + 1; y < n; y++)
        if (!usado[y] && !cub[x][y]) {
            usado[y] = 1;
            Sis guarda = act;
            pon(act, x, y, n);
            rec_ext(x + 1, n, cub, usado, act, res);
            act = guarda;
            usado[y] = 0;
        }
    usado[x] = 0;
}
// el sistema s de n puntos más ternas {x,y,n}: pares libres y disjuntos, de todos los modos
static void extiende(const Sis &s, int n, vector<Sis> &res) {
    bool cubierto[10][10];
    memset(cubierto, 0, sizeof(cubierto));
    for (auto &t : ternas_de(s)) {
        cubierto[t[0]][t[1]] = cubierto[t[1]][t[0]] = true;
        cubierto[t[0]][t[2]] = cubierto[t[2]][t[0]] = true;
        cubierto[t[1]][t[2]] = cubierto[t[2]][t[1]] = true;
    }
    vector<char> usado(n, 0);
    Sis act = s;
    rec_ext(0, n, cubierto, usado, act, res);
}
// sube el punto f al rango más alto de un sistema de n puntos
static Sis sube(const Sis &s, int f, int n) {
    Sis r = {{0, 0}};
    for (auto &t : ternas_de(s)) {
        int v[3];
        for (int k = 0; k < 3; k++) v[k] = (t[k] == f) ? n - 1 : (t[k] > f ? t[k] - 1 : t[k]);
        sort(v, v + 3);
        pon(r, v[0], v[1], v[2]);
    }
    return r;
}
// quita el punto z con sus ternas y baja los rótulos mayores
static Sis quita(const Sis &s, int z) {
    Sis r = {{0, 0}};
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
        fprintf(stderr, "uso: control_listas_malos N min7 min8 min9 min10 [residuo]\n");
        return 1;
    }
    int N = atoi(argv[1]);
    if (N < 7 || N > 10) return 1;
    NTR = 0;
    for (int c = 2; c < 10; c++)   // ternas ordenadas por su punto mayor
        for (int a = 0; a < c; a++)
            for (int b = a + 1; b < c; b++) {
                tid[a][b][c] = NTR;
                tr_de[NTR][0] = a, tr_de[NTR][1] = b, tr_de[NTR][2] = c;
                NTR++;
            }
    vector<vector<Sis>> malos(11);
    vector<vector<int>> kprim(11);   // tamaño del primer prefijo malo
    auto lee = [&](const char *ruta, int n) {
        long c = 0;
        if (strcmp(ruta, "-") == 0) return c;
        FILE *f = fopen(ruta, "r");
        if (!f) {
            fprintf(stderr, "no abre %s\n", ruta);
            exit(1);
        }
        char linea[4096];
        while (fgets(linea, sizeof(linea), f))
            if (strncmp(linea, "MINIMO", 6) == 0) {
                malos[n].push_back(lee_linea(linea + 6));
                kprim[n].push_back(n);
                c++;
            }
        fclose(f);
        return c;
    };
    for (int n = 7; n <= N; n++) {
        if (n > 7)
            for (size_t i = 0; i < malos[n - 1].size(); i++) {
                vector<Sis> ext;
                extiende(malos[n - 1][i], n - 1, ext);
                for (auto &s : ext) {
                    malos[n].push_back(s);
                    kprim[n].push_back(kprim[n - 1][i]);
                }
            }
        long heredados = malos[n].size();
        long minimos = lee(argv[n - 5], n);
        printf("LISTA n=%d malos=%zu con_prefijo_malo_menor=%ld minimos=%ld\n", n, malos[n].size(), heredados, minimos);
    }
    vector<vector<Sis>> ord(11);
    for (int n = 7; n <= N; n++) {
        ord[n] = malos[n];
        sort(ord[n].begin(), ord[n].end());
        long rep = 0;
        for (size_t i = 1; i < ord[n].size(); i++)
            if (ord[n][i] == ord[n][i - 1]) rep++;
        if (rep) printf("OJO n=%d repetidos=%ld\n", n, rep);
    }
    auto esta = [&](const Sis &s, int n) { return binary_search(ord[n].begin(), ord[n].end(), s); };

    FILE *fr = (argc > 6) ? fopen(argv[6], "w") : nullptr;
    for (int n = 7; n <= N; n++) {
        long sin = 0, hist[11] = {0}, casos_m = 0, fallas_m = 0, por_k[11] = {0};
        for (size_t i = 0; i < malos[n].size(); i++) {
            int k = kprim[n][i];
            por_k[k]++;
            int buenos = 0;
            for (int f = 0; f < n - 1; f++) {
                bool sirve = !esta(sube(malos[n][i], f, n), n);
                if (sirve) buenos++;
                if (f < min(k, n - 1)) {
                    casos_m++;
                    if (!sirve) fallas_m++;
                }
            }
            hist[buenos]++;
            if (buenos == 0) {
                sin++;
                if (fr && n == N) {
                    for (auto &tr : ternas_de(malos[n][i])) fprintf(fr, "%x%x%x ", tr[0], tr[1], tr[2]);
                    fprintf(fr, "\n");
                }
            }
        }
        printf("ULTIMO n=%d malos=%zu sin_ultimo_punto_bueno=%ld | cantidad de ultimos puntos buenos:", n, malos[n].size(), sin);
        for (int b = 0; b < 11; b++)
            if (hist[b]) printf(" %d: %ld;", b, hist[b]);
        printf("\n");
        printf("M n=%d primer_prefijo_malo:", n);
        for (int k = 7; k <= 10; k++)
            if (por_k[k]) printf(" %d puntos: %ld;", k, por_k[k]);
        printf(" casos=%ld fallas=%ld (solo tiene sentido en el modo uno)\n", casos_m, fallas_m);
    }
    if (fr) fclose(fr);
    for (int n = 8; n <= N; n++) {
        long pares[3] = {0, 0, 0}, arregla[3] = {0, 0, 0};
        for (size_t i = 0; i < malos[n].size(); i++) {
            int grado[10] = {0};
            for (auto &t : ternas_de(malos[n][i])) grado[t[0]]++, grado[t[1]]++, grado[t[2]]++;
            for (int z = 0; z < n - 1; z++) {
                if (grado[z] > 2) continue;
                pares[grado[z]]++;
                if (!esta(quita(malos[n][i], z), n - 1)) arregla[grado[z]]++;
            }
        }
        printf("QUITAR n=%d grado 0: pares=%ld arregla=%ld | grado 1: pares=%ld arregla=%ld | grado 2: pares=%ld arregla=%ld\n", n,
               pares[0], arregla[0], pares[1], arregla[1], pares[2], arregla[2]);
    }
    return 0;
}
