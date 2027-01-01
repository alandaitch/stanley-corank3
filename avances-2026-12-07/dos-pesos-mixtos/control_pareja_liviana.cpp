// Control de la nota PAREJA_LIVIANA.md. Ningún humano revisó este programa.
//
// Trabaja por rangos: 1, 3, 5, 7 son las especiales; 0, 2, 4, 6, 8 son las clases de más; 9 es la letra nueva.
// Un origen S es una palabra de rangos con parejas en lugares seguidos. No admite las parejas {1,3} ni {5,7}.
// Un destino Y tiene las parejas {1,3} y {5,7} y las demás letras sueltas.
//
// Para cada origen con parejas y con continuación mira todas sus continuaciones. Comprueba cuatro lemas.
//   L:  {1,3} en el segundo hueco y el modo I sirve a x, con h1+1 <= x <= h2-1.
//       Arma el destino del lema y comprueba que continúa a S. Comprueba que toda pareja posterior a x es partible.
//   L': {1,3} en el primer hueco y el modo II sirve a x, con h1 <= x <= h2-2.
//       Arma el destino del lema. Comprueba que toda pareja anterior a x es partible.
//   C:  {1,3} en el primer hueco y el modo I sirve a todo lugar que pide en [h1, h2-2]. Cambia las parejas de Y.
//   C': {1,3} en el segundo hueco y el modo II sirve a todo lugar que pide en [h1+1, h2-1]. Cambia las parejas de Y.
// «Partible» se decide con una búsqueda directa, sin usar los lemas.
// Con dos parejas o más, clasifica cada forma por esquema y por el hueco de {1,3}, y sigue la prueba del Teorema L.
//
// Uso: ./control_pareja_liviana exh K [PARTE PARTES]      todos los orígenes con K letras de más
//      ./control_pareja_liviana azar K CASOS SEMILLA NMIN  orígenes al azar con NMIN parejas o más
// Compilar: c++ -O2 -std=c++17 -o control_pareja_liviana control_pareja_liviana.cpp
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <string>
#include <vector>
using namespace std;

static int N;                 // letras de S
static int rs[20];            // rangos de S, lugares 1..N
static char iniS[20];         // iniS[m] = 1: una pareja de S ocupa los lugares m y m+1
static int cs[20][10];        // cs[m][t] = letras de rango menor que t en S_m
static char pide[20];
static int dispo[10];         // letras sueltas de Y sin poner, por rango
static char usada[2];         // parejas de Y ya puestas
static int ys[24];
static char finY[24];         // finY[e] = 1: un bloque de Y termina en el lugar e
static int cy[24][10];
static int hueco[2], primera; // lugares de las parejas de Y; primera = 0 si {1,3} va antes
static int nh;

struct Cont { int h1, h2, primera; char sI[20], sII[20]; int y[24]; };
static vector<Cont> lista;
static bool solo_existe, hallado;

static void prepara() {
    for (int t = 1; t <= 9; t++) cs[0][t] = 0;
    for (int m = 1; m <= N; m++)
        for (int t = 1; t <= 9; t++) cs[m][t] = cs[m - 1][t] + (rs[m] < t);
    for (int m = 0; m <= N; m++) pide[m] = (m >= 1 && m <= N - 1 && !iniS[m]);
    for (int r = 0; r <= 9; r++) dispo[r] = 0;
    for (int m = 1; m <= N; m++) if (rs[m] % 2 == 0) dispo[rs[m]]++;
    dispo[9] = 1;
    usada[0] = usada[1] = 0;
    nh = 0;
    finY[0] = 1;
    for (int t = 1; t <= 9; t++) cy[0][t] = 0;
}

static bool okI(int m) {
    if (!finY[m]) return false;
    for (int t = 1; t <= 9; t++) if (cy[m][t] > cs[m][t]) return false;
    return true;
}

static bool okII(int m) {
    if (!finY[m + 1]) return false;
    for (int t = 1; t <= 9; t++) if (cy[m + 1][t] < cs[m][t]) return false;
    return true;
}

