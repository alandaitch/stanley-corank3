// Control de TIPO_T.md. Ningún humano revisó este programa.
//
// Recorre los casos finales del Teorema de los rasgos del tipo T: ventana de tipo T con (K1) y (K2),
// con r suelta en W_{c-2}, una sola pareja Q en W_{c-2}, y k letras que no son especiales ni de Q.
// r es la letra especial más pesada. W_{c-1} tiene las parejas {p,h} y {r,n}. Con r = c-3 la ventana es apretada.
// Usa la definición literal de servir y la misma búsqueda de control_dos_parejas_medio.py.
//
// Compilar: c++ -O2 -std=c++17 -o control_tipo_t control_tipo_t.cpp
// Uso:      ./control_tipo_t c k [mod res] [t] [a] [n] [s]
//   sin t:   recorre cada rasgo del lado alfa cuyas marcas cubren las k letras extra. Pide: con cadena.
//   con t:   evalúa toda disposición con las letras >= r entre p y h.
//            Pide: rasgo de un lado o del otro <=> con cadena; sin rasgo => sin continuación.
//   a:       solo ventanas apretadas (r = c-3).   n: solo ventanas no apretadas (r < c-3).
//   mod res: reparte las ventanas entre procesos.
//   s:       apaga la memoria de ramas muertas. La memoria no cambia el resultado: ver Busca::rec.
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

static int c, n, r_, nlet;      // r_: la letra especial más pesada. nlet = c-2: letras de C.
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
// Pide: toda letra >= r está entre e' y e.
// La pareja es apta si va antes de r (normal), o si va después de r y hay una letra más pesada que r
// en la pareja o después (salto).
// Bits del resultado: 1 = F1, 2 = F2, 4 = F3, 8 = F4, 16 = F5, 32 = la pareja es apta por salto.
static int rasgos(const int* pos, int posQ, int ep, int e) {
    bool normal = posQ < pos[r_];
    bool salto = false;
    if (!normal)
        for (int z = r_ + 1; z < nlet; ++z)
            if (pos[z] >= posQ) salto = true;
    if (!normal && !salto) return 0;
    int res = 0;
    if (normal && posQ <= pos[ep]) res |= 1;                        // F1: e' en Q, o Q antes de e'
    int omegas = 0;
    bool f3 = false, f4 = false;
    int primera_w = 99, ultima_z = -1;                              // para F5
    for (int z = 0; z < nlet; ++z) {
        if (z == ep || z == e || z == r_) continue;
        if (pos[ep] < posQ && pos[z] >= posQ && z > ep) ++omegas;   // F2: letras omega
        if (pos[ep] < pos[z] && pos[z] < posQ && z < e) f3 = true;  // F3
        if (pos[z] < pos[ep]) {
            if (ep < e && ep < z && z < e) f4 = true;               // F4
            if (e < ep) {
                if (e < z && z < ep) primera_w = std::min(primera_w, pos[z]);
                if (z < e) ultima_z = std::max(ultima_z, pos[z]);
            }
        }
    }
    if (omegas >= (salto ? 2 : 1)) res |= 2;                        // con salto: dos letras, y una es más pesada que r
    if (f3) res |= 4;
    if (f4) res |= 8;
    if (primera_w < ultima_z) res |= 16;                            // F5: w antes de z, las dos antes de e'
    if (res == 0) return 0;
    return res | (salto ? 32 : 0);
}

// ---------------------------------------------------------------- recorrido

static long long cuenta[64][3], cuenta_t[4][3];
static long long errores = 0, ventanas = 0, vistas = 0, repetidas = 0;
static bool todo = false;

static int bloque_de[16];        // bloque (índice en bl2) de cada letra
static mask antes_de[16];        // bloques que deben ir antes del bloque j
static int perm[16];
static bool puesto[16];
static bool imposible;
static std::unordered_map<uint64_t, signed char> estado_de;      // disposición -> estado, por ventana

