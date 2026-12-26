// Casos mínimos entre las palabras de una lista de estructuras, por búsqueda directa.
// Programa de la nota UNA_PAREJA.md. Ningún humano revisó este programa.
//
// Uso: ./casos_por_estructura lista ARCHIVO...        palabras de las estructuras de los archivos
//      ./casos_por_estructura bruto K [PARTE PARTES]  toda palabra con una pareja y K letras de más
//
// Una estructura es un renglón: segmentos [rangos] y cortes de S (cR: una letra; QRS: la pareja).
// La búsqueda directa arma Y bloque por bloque. Comprueba (i) y (ii) en los nueve umbrales de borde.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

static const int DEMAS[5] = {0, 2, 4, 6, 8};
static const char NOMBRE[] = "0a1b2e3f4";
static int N;
static int S[24];
static bool pide[24];
static int LS[24][10];
static int total[10];
static std::unordered_map<unsigned, char> memo;

// n: lugares de Y ya puestos. rem: letras sueltas de Y que quedan, por rango. p1, p2: parejas de Y que quedan.
// pend: el prefijo n de S no quedó servido por (i); lo debe servir (ii) con el prefijo n+1 de Y.
static bool rec(int n, int rem[10], int p1, int p2, int pend) {
    if (n == N + 1) return true;
    unsigned key = 0;
    for (int i = 0; i < 5; i++) key = key * 16 + (unsigned)rem[DEMAS[i]];
    key = (((key * 2 + (unsigned)rem[9]) * 2 + (unsigned)p1) * 2 + (unsigned)p2) * 2 + (unsigned)pend;
    auto it = memo.find(key);
    if (it != memo.end()) return it->second;
    int LY[10];
    {
        int usado[10];
        for (int r = 0; r < 10; r++) usado[r] = total[r] - rem[r];
        usado[1] = usado[3] = 1 - p1;
        usado[5] = usado[7] = 1 - p2;
        int acc = 0;
        for (int t = 1; t <= 9; t++) { acc += usado[t - 1]; LY[t] = acc; }
    }
    bool res = false;
    for (int k = 0; k < 6 && !res; k++) {                 // una letra suelta
        int r = k < 5 ? DEMAS[k] : 9;
        if (!rem[r]) continue;
        int n2 = n + 1, L2[10];
        for (int t = 1; t <= 9; t++) L2[t] = LY[t] + (r < t ? 1 : 0);
        bool ok = true;
        if (pend) for (int t = 1; t <= 9; t++) if (L2[t] < LS[n][t]) { ok = false; break; }      // (ii) para n
        if (!ok) continue;
        int pend2 = 0;
        if (n2 <= N - 1 && pide[n2]) for (int t = 1; t <= 9; t++) if (L2[t] > LS[n2][t]) { pend2 = 1; break; }   // (i) para n2
        rem[r]--;
        res = rec(n2, rem, p1, p2, pend2);
        rem[r]++;
    }
    for (int q = 0; q < 2 && !res; q++) {                 // una pareja
        if (q == 0 ? !p1 : !p2) continue;
        if (pend || n + 2 > N + 1) continue;
        int x = q == 0 ? 1 : 5, y = x + 2, L2[10];
        for (int t = 1; t <= 9; t++) L2[t] = LY[t] + (x < t ? 1 : 0) + (y < t ? 1 : 0);
        bool ok = true;
        int m = n + 1;                                      // el prefijo n+1 de Y no existe: (ii) para n+1
        if (m <= N - 1 && pide[m]) for (int t = 1; t <= 9; t++) if (L2[t] < LS[m][t]) { ok = false; break; }
        if (!ok) continue;
        int n2 = n + 2, pend2 = 0;
        if (n2 <= N - 1 && pide[n2]) for (int t = 1; t <= 9; t++) if (L2[t] > LS[n2][t]) { pend2 = 1; break; }
        res = rec(n2, rem, q == 0 ? 0 : p1, q == 1 ? 0 : p2, pend2);
    }
    memo[key] = res;
    return res;
}

// w: palabra de rangos. j: lugar de la primera letra de la pareja de S, desde 1; 0 si no hay pareja.
static bool continua(const std::vector<int>& w, int j) {
    N = (int)w.size();
    int rem[10];
    memset(rem, 0, sizeof rem);
    for (int i = 0; i < N; i++) { S[i + 1] = w[i]; if (w[i] % 2 == 0) rem[w[i]]++; }
    rem[9] = 1;
    memcpy(total, rem, sizeof rem);
    for (int m = 0; m <= N; m++) {
        pide[m] = (m >= 1 && m <= N - 1 && m != j);
        for (int t = 1; t <= 9; t++) LS[m][t] = (m ? LS[m - 1][t] : 0) + (m && S[m] < t ? 1 : 0);
    }
    memo.clear();
    return rec(0, rem, 1, 1, 0);
}