// e: lugares de Y ya puestos, con un bloque que termina en e. verif: los lugares hasta verif están servidos.
static void rec(int e, int verif) {
    if (hallado && solo_existe) return;
    for (int m = verif + 1; m <= e - 1; m++)
        if (pide[m] && !okI(m) && !okII(m)) return;
    if (e == N + 1) {
        hallado = true;
        if (solo_existe) return;
        Cont c;
        c.h1 = hueco[0]; c.h2 = hueco[1]; c.primera = primera;
        for (int m = 0; m <= N; m++) {
            c.sI[m] = !iniS[m] && okI(m);
            c.sII[m] = !iniS[m] && okII(m);
        }
        for (int m = 1; m <= N + 1; m++) c.y[m] = ys[m];
        lista.push_back(c);
        return;
    }
    int v = e - 1 > verif ? e - 1 : verif;
    for (int r = 0; r <= 9; r++) {
        if (r % 2 == 1 && r != 9) continue;
        if (!dispo[r]) continue;
        dispo[r]--;
        ys[e + 1] = r; finY[e + 1] = 1;
        for (int t = 1; t <= 9; t++) cy[e + 1][t] = cy[e][t] + (r < t);
        rec(e + 1, v);
        dispo[r]++;
    }
    if (e + 2 <= N + 1)
        for (int p = 0; p < 2; p++) {
            if (usada[p]) continue;
            usada[p] = 1;
            int x = p == 0 ? 1 : 5, y = x + 2;
            ys[e + 1] = x; ys[e + 2] = y; finY[e + 1] = 0; finY[e + 2] = 1;
            for (int t = 1; t <= 9; t++) {
                cy[e + 1][t] = cy[e][t] + (x < t);
                cy[e + 2][t] = cy[e + 1][t] + (y < t);
            }
            if (nh == 0) primera = p;
            hueco[nh++] = e + 1;
            rec(e + 2, v);
            nh--;
            usada[p] = 0;
        }
}

static bool tiene_continuacion() {
    prepara();
    solo_existe = true; hallado = false;
    rec(0, 0);
    return hallado;
}

static void todas() {
    prepara();
    solo_existe = false; hallado = false;
    lista.clear();
    rec(0, 0);
}

static bool todoI(const Cont &c, int x, int y) { for (int m = x; m <= y; m++) if (!c.sI[m]) return false; return true; }
static bool todoII(const Cont &c, int x, int y) { for (int m = x; m <= y; m++) if (!c.sII[m]) return false; return true; }

// Devuelve el nombre del esquema si la continuación está en una forma de la lista. Si no, la cadena vacía.
static string forma(const Cont &c) {
    int h1 = c.h1, h2 = c.h2, al1 = 0, al2 = 0, centrales = 0, jc = 0;
    for (int j = 1; j <= N - 1; j++) {
        if (!iniS[j]) continue;
        if (j == h1) al1 = 1;
        else if (j == h1 - 1) al1 = 2;
        else if (j == h2) al2 = 1;
        else if (j == h2 - 1) al2 = 2;
        else if (j >= h1 + 1 && j <= h2 - 2) { centrales++; jc = j; }
        else return "";
    }
    if (centrales > 1) return "";
    int a1 = al1 == 2 ? h1 - 2 : h1 - 1, b1 = al1 == 1 ? h1 + 1 : h1;
    int a2 = al2 == 2 ? h2 - 2 : h2 - 1, b2 = al2 == 1 ? h2 + 1 : h2;
    bool iniI = todoI(c, 0, a1), iniII = a1 >= 1 && todoII(c, 0, a1);
    if (!iniI && !iniII) return "";
    bool finI = todoI(c, b2, N), finII = todoII(c, b2, N);
    if (!finI && !finII) return "";
    string centro = "";
    int modoL = 0, modoR = 0;   // 1 = I, 2 = II
    bool aiaii = al1 == 1 && al2 == 2;
    if (!centrales) {
        if (todoI(c, b1, a2)) { centro = "-"; modoL = modoR = 1; }
        else if (todoII(c, b1, a2)) { centro = "-"; modoL = modoR = 2; }
        else {
            for (int p = b1 + 1; p <= a2 && centro == ""; p++)
                if (todoII(c, b1, p - 1) && todoI(c, p, a2)) { centro = "V"; modoL = 2; modoR = 1; }
            if (centro == "" && aiaii)
                for (int q = b1; q < a2 && centro == ""; q++)
                    if (todoI(c, b1, q) && todoII(c, q + 1, a2)) { centro = "W"; modoL = 1; modoR = 2; }
        }
    } else {
        if (todoII(c, b1, jc - 1) && todoI(c, jc + 1, a2)) { centro = "K1"; modoL = 2; modoR = 1; }
        else if (aiaii && todoI(c, b1, jc - 1) && todoII(c, jc + 1, a2)) { centro = "K3"; modoL = 1; modoR = 2; }
    }
    if (centro == "") return "";
    string t1 = al1 == 0 ? "H" : al1 == 1 ? (modoL == 1 ? "AI" : "KP") : (iniI ? "KP" : "AII");
    string t2 = al2 == 0 ? "H" : al2 == 1 ? (finII ? "KP" : "AI") : (modoR == 1 ? "KP" : "AII");
    return t1 + "." + centro + "." + t2;
}


