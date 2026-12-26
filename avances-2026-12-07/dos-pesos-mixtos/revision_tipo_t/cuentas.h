// cuentas.h -- el Lema de cuentas de TIPO_T.md, seccion 3, como enunciado abstracto.
// Escrito desde el texto de la nota. Letras = enteros distintos dentro de cada lista.
//
// Datos:
//  - C y B son listas de bloques (una letra o una pareja).
//  - C tiene una pareja Q en los lugares j y j+1, con j >= 2.
//  - B tiene un prefijo Y de j-1 letras. B no tiene prefijo de j letras.
//  - {e',e} es un bloque pareja de B. Todo otro bloque de B dentro de Y es suelto.
//  - e' es suelta en C, anterior a Q. Todo bloque de C anterior a e' es suelto. e no esta en C_{j-1}.
//  - T es un umbral mayor que e y que e'.
//  - Servir hasta T: para cada tamano de prefijo s de C, 1 <= s <= j-1, vale (i) o (ii).
// Aca solo importan las j-1 primeras letras de C y de B.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>

struct DatosCuentas {
    int n;            // n = j-1: letras de C_{j-1} y de Y
    int Cl[16];       // letras de C en los lugares 1..n (indice 0..n-1)
    bool Cini[16];    // Cini[i]: el lugar i+1 es la primera letra de una pareja de C dentro de C_{j-1}
    int Bl[16];       // letras de B en los lugares 1..n
    bool Bini[16];    // Bini[i]: el lugar i+1 es la primera letra de una pareja de B dentro de Y
    int e1, e;        // e' y e
    int T;
    bool Bj;          // variante: B tiene ademas un prefijo de j letras (se usa solo al quitar la hipotesis)
    int Bextra;       // letra del lugar j de B en esa variante
};

static inline int Nt(const int* l, int cnt, int t) { int r = 0; for (int i = 0; i < cnt; i++) if (l[i] >= t) r++; return r; }

// Tamano de prefijo: s es tamano de prefijo si ningun bloque pareja queda partido entre s y s+1.
static inline bool esPrefC(const DatosCuentas& d, int s) { if (s == 0 || s == d.n) return true; return !d.Cini[s - 1]; }
static inline bool esPrefB(const DatosCuentas& d, int s) { if (s == 0 || s == d.n) return true; return !d.Bini[s - 1]; }

// Servir hasta T, literal. permitirIIenJ: variante sin "s <= j-2".
static bool sirveHastaT(const DatosCuentas& d, bool permitirIIenJ = false) {
    int n = d.n;
    // umbrales que importan: las letras presentes que son <= T, y T mismo, y menos infinito
    int ths[40]; int nt = 0;
    for (int i = 0; i < n; i++) { if (d.Cl[i] <= d.T) ths[nt++] = d.Cl[i]; if (d.Bl[i] <= d.T) ths[nt++] = d.Bl[i]; }
    if (d.Bj && d.Bextra <= d.T) ths[nt++] = d.Bextra;
    ths[nt++] = d.T;
    for (int s = 1; s <= n; s++) {
        if (!esPrefC(d, s)) continue;
        bool ok = false;
        if (esPrefB(d, s)) {                      // (i)
            bool v = true;
            for (int k = 0; k < nt && v; k++) if (Nt(d.Cl, s, ths[k]) > Nt(d.Bl, s, ths[k])) v = false;
            if (v) ok = true;
        }
        if (!ok && s <= n - 1 && esPrefB(d, s + 1)) {   // (ii), con s <= j-2
            bool v = true;
            for (int k = 0; k < nt && v; k++) if (Nt(d.Bl, s + 1, ths[k]) > Nt(d.Cl, s, ths[k]) + 1) v = false;
            if (v) ok = true;
        }
        if (!ok && s == n && permitirIIenJ && d.Bj) {   // variante: (ii) con s = j-1
            bool v = true;
            for (int k = 0; k < nt && v; k++) {
                int nb = Nt(d.Bl, n, ths[k]) + (d.Bextra >= ths[k] ? 1 : 0);
                if (nb > Nt(d.Cl, n, ths[k]) + 1) v = false;
            }
            if (v) ok = true;
        }
        if (!ok) return false;
    }
    return true;
}

// Salidas (A)..(E): bits 1,2,4,8,16.
static int salidasCuentas(const DatosCuentas& d) {
    int n = d.n, res = 0;
    int I = -1;                                   // indice de e' en C (0..n-1)
    for (int i = 0; i < n; i++) if (d.Cl[i] == d.e1) I = i;
    if (I < 0) return -1;
    auto enC = [&](int l) { for (int i = 0; i < n; i++) if (d.Cl[i] == l) return true; return false; };
    // (A) Y tiene una letra w fuera de C_{j-1}, con w != e y w > e'.
    for (int i = 0; i < n; i++) { int w = d.Bl[i]; if (!enC(w) && w != d.e && w > d.e1) res |= 1; }
    // (B) C tiene una letra z entre e' y Q, con z < e.
    for (int i = I + 1; i < n; i++) if (d.Cl[i] < d.e) res |= 2;
    // (C) e' < e y C tiene una letra z anterior a e', con e' < z < e.
    if (d.e1 < d.e) for (int i = 0; i < I; i++) if (d.Cl[i] > d.e1 && d.Cl[i] < d.e) res |= 4;
    // (D) e < e' y C tiene w y z anteriores a e', w anterior a z, e < w < e', z < e.
    //     "anterior" compara bloques: con parejas antes de e' (solo en variantes) dos letras de una pareja no cuentan.
    if (d.e < d.e1) for (int a = 0; a < I; a++) for (int b = a + 1; b < I; b++) {
        if (b == a + 1 && d.Cini[a]) continue;    // misma pareja
        if (d.Cl[a] > d.e && d.Cl[a] < d.e1 && d.Cl[b] < d.e) res |= 8;
    }
    // (E) C tiene una pareja Q' entre e' y Q, y una letra w' de C_{j-1}, en Q' o posterior, con w' > e' y w' != e.
    for (int i = I + 1; i + 1 < n; i++) if (d.Cini[i]) {
        for (int k = i; k < n; k++) if (d.Cl[k] > d.e1 && d.Cl[k] != d.e) res |= 16;
    }
    return res;
}
