// Control de VENTANA_APRETADA.md. Ningún humano revisó este programa.
//
// Recorre los casos finales del Teorema de los rasgos: ventana apretada con (K1) y (K2),
// una sola pareja Q en W_{c-2}, y k letras que no son especiales ni de Q.
// Usa la definición literal de servir y la misma búsqueda de control_dos_parejas_medio.py.
//
// Compilar: c++ -O2 -std=c++17 -o control_ventana_apretada control_ventana_apretada.cpp
// Uso:      ./control_ventana_apretada c k [mod res] [t] [s]
//   k = 0 o 1: toda disposición con m entre p y h y con Q antes de m. Pide: con rasgo => con cadena.
//              Con la letra t evalúa también las disposiciones sin rasgo. Pide: sin rasgo => sin continuación.
//   k = 2:     solo el rasgo F5 con sus dos letras marcadas iguales a las dos letras extra.
//   mod res:   reparte las ventanas entre procesos.
//   s:         apaga la memoria de ramas muertas. La memoria no cambia el resultado: ver Busca::rec.
//
// Una disposición es una lista de bloques. Un bloque es una máscara de bits. La letra z es el bit z.

#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <unordered_map>
#include <vector>

typedef uint32_t mask;

static inline int pc(mask x) { return __builtin_popcount(x); }

static bool memoria = true;      // la letra s en la línea de órdenes la apaga

// Orden de Gale: para todo umbral, x tiene a lo sumo tantas letras sobre el umbral como y.
static inline bool leq(mask x, mask y) {
    for (int t = 0; (x >> t) != 0; ++t)
        if (pc(x >> t) > pc(y >> t)) return false;
    return true;
}

// Búsqueda en profundidad de las disposiciones E de los bloques bl con D -> E.
// Cada prefijo propio de D pide un servidor entre los prefijos propios de E:
// (i) mismo tamaño y p <= v; (ii) un elemento más y v <= p + g.
struct Busca {
    int nv, nb, g;
    mask viejos[16];
    int tv[16];
    mask bl[16];
    int tam[16];
    int orden[16];
    unsigned char muerta[1 << 12];

    void prepara(const mask* D, int nD, const mask* bloques, int nbl, int letra_nueva) {
        g = letra_nueva;
        nv = 0;
        mask acc = 0;
        for (int i = 0; i + 1 < nD; ++i) {
            acc |= D[i];
            viejos[nv] = acc;
            tv[nv] = pc(acc);
            ++nv;
        }
        nb = nbl;
        for (int j = 0; j < nb; ++j) {
            bl[j] = bloques[j];
            tam[j] = pc(bl[j]);
        }
        std::memset(muerta, 0, (size_t)1 << nb);
    }

    // f recibe cada continuación. Si f devuelve true, la búsqueda termina.
    // Devuelve 0 si la rama no tiene continuación, 1 si tiene y f no cortó, 2 si f cortó.
    //
    // Memoria de ramas muertas. El estado de la búsqueda depende solo del conjunto de bloques puestos:
    // con v fijo, todo prefijo viejo de menos letras que v ya tiene servidor, y el del mismo tamaño
    // lo tiene si y solo si v lo sirve por (i). Entonces una rama sin continuación se marca por su conjunto.
    // La memoria no cambia las continuaciones halladas ni su orden.
    template <class F>
    int rec(mask acc, int s, int q, int puestos, unsigned usados, F& f) {
        if (puestos == nb) return q == nv ? (f(orden) ? 2 : 1) : 0;
        int mejor = 0;
        for (int j = 0; j < nb; ++j) {
            if (usados >> j & 1) continue;
            unsigned u2 = usados | (1u << j);
            if (memoria && muerta[u2]) continue;
            mask v = acc | bl[j];
            int s2 = s + tam[j];
            int q2 = q;
            bool bien = true;
            while (q2 < nv && tv[q2] < s2) {          // solo v, por (ii), puede servirlos todavía
                if (tv[q2] == s2 - 1 && leq(v, viejos[q2] | (1u << g))) ++q2;
                else { bien = false; break; }
            }
            if (!bien) continue;
            if (q2 < nv && tv[q2] == s2 && puestos + 1 < nb && leq(viejos[q2], v)) ++q2;
            orden[puestos] = j;
            int r = rec(v, s2, q2, puestos + 1, u2, f);
            if (r == 2) return 2;
            if (r == 0) muerta[u2] = 1;
            else mejor = 1;
        }
        return mejor;
    }
};