// ---- Comprobación directa de un destino dado, para el origen que está en rs e iniS ----
// y[1..N+1], huecos g1 < g2. Devuelve true si cada lugar que pide queda servido.
static bool continua(const int *y, int g1, int g2) {
    int c[24][10];
    for (int t = 1; t <= 9; t++) c[0][t] = 0;
    for (int m = 1; m <= N + 1; m++) for (int t = 1; t <= 9; t++) c[m][t] = c[m - 1][t] + (y[m] < t);
    int a[24][10];
    for (int t = 1; t <= 9; t++) a[0][t] = 0;
    for (int m = 1; m <= N; m++) for (int t = 1; t <= 9; t++) a[m][t] = a[m - 1][t] + (rs[m] < t);
    for (int m = 1; m <= N - 1; m++) {
        if (iniS[m]) continue;
        bool uno = (m != g1 && m != g2), dos = (m + 1 != g1 && m + 1 != g2);
        for (int t = 1; t <= 9; t++) { if (c[m][t] > a[m][t]) uno = false; if (c[m + 1][t] < a[m][t]) dos = false; }
        if (!uno && !dos) return false;
    }
    return true;
}

static long long origenes = 0, conts = 0;
static long long nL = 0, fL_arma = 0, fL_part = 0, nLp = 0, fLp_arma = 0, fLp_part = 0, nC = 0, fC = 0, nCp = 0, fCp = 0;
static long long sinPartible[8];
struct Fila { long long formas = 0, fallas = 0; };
static map<string, Fila> tabla;

// partible[i]: la pareja i de S es partible, por búsqueda directa. Se calcula una vez por origen.
static int js[8], nj; static int part[8];
static bool partible(int i) {
    if (part[i] >= 0) return part[i];
    int j = js[i]; bool p = false;
    iniS[j] = 0; p = tiene_continuacion();
    if (!p) { swap(rs[j], rs[j + 1]); p = tiene_continuacion(); swap(rs[j], rs[j + 1]); }
    iniS[j] = 1; prepara();
    return part[i] = p;
}

