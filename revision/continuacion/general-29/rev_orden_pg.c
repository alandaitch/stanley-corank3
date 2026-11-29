/* Revisión de la sección 5.1: orden global de actividad, pesos uno, búsqueda con poda por prefijos.
 * La capa S_k (bases cuyo mayor índice es k, z = n-1-k) depende sólo del prefijo w[0..k].
 * Poda: S_k cerrada hacia abajo en el plano, S_{k-1} contenida en S_k, y todo elemento de S_k
 * de grado < d tiene un elemento encima en S_k o en S_{k-1}. Al llegar a k = n-1 el ideal es puro.
 * Uso: rev_orden_pg fano | pg3 [fijos]   (fijos = cantidad de primeros puntos fijados: 0, 1 o 2)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int m, nl;
static int enL[40][40];      /* enL[L][p] */
static int lin[40][40];      /* recta por p,q */
static int w[40], usado[40];
static unsigned char S[40][40][40]; /* S[k][x][y] */
static long nodos = 0, completos = 0;
static int d;

static int col(int p, int q, int r) { return enL[lin[p][q]][r]; }

static int capa(int k) {
    memset(S[k], 0, sizeof S[k]);
    for (int j = 1; j < k; j++) {
        int y = k - j - 1;
        int L = lin[w[j]][w[k]];
        for (int i = 0; i < j; i++) {
            if (col(w[i], w[j], w[k])) continue;
            int x = 0;
            for (int e = i + 1; e < j; e++) if (!enL[L][w[e]]) x++;
            S[k][x][y] = 1;
        }
    }
    int z = m - 1 - k;
    for (int x = 0; x < 40; x++) for (int y = 0; y < 40; y++) {
        if (!S[k][x][y]) continue;
        if (x && !S[k][x-1][y]) return 0;
        if (y && !S[k][x][y-1]) return 0;
        if (x + y + z < d && !S[k][x+1][y] && !S[k][x][y+1] && !(k > 0 && S[k-1][x][y])) return 0;
    }
    if (k > 0)
        for (int x = 0; x < 40; x++) for (int y = 0; y < 40; y++)
            if (S[k-1][x][y] && !S[k][x][y]) return 0;
    return 1;
}

static void dfs(int k) {
    nodos++;
    if (k == m) { completos++; return; }
    for (int p = 0; p < m; p++) {
        if (usado[p]) continue;
        w[k] = p; usado[p] = 1;
        if (capa(k)) dfs(k + 1);
        usado[p] = 0;
    }
}

int main(int argc, char **argv) {
    int fijos = argc > 2 ? atoi(argv[2]) : 0;
    if (!strcmp(argv[1], "fano")) {
        int F[7][3] = {{0,1,2},{0,3,4},{0,5,6},{1,3,5},{1,4,6},{2,3,6},{2,4,5}};
        m = 7; nl = 7;
        for (int L = 0; L < 7; L++) for (int t = 0; t < 3; t++) enL[L][F[L][t]] = 1;
    } else {
        int P[13][3], c = 0;
        for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) for (int e = 0; e < 3; e++) {
            int v[3] = {a, b, e};
            if (!a && !b && !e) continue;
            int f = a ? a : (b ? b : e);
            if (f != 1) continue; /* normalizado: primera no nula = 1 */
            P[c][0] = a; P[c][1] = b; P[c][2] = e; c++;
            (void)v;
        }
        m = 13; nl = 0;
        /* rectas: vectores normales normalizados, mismo conjunto que los puntos (dualidad) */
        for (int L = 0; L < 13; L++) {
            for (int p = 0; p < 13; p++)
                enL[L][p] = ((P[L][0]*P[p][0] + P[L][1]*P[p][1] + P[L][2]*P[p][2]) % 3) == 0;
        }
        nl = 13;
    }
    for (int p = 0; p < m; p++) for (int q = 0; q < m; q++) if (p != q)
        for (int L = 0; L < nl; L++) if (enL[L][p] && enL[L][q]) lin[p][q] = L;
    d = m - 3;
    for (int k = 0; k < fijos; k++) { w[k] = k; usado[k] = 1; if (!capa(k)) { printf("prefijo invalido\n"); return 0; } }
    dfs(fijos);
    printf("%s fijos=%d: nodos %ld, ordenes validos %ld\n", argv[1], fijos, nodos, completos);
    return 0;
}