// ---------------------------------------------------------------- ventana

static int c, m, n;
static mask bl2[16], bl1[16], blE[16];
static int nb2, nb1, nbE;
static std::unordered_map<uint64_t, bool> memo;      // continuación B -> ¿viva?

static int arma(mask* bl, int letras, const int (*pares)[2], int np) {
    mask en = 0;
    int nb = 0;
    for (int i = 0; i < np; ++i) {
        bl[nb++] = (1u << pares[i][0]) | (1u << pares[i][1]);
        en |= bl[nb - 1];
    }
    for (int z = 0; z < letras; ++z)
        if (!(en >> z & 1)) bl[nb++] = 1u << z;
    return nb;
}

enum { BUENA = 0, FALLA = 1, SIN = 2 };

// BUENA: hay cadena C -> B -> E. FALLA: hay continuación y ninguna es viva. SIN: no hay continuación.
static int estado(const mask* C, int nC) {
    Busca b1;
    b1.prepara(C, nC, bl1, nb1, c - 2);
    bool hay = false;
    auto f = [&](const int* orden) -> bool {
        hay = true;
        uint64_t clave = 0;
        mask B[16];
        for (int i = 0; i < nb1; ++i) {
            clave = clave << 4 | (uint64_t)orden[i];
            B[i] = bl1[orden[i]];
        }
        auto it = memo.find(clave);
        if (it != memo.end()) return it->second;
        Busca b0;
        b0.prepara(B, nb1, blE, nbE, c - 1);
        auto cualquiera = [](const int*) { return true; };
        bool viva = b0.rec(0, 0, 0, 0, 0, cualquiera) == 2;
        memo.emplace(clave, viva);
        return viva;
    };
    bool buena = b1.rec(0, 0, 0, 0, 0, f) == 2;
    return buena ? BUENA : (hay ? FALLA : SIN);
}

// ---------------------------------------------------------------- rasgos del lado alfa

// pos[z]: número de bloque de la letra z en C. posQ: bloque de la pareja Q. ep = e', e: las letras de {p,h}.
// Bits del resultado: 1 = F1, 2 = F2, 4 = F3, 8 = F4, 16 = F5.
static int rasgos(const int* pos, int posQ, int ep, int e) {
    int r = 0;
    if (posQ <= pos[ep]) r |= 1;                                   // F1: e' en Q, o Q antes de e'
    bool f2 = false, f3 = false, f4 = false;
    int primera_w = 99, ultima_z = -1;                             // para F5
    for (int z = 0; z < m; ++z) {
        if (z == ep || z == e) continue;
        if (pos[ep] < posQ && pos[z] >= posQ && z > ep) f2 = true; // F2: z es la letra omega
        if (pos[ep] < pos[z] && pos[z] < posQ && z < e) f3 = true; // F3
        if (pos[z] < pos[ep]) {
            if (ep < e && ep < z && z < e) f4 = true;              // F4
            if (e < ep) {
                if (e < z && z < ep) primera_w = std::min(primera_w, pos[z]);
                if (z < e) ultima_z = std::max(ultima_z, pos[z]);
            }
        }
    }
    if (f2) r |= 2;
    if (f3) r |= 4;
    if (f4) r |= 8;
    if (primera_w < ultima_z) r |= 16;                             // F5: w antes de z, las dos antes de e'
    return r;
}

