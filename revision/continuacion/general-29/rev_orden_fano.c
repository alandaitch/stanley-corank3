/* Revisión de la sección 5.1: orden global de actividad en Fano con pesos.
 * Para cada orden de los 7 puntos (copias contiguas) arma los monomios del Lema 5.1
 * y prueba si forman un ideal de orden puro.
 * Uso: rev_orden_fano a0 a1 a2 a3 a4 a5 a6
 * Compilar: cc -O2 -o rev_orden_fano rev_orden_fano.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int LIN[7][3] = {{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,3,6},{2,4,5}};
static int linea_de[7][7];  /* recta por dos puntos distintos */
static int en_linea[7][7];  /* en_linea[L][p] */
static int a[7], n;
static int w[128], ini[128];
static int cnt[7][130];
#define D 72
static unsigned char G[D][D][D];

static int colineales(int p, int q, int r) {
    if (p == q || q == r || p == r) return 1;
    return en_linea[linea_de[p][q]][r];
}

static int probar(const int *ord) {
    int pos = 0;
    for (int b = 0; b < 7; b++) {
        int s = pos;
        for (int c = 0; c < a[ord[b]]; c++) { w[pos] = ord[b]; ini[pos] = s; pos++; }
    }
    for (int L = 0; L < 7; L++) {
        cnt[L][0] = 0;
        for (int e = 0; e < n; e++) cnt[L][e + 1] = cnt[L][e] + en_linea[L][w[e]];
    }
    memset(G, 0, sizeof G);
    int d = n - 3, total = 0;
    for (int k = 0; k < n; k++)
        for (int j = 0; j < k; j++) {
            if (w[j] == w[k]) continue;
            int z = n - 1 - k;
            int lo = j + 1 > ini[k] ? j + 1 : ini[k];
            int y = (k - j - 1) - (k - lo);
            int L = linea_de[w[j]][w[k]];
            for (int i = 0; i < j; i++) {
                if (colineales(w[i], w[j], w[k])) continue;
                int x = (j - i - 1) - (cnt[L][j] - cnt[L][i + 1]);
                if (G[x][y][z]) return -1; /* repetido: contradice el Lema 5.1 */
                G[x][y][z] = 1;
                total++;
            }
        }
    /* clausura y pureza */
    for (int x = 0; x < D; x++) for (int y = 0; x + y < D; y++) for (int z = 0; x + y + z <= d; z++) {
        if (!G[x][y][z]) continue;
        if (x && !G[x-1][y][z]) return 0;
        if (y && !G[x][y-1][z]) return 0;
        if (z && !G[x][y][z-1]) return 0;
        if (x + y + z < d && !G[x+1][y][z] && !G[x][y+1][z] && !G[x][y][z+1]) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 8) return 1;
    n = 0;
    for (int i = 0; i < 7; i++) { a[i] = atoi(argv[i + 1]); n += a[i]; }
    for (int L = 0; L < 7; L++) for (int t = 0; t < 3; t++) en_linea[L][LIN[L][t]] = 1;
    for (int p = 0; p < 7; p++) for (int q = 0; q < 7; q++) if (p != q)
        for (int L = 0; L < 7; L++) if (en_linea[L][p] && en_linea[L][q]) linea_de[p][q] = L;
    int ord[7] = {0,1,2,3,4,5,6};
    long buenos = 0, total = 0, repetidos = 0;
    /* permutaciones por el algoritmo de Heap */
    int c[7] = {0};
    int r = probar(ord); total++; if (r == 1) buenos++; if (r < 0) repetidos++;
    int i = 0;
    while (i < 7) {
        if (c[i] < i) {
            int t;
            if (i % 2 == 0) { t = ord[0]; ord[0] = ord[i]; ord[i] = t; }
            else { t = ord[c[i]]; ord[c[i]] = ord[i]; ord[i] = t; }
            r = probar(ord); total++; if (r == 1) buenos++; if (r < 0) repetidos++;
            c[i]++; i = 0;
        } else { c[i] = 0; i++; }
    }
    printf("pesos");
    for (int k = 0; k < 7; k++) printf(" %d", a[k]);
    printf(": ordenes %ld, validos %ld, repetidos %ld\n", total, buenos, repetidos);
    return 0;
}