// Destino del Lema L para el lugar x. Devuelve false si la construcción no sale o no continúa a S.
static bool armaL(const Cont &c, int x) {
    // Último bloque de S con una letra de rango >= 1. l = letras de rango 0 posteriores. cc = lugar de beta.
    int m = N, l = 0, cc = -1; bool Dpar = false;
    while (m >= 1) {
        if (m >= 2 && iniS[m - 1]) {
            if (rs[m] == 0 && rs[m - 1] == 0) { l += 2; m -= 2; continue; }
            cc = m; Dpar = true; break;
        }
        if (rs[m] == 0) { l++; m--; continue; }
        cc = m; break;
    }
    if (cc < x + 1) return false;                       // el lema dice que no pasa
    if (Dpar && cc - 1 < x + 1) return false;
    vector<int> resto; int ceros = 0;
    for (int p = x + 1; p <= N + 1; p++) { if (p == c.h2 || p == c.h2 + 1) continue; resto.push_back(c.y[p]); }
    sort(resto.begin(), resto.end()); reverse(resto.begin(), resto.end());   // de pesada a liviana
    for (int q = 0; q < l; q++) { if (resto.empty() || resto.back() != 0) return false; resto.pop_back(); ceros++; }
    int y[24];
    for (int p = 1; p <= x; p++) y[p] = c.y[p];
    int p = x + 1;
    for (int r : resto) y[p++] = r;
    if (p != cc) return false;
    y[cc] = 1; y[cc + 1] = 3;
    for (int q = 0; q < l; q++) y[cc + 2 + q] = 0;
    if (!continua(y, c.h1, cc)) return false;
    if (Dpar) {
        // S con D partida, con una letra de rango >= 1 en segundo lugar, tiene la misma continuación.
        int j = cc - 1; bool cambio = false;
        if (rs[cc] == 0) { swap(rs[j], rs[cc]); cambio = true; }
        iniS[j] = 0;
        bool ok = continua(y, c.h1, cc);
        iniS[j] = 1; if (cambio) swap(rs[j], rs[cc]);
        if (!ok) return false;
    }
    return true;
}

// Destino del Lema L' para el lugar x.
static bool armaLp(const Cont &c, int x) {
    int m = 1, l = 0, cc = -1; bool Dpar = false;
    while (m <= N) {
        if (m <= N - 1 && iniS[m]) {
            if (rs[m] == 0 && rs[m + 1] == 0) { l += 2; m += 2; continue; }
            cc = m; Dpar = true; break;
        }
        if (rs[m] == 0) { l++; m++; continue; }
        cc = m; break;
    }
    if (cc < 0 || cc > x) return false;
    if (Dpar && cc + 1 > x) return false;
    vector<int> resto;
    for (int p = 1; p <= x + 1; p++) { if (p == c.h1 || p == c.h1 + 1) continue; resto.push_back(c.y[p]); }
    sort(resto.begin(), resto.end());                    // de liviana a pesada
    for (int q = 0; q < l; q++) { if (resto.empty() || resto.front() != 0) return false; resto.erase(resto.begin()); }
    int y[24];
    for (int q = 1; q <= l; q++) y[q] = 0;
    y[l + 1] = 1; y[l + 2] = 3;
    int p = l + 3;
    for (int r : resto) y[p++] = r;
    if (p != x + 2) return false;
    for (int q = x + 2; q <= N + 1; q++) y[q] = c.y[q];
    if (!continua(y, l + 1, c.h2)) return false;
    if (Dpar) {
        int j = cc; bool cambio = false;
        if (rs[cc] == 0) { swap(rs[j], rs[j + 1]); cambio = true; }
        iniS[j] = 0;
        bool ok = continua(y, l + 1, c.h2);
        iniS[j] = 1; if (cambio) swap(rs[j], rs[j + 1]);
        if (!ok) return false;
    }
    return true;
}

static bool cambiada(const Cont &c) {
    int y[24];
    for (int p = 1; p <= N + 1; p++) y[p] = c.y[p];
    int u = y[c.h1], v = y[c.h1 + 1];
    y[c.h1] = y[c.h2]; y[c.h1 + 1] = y[c.h2 + 1]; y[c.h2] = u; y[c.h2 + 1] = v;
    return continua(y, c.h1, c.h2);
}