// ---------------------------------------------------------------- recorrido

static long long cuenta[32][3];
static long long errores = 0, ventanas = 0, vistas = 0;
static bool todo = false;

static int bloque_de[16];        // bloque (índice en bl2) de cada letra
static mask antes_de[16];        // bloques que deben ir antes del bloque j
static int perm[16];
static bool puesto[16];

static void muestra(const char* que, const mask* C, int nC, int r, int est) {
    std::printf("   %s c=%d rasgos=%d estado=%d C:", que, c, r, est);
    for (int i = 0; i < nC; ++i) {
        std::printf(" ");
        if (pc(C[i]) == 2) std::printf("[");
        bool primero = true;
        for (int z = 0; z < 16; ++z)
            if (C[i] >> z & 1) { std::printf(primero ? "%d" : " %d", z); primero = false; }
        if (pc(C[i]) == 2) std::printf("]");
    }
    std::printf("\n");
}

static int g_ep, g_e, g_k, g_w, g_z;

static void hoja() {
    mask C[16];
    int pos[16];
    for (int i = 0; i < nb2; ++i) {
        C[i] = bl2[perm[i]];
        for (int z = 0; z < 16; ++z)
            if (C[i] >> z & 1) pos[z] = i;
    }
    int posQ = -1;
    for (int i = 0; i < nb2; ++i)
        if (pc(C[i]) == 2) posQ = i;
    int r = rasgos(pos, posQ, g_ep, g_e);
    if (g_k == 2) {
        // Solo F5 con las dos letras marcadas: w antes de z antes de e'. Las restricciones ya lo dan.
        if (!(r & 16)) { ++errores; muestra("ERROR: falta F5", C, nb2, r, -1); return; }
        int est = estado(C, nb2);
        ++vistas; ++cuenta[16][est];
        if (est != BUENA) { ++errores; if (errores <= 20) muestra("ERROR", C, nb2, r, est); }
        return;
    }
    if (r == 0 && !todo) { ++cuenta[0][SIN + 0 * 0]; return; }   // sin rasgo y sin evaluar: se cuenta aparte
    int est = estado(C, nb2);
    ++vistas; ++cuenta[r][est];
    if (r != 0 && est != BUENA) { ++errores; if (errores <= 20) muestra("ERROR: rasgo sin cadena", C, nb2, r, est); }
    if (r == 0 && est != SIN) { ++errores; if (errores <= 20) muestra("ERROR: sin rasgo y con continuación", C, nb2, r, est); }
}

static void recorre(int puestos, mask hechos) {
    if (puestos == nb2) { hoja(); return; }
    for (int j = 0; j < nb2; ++j) {
        if (puesto[j] || (antes_de[j] & ~hechos)) continue;
        puesto[j] = true;
        perm[puestos] = j;
        recorre(puestos + 1, hechos | (1u << j));
        puesto[j] = false;
    }
}

static void antes(int letra_a, int letra_b) {      // el bloque de a va antes que el bloque de b
    if (bloque_de[letra_a] != bloque_de[letra_b]) antes_de[bloque_de[letra_b]] |= 1u << bloque_de[letra_a];
}

