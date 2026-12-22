// Control de PAREJAS_TIPO_L.md. Ningún humano revisó este programa.
//
// Recorre ventanas de tipo L con (K1) y (K2).
// W_c tiene las parejas {u,v} y {x,y}. W_{c-1} tiene las parejas {p,h} y {r,s}, con p < h < r < s, y < h. La letra n = c-2 es suelta.
// W_{c-2} tiene np parejas. Letra especial: una letra de {u,v,x,y,p,h,r,s}. Letra genérica: no es especial ni está en una pareja de W_{c-2}.
// Caso final: W_{c-2} no tiene letras genéricas.
// Régimen: r y s están entre p y h. Fuera del régimen hay cadena: Teorema del esqueleto.
// Usa la definición literal de servir y la misma búsqueda de control_tipo_t.cpp.
//
// Compilar: c++ -O2 -std=c++17 -o control_tipo_l control_tipo_l.cpp
// Uso:      ./control_tipo_l c np [t] [d] [x k] [m mod res] [e N] [s]
//   np = 1:  evalúa toda disposición del régimen de cada caso final.
//            Pide: toda cerrada cumple la forma (a) o la forma (b).
//   np >= 2: evalúa cada disposición del régimen cuyas parejas cumplen la forma, cada una en su reducción.
//            Pide: toda cerrada tiene sus parejas con la forma (a), en lados opuestos, y cumple (c).
//   t:       con np >= 2, evalúa toda disposición del régimen. Pide además: toda cerrada pasa el filtro.
//   d:       recorre los dos lados del régimen. Sin d recorre el lado con p antes de h.
//   x k:     ventanas con exactamente k letras genéricas. Evalúa solo las disposiciones que cumplen
//            las condiciones necesarias de los teoremas. Cuenta cerradas y fallas. Es un dato.
//   m:       reparte las ventanas entre procesos.   e N: muestra N cerradas por clase.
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

static int c, n, nlet;      // n = c-2: letra nueva de B. nlet = c-2: cantidad de letras de C.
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

// ---------------------------------------------------------------- formas

static int W2g[4][2], npg, W0g[2][2];
static int p_, h_, r_, s_;
static mask esp_g;               // letras especiales: las de las parejas de W_{c-1} y de W_c

// Reducción de C que conserva la pareja i: parte las otras parejas y quita las letras genéricas.
// Sus bloques son la pareja i y las letras especiales fuera de ella.
// Forma (b): las dos letras de la pareja son más livianas que p, y la pareja está entre r y s.
// Forma (a): la pareja tiene una letra más pesada que s; su otra letra no es r, ni s, ni pesa entre r y s;
//            las letras de {p,h,r,s} fuera de la pareja están todas de un mismo lado;
//            la pareja es el primer bloque o el último de la reducción,
//            o tiene dos letras más pesadas que s y es el segundo bloque o el penúltimo.
// Devuelve 0 si no cumple ninguna, 'a' o 'b'. En lado deja 'I' (las cuatro letras a la derecha) o 'D'.
static int forma(const mask* C, int nC, const int* pos, int i, int* lado) {
    int a = W2g[i][0], b = W2g[i][1];          // a < b
    int qi = pos[a];
    *lado = 0;
    if (b < p_) {
        int lo = std::min(pos[r_], pos[s_]), hi = std::max(pos[r_], pos[s_]);
        return (lo < qi && qi < hi) ? 'b' : 0;
    }
    if (b <= s_) return 0;
    if (a >= r_ && a <= s_) return 0;
    bool izq = false, der = false;             // hay letras de {p,h,r,s} a la izquierda, a la derecha
    const int cuatro[4] = {p_, h_, r_, s_};
    for (int z : cuatro) {
        if (pos[z] < qi) izq = true;
        if (pos[z] > qi) der = true;
    }
    if (izq && der) return 0;
    *lado = izq ? 'D' : 'I';
    int antes = 0, despues = 0;
    for (int t = 0; t < nC; ++t) {
        if (t == qi) continue;
        int cuenta = pc(C[t] & esp_g);      // letras especiales del bloque t
        if (t < qi) antes += cuenta; else despues += cuenta;
    }
    if (antes == 0 || despues == 0) return 'a';
    if (a > s_ && (antes == 1 || despues == 1)) return 'a';
    return 0;
}

