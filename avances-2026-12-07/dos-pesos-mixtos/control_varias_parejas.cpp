// Control de la nota VARIAS_PAREJAS.md. Ningún humano revisó este programa.
//
// Trabaja por rangos: 1, 3, 5, 7 son las especiales; 0, 2, 4, 6, 8 son las clases de más; 9 es la letra nueva.
// Un origen S es una palabra de rangos con parejas en lugares seguidos. No admite las parejas {1,3} ni {5,7}.
// Un destino Y tiene las parejas {1,3} y {5,7} y las demás letras sueltas.
//
// Para cada origen con continuación comprueba la Proposición G:
//   en cada grupo de continuaciones con las parejas de Y en los mismos lugares,
//   alguna continuación está en una forma de la lista, o alguna pareja de S es partible en los dos órdenes.
// Cuenta además los orígenes sin pareja partible, por cantidad de parejas y por esquema.
// Con dos parejas o más da una tabla: por esquema, qué parejas son partibles.
// La máscara suma 1 por la primera pareja de S, 2 por la segunda y 4 por la tercera.
//
// Uso: ./control_varias_parejas exh K [PARTE PARTES]      todos los orígenes con K letras de más
//      ./control_varias_parejas azar K CASOS SEMILLA NMIN  orígenes al azar con NMIN parejas o más
// Compilar: c++ -O2 -std=c++17 -o control_varias_parejas control_varias_parejas.cpp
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

struct Cont { int h1, h2, primera; char sI[20], sII[20]; };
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

struct Cuenta {
    long long con = 0, partible = 0, sin = 0, grupos = 0, gforma = 0, fallas = 0;
    map<string, long long> esquema;
};
static map<int, Cuenta> cuenta;
static map<string, map<int, long long> > tabla;
static long long origenes = 0;

// Mira el origen que está en rs e iniS.
static void mira() {
    origenes++;
    int n = 0;
    for (int j = 1; j <= N - 1; j++) n += iniS[j];
    todas();
    if (lista.empty()) return;
    vector<Cont> conts = lista;
    Cuenta &q = cuenta[n];
    q.con++;
    // Parejas partibles.
    bool alguna = false, dos = false;
    int mascara = 0, bit = 1;
    for (int j = 1; j <= N - 1; j++) {
        if (!iniS[j]) continue;
        iniS[j] = 0;
        bool o1 = tiene_continuacion(), o2 = o1;
        if (rs[j] != rs[j + 1]) {
            swap(rs[j], rs[j + 1]);
            o2 = tiene_continuacion();
            swap(rs[j], rs[j + 1]);
        }
        iniS[j] = 1;
        if (o1 || o2) { alguna = true; mascara |= bit; }
        bit <<= 1;
        if (o1 && o2) dos = true;
    }
    prepara();
    if (alguna) q.partible++; else q.sin++;
    // Grupos por lugares de las parejas de Y.
    map<int, string> grupo;
    map<string, int> vistos;
    for (const Cont &c : conts) {
        int clave = (c.h1 * 32 + c.h2) * 2 + c.primera;
        string f = forma(c);
        if (!grupo.count(clave)) grupo[clave] = "";
        if (f != "") { if (grupo[clave] == "") grupo[clave] = f; vistos[f] = 1; }
    }
    for (auto &g : grupo) {
        q.grupos++;
        if (g.second != "") q.gforma++;
        else if (!dos) {
            q.fallas++;
            if (q.fallas <= 3) {
                printf("FALLA n=%d:", n);
                for (int m = 1; m <= N; m++) printf(" %d", rs[m]);
                printf("  (parejas en");
                for (int j = 1; j <= N - 1; j++) if (iniS[j]) printf(" %d", j);
                printf("; huecos %d %d)\n", g.first / 64, (g.first / 2) % 32);
            }
        }
    }
    if (!alguna) for (auto &v : vistos) q.esquema[v.first]++;
    if (n >= 2) {
        for (auto &v : vistos) tabla[v.first][mascara]++;
        if (vistos.empty()) tabla["sin-forma-" + to_string(n)][mascara]++;
    }
}

static void informe() {
    printf("origenes mirados: %lld\n", origenes);
    for (auto &p : cuenta) {
        Cuenta &q = p.second;
        printf("parejas %d: con continuacion %lld; con pareja partible %lld; sin pareja partible %lld; grupos %lld; grupos con forma %lld; fallas %lld\n",
               p.first, q.con, q.partible, q.sin, q.grupos, q.gforma, q.fallas);
        for (auto &e : q.esquema) printf("    sin pareja partible, esquema %s: %lld\n", e.first.c_str(), e.second);
    }
    for (auto &t : tabla) {
        printf("tabla %-12s", t.first.c_str());
        for (auto &m : t.second) printf("  mascara %d: %lld", m.first, m.second);
        printf("\n");
    }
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
    if (argc < 3) { fprintf(stderr, "uso: exh K [PARTE PARTES] | azar K CASOS SEMILLA NMIN\n"); return 1; }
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