// 0: sin continuación. 1: con continuación, no mínima. 2: caso mínimo.
static int clase(const std::vector<int>& w, int j) {
    if (j) {
        if (continua(w, 0)) return 1;                       // partida en el orden dado: Lema H
        if (!continua(w, j)) return 0;
        if (w[j - 1] != w[j]) {
            std::vector<int> u = w;
            std::swap(u[j - 1], u[j]);
            if (continua(u, 0)) return 1;
        }
    } else if (!continua(w, 0)) return 0;
    for (int i = 0; i < (int)w.size(); i++) {
        if (w[i] % 2) continue;
        if (j && (i == j - 1 || i == j)) continue;
        std::vector<int> u = w;
        u.erase(u.begin() + i);
        if (continua(u, (j && i < j - 1) ? j - 1 : j)) return 1;
    }
    return 2;
}

static std::map<int, long> palabras, minimas, muertas;

static void imprime(const std::vector<int>& w, int j, int k) {
    printf("minima k=%d:", k);
    for (int i = 0; i < (int)w.size(); i++) {
        if (j && i == j - 1) printf(" [%c", NOMBRE[w[i]]);
        else if (j && i == j) printf(" %c]", NOMBRE[w[i]]);
        else printf(" %c", NOMBRE[w[i]]);
    }
    printf("\n");
}

static void prueba(const std::vector<int>& w, int j) {
    int k = 0;
    for (int x : w) k += (x % 2 == 0);
    palabras[k]++;
    int c = clase(w, j);
    if (c == 0) muertas[k]++;
    if (c == 2) { minimas[k]++; imprime(w, j, k); }
}

struct Item { int tipo; std::vector<int> l; };            // 0 segmento, 1 corte, 2 pareja
static std::vector<Item> items;
static std::unordered_set<std::string> vistas;

static void recorre(size_t i) {
    if (i == items.size()) {
        std::vector<int> w;
        int j = 0;
        for (const Item& it : items) {
            if (it.tipo == 2) j = (int)w.size() + 1;
            w.insert(w.end(), it.l.begin(), it.l.end());
        }
        std::string s;
        for (int x : w) s.push_back((char)('0' + x));
        s.push_back((char)('A' + j));
        if (vistas.insert(s).second) prueba(w, j);
        return;
    }
    if (items[i].tipo == 0) {
        std::vector<int>& v = items[i].l;
        std::sort(v.begin(), v.end());
        do { recorre(i + 1); } while (std::next_permutation(v.begin(), v.end()));
    } else recorre(i + 1);
}

static int K_bruto, parte = 0, partes = 1;
static long cuenta = 0;
static void bruto(std::vector<int>& w, int usadas, int demas) {
    int n = 4 + K_bruto;
    if ((int)w.size() == n) {
        if ((cuenta++) % partes != parte) return;
        for (int j = 1; j <= n - 1; j++) {
            int x = w[j - 1], y = w[j];
            if (x > y) continue;                            // la pareja es un conjunto: un solo orden
            if ((x == 1 && y == 3) || (x == 5 && y == 7)) continue;
            prueba(w, j);
        }
        return;
    }
    for (int e = 0; e < 4; e++) if (!(usadas >> e & 1)) { w.push_back(2 * e + 1); bruto(w, usadas | 1 << e, demas); w.pop_back(); }
    if (demas < K_bruto) for (int r = 0; r < 5; r++) { w.push_back(2 * r); bruto(w, usadas, demas + 1); w.pop_back(); }
}

int main(int argc, char** argv) {
    if (argc >= 3 && !strcmp(argv[1], "bruto")) {
        K_bruto = atoi(argv[2]);
        if (argc >= 5) { parte = atoi(argv[3]); partes = atoi(argv[4]); }
        std::vector<int> w;
        bruto(w, 0, 0);
    } else if (argc >= 3 && !strcmp(argv[1], "lista")) {
        long estructuras = 0;
        for (int a = 2; a < argc; a++) {
            FILE* f = fopen(argv[a], "r");
            if (!f) { fprintf(stderr, "no abre %s\n", argv[a]); return 1; }
            char linea[512];
            while (fgets(linea, sizeof linea, f)) {
                items.clear();
                for (char* p = linea; *p; p++) {
                    if (*p == '[') { Item it; it.tipo = 0; for (p++; *p != ']'; p++) it.l.push_back(*p - '0'); items.push_back(it); }
                    else if (*p == 'c') { Item it; it.tipo = 1; it.l.push_back(p[1] - '0'); items.push_back(it); p++; }
                    else if (*p == 'Q') { Item it; it.tipo = 2; it.l.push_back(p[1] - '0'); it.l.push_back(p[2] - '0'); items.push_back(it); p += 2; }
                }
                estructuras++;
                recorre(0);
            }
            fclose(f);
        }
        printf("estructuras leidas %ld\n", estructuras);
    } else { fprintf(stderr, "uso: casos_por_estructura lista ARCHIVO... | bruto K [PARTE PARTES]\n"); return 1; }
    long tp = 0, tm = 0, tx = 0;
    for (auto& kv : palabras) {
        printf("k=%d: palabras %ld; sin continuacion %ld; casos minimos %ld\n", kv.first, kv.second, muertas[kv.first], minimas[kv.first]);
        tp += kv.second; tm += minimas[kv.first]; tx += muertas[kv.first];
    }
    printf("total: palabras %ld; sin continuacion %ld; casos minimos %ld\n", tp, tx, tm);
    return 0;
}