static void mira() {
    nj = 0; for (int j = 1; j <= N - 1; j++) if (iniS[j]) js[nj++] = j;
    if (nj == 0) return;
    origenes++;
    todas();
    if (lista.empty()) return;
    vector<Cont> cs2 = lista;
    for (int i = 0; i < nj; i++) part[i] = -1;
    conts += cs2.size();
    for (const Cont &c : cs2) {
        int h1 = c.h1, h2 = c.h2;
        bool ab2 = (c.y[h2] == 1);
        // Lema L
        if (ab2) {
            int xmin = -1;
            for (int x = h1 + 1; x <= h2 - 1; x++) if (!iniS[x] && c.sI[x]) { if (xmin < 0) xmin = x; nL++; if (!armaL(c, x)) fL_arma++; }
            if (xmin >= 0) for (int i = 0; i < nj; i++) if (js[i] >= xmin + 1 && !partible(i)) fL_part++;
        } else {
            int xmax = -1;
            for (int x = h1; x <= h2 - 2; x++) if (!iniS[x] && c.sII[x]) { xmax = x; nLp++; if (!armaLp(c, x)) fLp_arma++; }
            if (xmax >= 0) for (int i = 0; i < nj; i++) if (js[i] + 1 <= xmax && !partible(i)) fLp_part++;
        }
        // Lemas C y C'
        if (!ab2) {
            bool hip = true;
            for (int m = h1; m <= h2 - 2; m++) if (pide[m] && !c.sI[m]) hip = false;
            if (hip) { nC++; if (!cambiada(c)) fC++; }
        } else {
            bool hip = true;
            for (int m = h1 + 1; m <= h2 - 1; m++) if (pide[m] && !c.sII[m]) hip = false;
            if (hip) { nCp++; if (!cambiada(c)) fCp++; }
        }
        // Prueba del Teorema L, forma por forma
        if (nj >= 2) {
            string f = forma(c);
            if (f == "") continue;
            size_t p1 = f.find('.'), p2 = f.rfind('.');
            string t1 = f.substr(0, p1), t2 = f.substr(p2 + 1), paso;
            int al1 = 0, al2 = 0, i1 = -1, i2 = -1;
            for (int i = 0; i < nj; i++) { int j = js[i]; if (j == h1) { al1 = 1; i1 = i; } else if (j == h1 - 1) { al1 = 2; i1 = i; } else if (j == h2) { al2 = 1; i2 = i; } else if (j == h2 - 1) { al2 = 2; i2 = i; } }
            int b1 = al1 == 1 ? h1 + 1 : h1, a2 = al2 == 2 ? h2 - 2 : h2 - 1;
            bool falla = false;
            if (ab2) {
                if (t2 == "AI" || t2 == "KP") { paso = "L con x = a2"; if (!c.sI[a2] || a2 < h1 + 1 || !partible(i2)) falla = true; }
                else if (t1 == "AI") { paso = "L con x = b1"; if (!c.sI[b1]) falla = true; for (int i = 0; i < nj; i++) if (js[i] >= b1 + 1 && !partible(i)) falla = true; }
                else if (f == "KP.-.AII" || f == "AII.-.AII") { paso = "C' y L' con x = b1"; if (!cambiada(c) || !partible(i1)) falla = true; }
                else if (f == "KP.K1.H" || f == "AII.K1.H") paso = "queda";
                else { paso = "SIN PASO"; falla = true; }
            } else {
                if (t1 == "AII" || t1 == "KP") { paso = "L' con x = b1"; if (!c.sII[b1] || b1 > h2 - 2 || !partible(i1)) falla = true; }
                else if (t2 == "AII") { paso = "L' con x = a2"; if (!c.sII[a2]) falla = true; for (int i = 0; i < nj; i++) if (js[i] + 1 <= a2 && !partible(i)) falla = true; }
                else if (f == "AI.-.AI" || f == "AI.-.KP") { paso = "C y L con x = a2"; if (!cambiada(c) || !partible(i2)) falla = true; }
                else if (f == "H.K1.KP" || f == "H.K1.AI") paso = "queda";
                else { paso = "SIN PASO"; falla = true; }
            }
            char cl[160]; snprintf(cl, sizeof cl, "%d parejas  %-10s {1,3} en el hueco %d  %s", nj, f.c_str(), ab2 ? 2 : 1, paso.c_str());
            Fila &q = tabla[cl]; q.formas++; if (falla) q.fallas++;
        }
    }
    bool alguna = false;
    for (int i = 0; i < nj; i++) if (partible(i)) alguna = true;
    if (!alguna) sinPartible[nj]++;
    prepara();
}