// ---------------------------------------------------------------- recorrido

static long long ct[3], ct_filtro = 0, ct_regimen = 0, ventanas = 0, errores = 0;
static long long por_clase[96][3];
static const char* nombre_clase[96];
static int nclases = 0;
static bool todo = false, dos_lados = false;
static int xk = 0;                // letras genéricas de la ventana
static int max_ej = 0, ej[96][3];
static int modulo = 1, resto_m = 0;
static long long numero = -1;

static int clase_de(const char* nm) {
    for (int i = 0; i < nclases; ++i) if (!std::strcmp(nombre_clase[i], nm)) return i;
    nombre_clase[nclases] = nm;
    return nclases++;
}

static void muestra(const char* que, const mask* C, int nC) {
    std::printf("   %s W2:", que);
    for (int i = 0; i < npg; ++i) std::printf(" {%d,%d}", W2g[i][0], W2g[i][1]);
    std::printf(" W1: {%d,%d},{%d,%d} W0: {%d,%d},{%d,%d} C:", p_, h_, r_, s_, W0g[0][0], W0g[0][1], W0g[1][0], W0g[1][1]);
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

static char letra_clase(int z) {
    if (z == p_) return 'p';
    if (z == h_) return 'h';
    if (z == r_) return 'r';
    if (z == s_) return 's';
    return z < p_ ? 'A' : z < h_ ? 'B' : z < r_ ? 'C' : z < s_ ? 'D' : 'E';
}

static mask cuatro_bl;            // bloques con p, h, r o s
static bool pesada[16];           // parejas con una letra más pesada que s
static int perm[16];
static bool puesto[16];
static mask antes_de[16];

static void hoja() {
    mask C[16];
    int pos[16];
    for (int i = 0; i < nb2; ++i) {
        C[i] = bl2[perm[i]];
        for (int z = 0; z < 16; ++z)
            if (C[i] >> z & 1) pos[z] = i;
    }
    ++ct_regimen;
    int f[4], lado[4];
    bool pasa = true;
    for (int i = 0; i < npg; ++i) {
        f[i] = forma(C, nb2, pos, i, &lado[i]);
        if (!f[i]) pasa = false;
    }
    if (pasa) ++ct_filtro;
    if (npg >= 2 && !todo && !pasa) return;
    if (xk) {      // condiciones necesarias: Teoremas L1 y L2
        if (!pasa) return;
        if (npg == 2 && !(f[0] == 'a' && f[1] == 'a' && lado[0] != lado[1])) return;
        if (npg >= 3) return;
    }
    int est = estado(C, nb2);
    ++ct[est];
    if (est == BUENA) return;
    // C es cerrada
    if (!pasa) { ++errores; muestra("ERROR: cerrada sin la forma", C, nb2); return; }
    static char nm[96][24];
    static int nnm = 0;
    char texto[24];
    int k = 0;
    for (int i = 0; i < npg; ++i) {
        if (i) texto[k++] = '+';
        texto[k++] = letra_clase(W2g[i][0]); texto[k++] = letra_clase(W2g[i][1]);
        texto[k++] = (char)f[i];
        if (lado[i]) texto[k++] = (char)lado[i];
    }
    texto[k] = 0;
    int cl = -1;
    for (int i = 0; i < nnm; ++i) if (!std::strcmp(nm[i], texto)) cl = clase_de(nm[i]);
    if (cl < 0) {
        if (nnm >= 96 || nclases >= 96) { ++errores; std::printf("ERROR: demasiadas clases\n"); return; }
        std::strcpy(nm[nnm], texto); cl = clase_de(nm[nnm]); ++nnm;
    }
    ++por_clase[cl][est];
    if (ej[cl][est] < max_ej) { ++ej[cl][est]; muestra(est == FALLA ? "FALLA" : "SIN", C, nb2); }
    if (npg >= 2) {
        for (int i = 0; i < npg; ++i)
            if (f[i] != 'a') { ++errores; muestra("ERROR: cerrada con una pareja de forma (b)", C, nb2); return; }
        for (int i = 0; i < npg; ++i) for (int j = i + 1; j < npg; ++j)
            if (lado[i] == lado[j]) { ++errores; muestra("ERROR: cerrada con dos parejas del mismo lado", C, nb2); return; }
        // (c): entre p y la más lejana de r y s no hay otra letra especial
        int lejos, lo, hi;
        if (pos[p_] < pos[h_]) { lejos = std::max(pos[r_], pos[s_]); lo = pos[p_]; hi = lejos; }
        else { lejos = std::min(pos[r_], pos[s_]); lo = lejos; hi = pos[p_]; }
        for (int t = lo + 1; t < hi; ++t)
            if (C[t] & esp_g & ~((1u << r_) | (1u << s_))) { ++errores; muestra("ERROR: cerrada con una letra especial entre p y r, s", C, nb2); return; }
    }
}

static void recorre(int puestos, mask hechos) {
    if (puestos == nb2) { hoja(); return; }
    for (int j = 0; j < nb2; ++j) {
        if (puesto[j] || (antes_de[j] & ~hechos)) continue;
        if (xk && pesada[j]) {
            // Poda del modo x. Una pareja con una letra más pesada que s solo puede cumplir la forma (a).
            // Entonces deja de un lado a las letras de {p,h,r,s} fuera de ella,
            // y del otro lado a lo sumo una letra especial.
            mask F = cuatro_bl & ~(1u << j);
            if ((hechos & F) != 0 && (hechos & F) != F) continue;
            int sa = 0;
            for (int t = 0; t < nb2; ++t) if (hechos >> t & 1) sa += pc(bl2[t] & esp_g);
            int st = pc(esp_g & ~bl2[j]);
            if (sa > 1 && sa < st - 1) continue;
        }
        puesto[j] = true; perm[puestos] = j;
        recorre(puestos + 1, hechos | (1u << j));
        puesto[j] = false;
    }
}

static void con_W2() {
    mask en = 0;
    for (int i = 0; i < npg; ++i) en |= (1u << W2g[i][0]) | (1u << W2g[i][1]);
    mask resto = ((1u << nlet) - 1) & ~esp_g & ~en;
    if (pc(resto) != xk) return;               // caso final: xk = 0
    if (xk) {
        // Atajo del modo x. Una pareja {a,b}, a < b, solo cumple la forma (a) si b > s y a no está en [r,s].
        // Solo cumple la forma (b) si b < p. Con dos parejas, las dos deben cumplir la forma (a).
        for (int i = 0; i < npg; ++i) {
            int a = W2g[i][0], b = W2g[i][1];
            bool clase_a = b > s_ && !(a >= r_ && a <= s_);
            bool clase_b = b < p_;
            if (npg == 1 ? !(clase_a || clase_b) : !clase_a) return;
        }
    }
    ++numero;
    if (numero % modulo != resto_m) return;
    ++ventanas;
    static int W1[2][2];
    W1[0][0] = p_; W1[0][1] = h_; W1[1][0] = r_; W1[1][1] = s_;
    nb2 = arma(bl2, c - 2, W2g, npg);
    nb1 = arma(bl1, c - 1, W1, 2);
    nbE = arma(blE, c, W0g, 2);
    memo.clear();
    int bloque[16];
    for (int j = 0; j < nb2; ++j) for (int z = 0; z < 16; ++z) if (bl2[j] >> z & 1) bloque[z] = j;
    cuatro_bl = (1u << bloque[p_]) | (1u << bloque[h_]) | (1u << bloque[r_]) | (1u << bloque[s_]);
    for (int j = 0; j < nb2; ++j) pesada[j] = pc(bl2[j]) == 2 && (bl2[j] >> (s_ + 1)) != 0;
    for (int lado = 0; lado < (dos_lados ? 2 : 1); ++lado) {
        int ep = lado ? h_ : p_, e = lado ? p_ : h_;
        std::memset(antes_de, 0, sizeof antes_de);
        bool imposible = false;
        int pares[4][2] = {{ep, r_}, {ep, s_}, {r_, e}, {s_, e}};
        for (auto& par : pares) {
            if (bloque[par[0]] == bloque[par[1]]) imposible = true;
            else antes_de[bloque[par[1]]] |= 1u << bloque[par[0]];
        }
        if (imposible) continue;
        std::memset(puesto, 0, sizeof puesto);
        recorre(0, 0);
    }
}

static void elige_W2(int i, int desde) {
    if (i == npg) { con_W2(); return; }
    for (int a = desde; a < nlet; ++a) {
        bool usada = false;
        for (int j = 0; j < i; ++j) if (W2g[j][0] == a || W2g[j][1] == a) usada = true;
        if (usada) continue;
        for (int b = a + 1; b < nlet; ++b) {
            bool usada2 = false;
            for (int j = 0; j < i; ++j) if (W2g[j][0] == b || W2g[j][1] == b) usada2 = true;
            if (usada2) continue;
            W2g[i][0] = a; W2g[i][1] = b;
            elige_W2(i + 1, a + 1);
        }
    }
}

int main(int argc, char** argv) {
    if (argc < 3) { std::printf("Uso: ./control_tipo_l c np [t] [d] [x k] [m mod res] [e N] [s]\n"); return 2; }
    c = std::atoi(argv[1]); npg = std::atoi(argv[2]);
    for (int i = 3; i < argc; ++i) {
        if (argv[i][0] == 't') todo = true;
        if (argv[i][0] == 'd') dos_lados = true;
        if (argv[i][0] == 's') memoria = false;
        if (argv[i][0] == 'm') { modulo = std::atoi(argv[i + 1]); resto_m = std::atoi(argv[i + 2]); i += 2; }
        if (argv[i][0] == 'e') max_ej = std::atoi(argv[++i]);
        if (argv[i][0] == 'x') xk = std::atoi(argv[++i]);
    }
    if (c < 9 || c > 14 || npg < 1 || npg > 3) { std::printf("Pide 9 <= c <= 14 y 1 <= np <= 3.\n"); return 2; }
    if (xk && npg > 2) { std::printf("El modo x pide np = 1 o np = 2.\n"); return 2; }
    if (npg == 1) todo = true;
    if (xk) todo = false;
    n = c - 2; nlet = c - 2;
    for (int u = 0; u < c - 3; ++u) for (int v = u + 1; v < c - 3; ++v) for (int x = v + 1; x < c - 3; ++x) for (int y = x + 1; y < c - 3; ++y) {
        W0g[0][0] = u; W0g[0][1] = v; W0g[1][0] = x; W0g[1][1] = y;
        for (int p = 0; p < nlet; ++p) for (int h = p + 1; h < nlet; ++h) {
            if (h <= y) continue;
            for (int r = h + 1; r < nlet; ++r) for (int s = r + 1; s < nlet; ++s) {
                p_ = p; h_ = h; r_ = r; s_ = s;
                esp_g = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << r) | (1u << s);
                elige_W2(0, 0);
            }
        }
    }
    std::printf("c=%d parejas=%d", c, npg);
    if (xk) std::printf(" genericas=%d", xk);
    std::printf("%s%s%s", todo ? " todo" : " filtro", dos_lados ? " dos-lados" : " un-lado", memoria ? "" : " sin-memoria");
    if (modulo > 1) std::printf(" m=%d/%d", resto_m, modulo);
    if (xk) std::printf(": ventanas %lld; evaluadas %lld\n", ventanas, ct[0] + ct[1] + ct[2]);
    else std::printf(": ventanas %lld; del regimen %lld; con la forma %lld; evaluadas %lld\n", ventanas, ct_regimen, ct_filtro, ct[0] + ct[1] + ct[2]);
    std::printf("    con cadena %lld; fallas %lld; sin continuacion %lld\n", ct[BUENA], ct[FALLA], ct[SIN]);
    for (int i = 0; i < nclases; ++i)
        std::printf("    clase %s: fallas %lld; sin continuacion %lld\n", nombre_clase[i], por_clase[i][FALLA], por_clase[i][SIN]);
    std::printf(errores ? "HAY %lld ERRORES\n" : "TODO BIEN\n", errores);
    return errores ? 1 : 0;
}