int main(int argc, char** argv) {
    if (argc < 3) { std::fprintf(stderr, "uso: %s c k [mod res] [t]\n", argv[0]); return 2; }
    c = std::atoi(argv[1]);
    int k = std::atoi(argv[2]);
    int mod = 1, res = 0;
    for (int i = 3; i < argc; ++i) {
        if (argv[i][0] == 't') todo = true;
        else if (argv[i][0] == 's') memoria = false;
        else if (i + 1 < argc) { mod = std::atoi(argv[i]); res = std::atoi(argv[i + 1]); ++i; }
    }
    m = c - 3; n = c - 2; g_k = k;
    std::printf("Ventana apretada, una pareja Q abajo, %d letras extra. c=%d, reparto %d de %d%s%s.\n",
                k, c, res, mod, todo ? ", con las disposiciones sin rasgo" : "", memoria ? "" : ", sin memoria de ramas");
    long long numero = -1, sin_evaluar = 0;
    for (int u = 0; u < m; ++u) for (int v = u + 1; v < m; ++v) for (int x = v + 1; x < m; ++x) for (int y = x + 1; y < m; ++y)
    for (int p = 0; p < m; ++p) for (int h = p + 1; h < m; ++h) {
        if (h <= y) continue;                                       // (K2): la pareja {p,h} tiene una letra más pesada que y
        for (int a = 0; a < m; ++a) for (int b = a + 1; b < m; ++b) {
            mask cubre = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << a) | (1u << b);
            int extra[4], ne = 0;
            for (int z = 0; z < m && ne < 4; ++z)
                if (!(cubre >> z & 1)) extra[ne++] = z;
            if (ne != k) continue;
            if ((a == p && b == h)) continue;                       // p y h en un mismo bloque: m no queda entre ellas
            ++numero;
            if (numero % mod != res) continue;
            ++ventanas;
            int W2[1][2] = {{a, b}};
            int W1[2][2] = {{p, h}, {m, n}};
            int W0[2][2] = {{u, v}, {x, y}};
            nb2 = arma(bl2, c - 2, W2, 1);
            nb1 = arma(bl1, c - 1, W1, 2);
            nbE = arma(blE, c, W0, 2);
            memo.clear();
            for (int j = 0; j < nb2; ++j)
                for (int z = 0; z < 16; ++z)
                    if (bl2[j] >> z & 1) bloque_de[z] = j;
            for (int lado = 0; lado < 2; ++lado) {
                g_ep = lado == 0 ? p : h;
                g_e = lado == 0 ? h : p;
                if (bloque_de[g_e] == bloque_de[a]) {
                    // e en Q: Q va antes de m y e va después de m. No hay disposiciones.
                    continue;
                }
                if (k < 2) {
                    std::memset(antes_de, 0, sizeof antes_de);
                    std::memset(puesto, 0, sizeof puesto);
                    antes(g_ep, m); antes(m, g_e); antes(a, m);     // e' antes de m, m antes de e, Q antes de m
                    recorre(0, 0);
                } else {
                    if (!(g_e < g_ep)) continue;                    // F5 pide e < e'
                    for (int cual = 0; cual < 2; ++cual) {
                        g_w = extra[cual]; g_z = extra[1 - cual];
                        if (!(g_e < g_w && g_w < g_ep && g_z < g_e)) continue;
                        std::memset(antes_de, 0, sizeof antes_de);
                        std::memset(puesto, 0, sizeof puesto);
                        antes(g_w, g_z); antes(g_z, g_ep); antes(g_ep, a); antes(a, m); antes(m, g_e);
                        recorre(0, 0);
                    }
                }
            }
        }
    }
    sin_evaluar = todo ? 0 : cuenta[0][SIN];
    std::printf("  ventanas: %lld; disposiciones evaluadas: %lld; sin rasgo y sin evaluar: %lld\n", ventanas, vistas, sin_evaluar);
    static const char* nombre[3] = {"con cadena", "falla de dos pasos", "sin continuación"};
    for (int r = 0; r < 32; ++r)
        for (int est = 0; est < 3; ++est) {
            if (!cuenta[r][est] || (r == 0 && !todo)) continue;
            std::printf("    rasgos");
            if (r == 0) std::printf(" ninguno");
            for (int i = 0; i < 5; ++i)
                if (r >> i & 1) std::printf(" F%d", i + 1);
            std::printf(": %s %lld\n", nombre[est], cuenta[r][est]);
        }
    std::printf("  Errores: %lld\n%s\n", errores, errores == 0 ? "TODO BIEN" : "HAY ERRORES");
    return errores ? 1 : 0;
}