static void muestra(const char* que, const mask* C, int nC, int rr, int est) {
    std::printf("   %s c=%d r=%d rasgos=%d estado=%d C:", que, c, r_, rr, est);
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

static int g_ep, g_e, g_bit, g_salto;

static int estado_con_memoria(const mask* C) {
    uint64_t clave = 0;
    for (int i = 0; i < nb2; ++i) clave = clave << 4 | (uint64_t)perm[i];
    auto it = estado_de.find(clave);
    if (it != estado_de.end()) { ++repetidas; return it->second; }
    int est = estado(C, nb2);
    estado_de.emplace(clave, (signed char)est);
    ++vistas;
    return est;
}

static void hoja() {
    mask C[16];
    int pos[16], pos2[16];
    int posQ = -1;
    for (int i = 0; i < nb2; ++i) {
        C[i] = bl2[perm[i]];
        if (pc(C[i]) == 2) posQ = i;
        for (int z = 0; z < 16; ++z)
            if (C[i] >> z & 1) { pos[z] = i; pos2[z] = nb2 - 1 - i; }
    }
    int ra = rasgos(pos, posQ, g_ep, g_e);
    if (todo) {
        int rb = rasgos(pos2, nb2 - 1 - posQ, g_e, g_ep);          // lado beta: la disposición invertida
        int est = estado(C, nb2);
        ++vistas;
        int cual = (ra ? 1 : 0) | (rb ? 2 : 0);
        ++cuenta_t[cual][est];
        if (cual != 0 && est != BUENA) { ++errores; if (errores <= 20) muestra("ERROR: rasgo sin cadena", C, nb2, ra | rb << 8, est); }
        if (cual == 0 && est != SIN) { ++errores; if (errores <= 20) muestra("ERROR: sin rasgo y con continuación", C, nb2, 0, est); }
        return;
    }
    if (!(ra & g_bit) || ((ra & 32) != 0) != (g_salto != 0)) {
        ++errores;
        if (errores <= 20) muestra("ERROR: falta el rasgo pedido", C, nb2, ra, -1);
        return;
    }
    bool nueva = true;
    {
        uint64_t clave = 0;
        for (int i = 0; i < nb2; ++i) clave = clave << 4 | (uint64_t)perm[i];
        nueva = estado_de.find(clave) == estado_de.end();
    }
    int est = estado_con_memoria(C);
    ++cuenta[g_bit | (g_salto ? 32 : 0)][est];
    if (est != BUENA && nueva) { ++errores; if (errores <= 20) muestra("ERROR: rasgo sin cadena", C, nb2, ra, est); }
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

// El bloque de la letra a va antes que el bloque de la letra b. Si es el mismo bloque, no hay disposiciones.
static void antes(int letra_a, int letra_b) {
    if (bloque_de[letra_a] == bloque_de[letra_b]) imposible = true;
    else antes_de[bloque_de[letra_b]] |= 1u << bloque_de[letra_a];
}

static mask g_Q, g_extras;
static int g_a;
static mask base_antes[16];
static bool base_imposible;

// Recorre las disposiciones de un rasgo con sus marcas. Las marcas deben cubrir las letras extra.
static void con_marcas(mask marcas) {
    if (g_extras & ~marcas) { imposible = false; std::memcpy(antes_de, base_antes, sizeof antes_de); return; }
    if (!imposible) {
        std::memset(puesto, 0, sizeof puesto);
        recorre(0, 0);
    }
    imposible = base_imposible;
    std::memcpy(antes_de, base_antes, sizeof antes_de);
}

int main(int argc, char** argv) {
    if (argc < 3) { std::fprintf(stderr, "uso: %s c k [mod res] [t] [a] [n] [s]\n", argv[0]); return 2; }
    c = std::atoi(argv[1]);
    int k = std::atoi(argv[2]);
    int mod = 1, res = 0;
    bool solo_apretadas = false, solo_no_apretadas = false;
    for (int i = 3; i < argc; ++i) {
        if (argv[i][0] == 't') todo = true;
        else if (argv[i][0] == 's') memoria = false;
        else if (argv[i][0] == 'a') solo_apretadas = true;
        else if (argv[i][0] == 'n') solo_no_apretadas = true;
        else if (i + 1 < argc) { mod = std::atoi(argv[i]); res = std::atoi(argv[i + 1]); ++i; }
    }
    n = c - 2; nlet = c - 2;
    std::printf("Tipo T, una pareja Q abajo, %d letras extra. c=%d, reparto %d de %d%s%s%s%s.\n", k, c, res, mod,
                todo ? ", toda disposición" : ", rasgos del lado alfa con marcas",
                solo_apretadas ? ", solo apretadas" : "", solo_no_apretadas ? ", solo no apretadas" : "",
                memoria ? "" : ", sin memoria de ramas");
    long long numero = -1;
    for (r_ = 0; r_ < nlet; ++r_) {
        if (solo_apretadas && r_ != c - 3) continue;
        if (solo_no_apretadas && r_ == c - 3) continue;
        for (int u = 0; u < r_; ++u) for (int v = u + 1; v < r_; ++v) for (int x = v + 1; x < r_; ++x) for (int y = x + 1; y < r_; ++y)
        for (int p = 0; p < r_; ++p) for (int h = p + 1; h < r_; ++h) {
            if (h <= y) continue;                                   // (K2): la pareja {p,h} tiene una letra más pesada que y
            for (int a = 0; a < nlet; ++a) for (int b = a + 1; b < nlet; ++b) {
                if (a == r_ || b == r_) continue;                   // r es suelta en W_{c-2}
                if (a == p && b == h) continue;                     // p y h en un mismo bloque: r no queda entre ellas
                mask cubre = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << r_) | (1u << a) | (1u << b);
                g_extras = ((1u << nlet) - 1) & ~cubre;
                if (pc(g_extras) != k) continue;
                ++numero;
                if (numero % mod != res) continue;
                ++ventanas;
                int W2[1][2] = {{a, b}};
                int W1[2][2] = {{p, h}, {r_, n}};
                int W0[2][2] = {{u, v}, {x, y}};
                nb2 = arma(bl2, c - 2, W2, 1);
                nb1 = arma(bl1, c - 1, W1, 2);
                nbE = arma(blE, c, W0, 2);
                memo.clear();
                estado_de.clear();
                g_Q = (1u << a) | (1u << b);
                g_a = a;
                for (int j = 0; j < nb2; ++j)
                    for (int z = 0; z < 16; ++z)
                        if (bl2[j] >> z & 1) bloque_de[z] = j;
                for (int lado = 0; lado < 2; ++lado) {
                    int ep = lado == 0 ? p : h, e = lado == 0 ? h : p;
                    g_ep = ep; g_e = e;
                    // Régimen: toda letra >= r va entre e' y e.
                    std::memset(antes_de, 0, sizeof antes_de);
                    imposible = false;
                    for (int z = r_; z < nlet; ++z) { antes(ep, z); antes(z, e); }
                    if (imposible) continue;
                    if (todo) {
                        std::memset(puesto, 0, sizeof puesto);
                        recorre(0, 0);
                        continue;
                    }
                    mask regimen[16];
                    std::memcpy(regimen, antes_de, sizeof regimen);
                    for (g_salto = 0; g_salto < 2; ++g_salto)
                    for (int z1 = g_salto ? r_ + 1 : -1; z1 < (g_salto ? nlet : 0); ++z1) {
                        std::memcpy(antes_de, regimen, sizeof antes_de);
                        imposible = false;
                        mask m1 = 0;
                        if (!g_salto) antes(a, r_);                  // normal: Q antes de r
                        else {
                            antes(r_, a);                            // salto: Q después de r
                            if (!(g_Q >> z1 & 1)) antes(a, z1);      // y z1 en Q o después de Q
                            m1 = 1u << z1;
                        }
                        if (imposible) continue;
                        std::memcpy(base_antes, antes_de, sizeof base_antes);
                        base_imposible = false;
                        // F1: solo normal. Q es el bloque de e' o va antes.
                        if (!g_salto) {
                            g_bit = 1;
                            if (!(g_Q >> ep & 1)) antes(a, ep);
                            con_marcas(0);
                        }
                        // F2: Q después de e'. Una letra omega en Q o después de Q, con omega > e', distinta de r y de e.
                        // Con salto: otra letra además de z1.
                        g_bit = 2;
                        for (int w = 0; w < nlet; ++w) {
                            if (w == ep || w == e || w == r_ || w == z1 || !(w > ep)) continue;
                            antes(ep, a);
                            if (!(g_Q >> w & 1)) antes(a, w);
                            con_marcas(m1 | 1u << w);
                        }
                        // F3: una letra z entre e' y Q, con z < e.
                        g_bit = 4;
                        for (int z = 0; z < nlet; ++z) {
                            if (z == ep || z == e || z == r_ || !(z < e)) continue;
                            antes(ep, z); antes(z, a);
                            con_marcas(m1 | 1u << z);
                        }
                        // F4: e' < e. Una letra z antes de e', con e' < z < e.
                        g_bit = 8;
                        if (ep < e)
                            for (int z = ep + 1; z < e; ++z) {
                                antes(z, ep);
                                con_marcas(m1 | 1u << z);
                            }
                        // F5: e < e'. Letras w y z antes de e', con w antes de z, e < w < e' y z < e.
                        g_bit = 16;
                        if (e < ep)
                            for (int w = e + 1; w < ep; ++w)
                                for (int z = 0; z < e; ++z) {
                                    antes(w, z); antes(z, ep);
                                    con_marcas(m1 | 1u << w | 1u << z);
                                }
                    }
                }
            }
        }
    }
    static const char* nombre[3] = {"con cadena", "falla de dos pasos", "sin continuación"};
    if (todo) {
        std::printf("  ventanas: %lld; disposiciones evaluadas: %lld\n", ventanas, vistas);
        static const char* cual[4] = {"sin rasgo", "rasgo del lado alfa", "rasgo del lado beta", "rasgo de los dos lados"};
        for (int i = 0; i < 4; ++i)
            for (int est = 0; est < 3; ++est)
                if (cuenta_t[i][est]) std::printf("    %s: %s %lld\n", cual[i], nombre[est], cuenta_t[i][est]);
    } else {
        std::printf("  ventanas: %lld; disposiciones evaluadas: %lld; repetidas entre rasgos: %lld\n", ventanas, vistas, repetidas);
        for (int s = 0; s < 2; ++s)
            for (int i = 0; i < 5; ++i)
                for (int est = 0; est < 3; ++est) {
                    long long q = cuenta[(1 << i) | (s ? 32 : 0)][est];
                    if (q) std::printf("    F%d%s: %s %lld\n", i + 1, s ? " con salto" : "", nombre[est], q);
                }
    }
    std::printf("  Errores: %lld\n%s\n", errores, errores == 0 ? "TODO BIEN" : "HAY ERRORES");
    return errores ? 1 : 0;
}