static void informe() {
    printf("origenes con parejas: %lld; continuaciones miradas: %lld\n", origenes, conts);
    printf("Lema L: casos %lld; fallas del destino %lld; fallas de partible %lld\n", nL, fL_arma, fL_part);
    printf("Lema L': casos %lld; fallas del destino %lld; fallas de partible %lld\n", nLp, fLp_arma, fLp_part);
    printf("Lema C: casos %lld; fallas %lld\n", nC, fC);
    printf("Lema C': casos %lld; fallas %lld\n", nCp, fCp);
    for (int n = 1; n <= 6; n++) if (sinPartible[n]) printf("origenes con continuacion, %d parejas y ninguna partible: %lld\n", n, sinPartible[n]);
    for (auto &t : tabla) printf("forma: %s: %lld; fallas %lld\n", t.first.c_str(), t.second.formas, t.second.fallas);
}

// Recorre los juegos de parejas del origen que está en rs. La pareja va con el rango menor primero.
static void parejas(int j, int nmin, int puestas) {
    if (j >= N) {
        if (puestas >= nmin) mira();
        return;
    }
    parejas(j + 1, nmin, puestas);
    int a = rs[j], b = rs[j + 1];
    if (a <= b && !(a == 1 && b == 3) && !(a == 5 && b == 7)) {
        iniS[j] = 1;
        parejas(j + 2, nmin, puestas + 1);
        iniS[j] = 0;
    }
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
        string orden = argv[1];
    int K = atoi(argv[2]);
    N = 4 + K;
    for (int m = 0; m < 20; m++) iniS[m] = 0;
    if (orden == "exh") {
        int parte = argc > 4 ? atoi(argv[3]) : 0, partes = argc > 4 ? atoi(argv[4]) : 1;
        long long num = 0;
        vector<int> mas(K, 0);
        while (true) {
            vector<int> w = {1, 3, 5, 7};
            for (int x : mas) w.push_back(2 * x);
            sort(w.begin(), w.end());
            do {
                if (num++ % partes != parte) continue;
                for (int m = 1; m <= N; m++) rs[m] = w[m - 1];
                parejas(1, 0, 0);
            } while (next_permutation(w.begin(), w.end()));
            int i = K - 1;
            while (i >= 0 && mas[i] == 4) i--;
            if (i < 0) break;
            int v = mas[i] + 1;
            for (int x = i; x < K; x++) mas[x] = v;
        }
        printf("exhaustivo, letras de mas %d, parte %d de %d\n", K, parte, partes);
    } else {
        long long casos = atoll(argv[3]);
        mt19937 gen(atoi(argv[4]));
        int nmin = atoi(argv[5]);
        for (long long c = 0; c < casos; c++) {
            vector<int> w = {1, 3, 5, 7};
            for (int x = 0; x < K; x++) w.push_back(2 * (int)(gen() % 5));
            shuffle(w.begin(), w.end(), gen);
            for (int m = 1; m <= N; m++) rs[m] = w[m - 1];
            for (int m = 0; m < 20; m++) iniS[m] = 0;
            // Parejas al azar, de izquierda a derecha.
            int n = 0;
            for (int j = 1; j <= N - 1; j++) {
                int a = rs[j], b = rs[j + 1];
                bool vedada = (min(a, b) == 1 && max(a, b) == 3) || (min(a, b) == 5 && max(a, b) == 7);
                if (!vedada && gen() % 3 != 0) { iniS[j] = 1; n++; j++; }
            }
            if (n < nmin) continue;
            mira();
        }
        printf("al azar, letras de mas %d, casos %lld, semilla %s, parejas minimas %d\n", K, casos, argv[4], nmin);
    }
    informe();
    return 0;
}
