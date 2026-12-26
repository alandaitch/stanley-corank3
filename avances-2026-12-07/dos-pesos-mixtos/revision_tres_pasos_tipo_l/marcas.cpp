// marcas.cpp -- el paso con letras marcadas (Computo K, §3 y §5 de la nota).
// Enumera las instancias desde el texto del §3:
//   letras 0..k-1 por peso; la letra nueva es k-1;
//   p<h<r<s, todas menores que k-1;
//   dos parejas {a1,b1}, {a2,b2} disjuntas, a_i<b_i, b1<b2,
//   con los pesos de (a): b_i>s, y a_i<r o a_i>s;
//   toda letra de 0 a k-2 es p, h, r, s o esta en una pareja.
// Letra de mas (opcional), con cualquier lugar de peso permitido:
//   sigma: mas liviana que h;   z de la pareja pesada: a2<z<b2 (separadas);
//   z de cualquier peso menor que el de la letra nueva (separadas).
// D* recorre toda permutacion de las letras menores que la nueva.
// Clases: muerta, con salida, atrapada.
//
// Uso: marcas parte [v] [lit N]
//   parte 1 : las instancias sin letra de mas
//   parte 2 : las instancias con atrapadas de la parte 1, con sigma
//   parte 2a: toda instancia no separada, con sigma
//   parte 3 : separadas, con z de la pareja pesada
//   parte 4 : separadas, con z de cualquier peso
//   parte 5 : separadas, con z mas pesada que b2 y ademas sigma (frase del §7)
//   parte 6 : dato del revisor. Las dos bases con atrapadas del §5, con z mas
//             pesada que b2, dos letras especiales libres y la salida (S6)
//   v       : variantes. Cuenta las D* que dependen de una sola salida.
//   lit N   : cruza con la fuerza bruta literal las instancias de hasta N letras.
//   m MASK  : usa solo las salidas de la mascara (1=S1, 2=S2, 4=S3, 8=S4, 16=S5).
#include "nucleo.h"
#include "literal.h"
#include <string>

struct Inst {
    int N;            // letras del destino; la nueva es N-1
    Marcas M;
    int sigma, z;     // -1 si no hay
    int k;            // k de la instancia sin letra de mas
    bool sep;
    int sigma2 = -1;  // segunda letra especial libre (solo en la parte 6)
};

static std::vector<Inst> bases() {
    std::vector<Inst> out;
    for (int k = 6; k <= 9; k++)
        for (int p = 0; p < k - 1; p++) for (int h = p + 1; h < k - 1; h++)
            for (int r = h + 1; r < k - 1; r++) for (int s = r + 1; s < k - 1; s++)
                for (int b1 = s + 1; b1 < k; b1++) for (int b2 = b1 + 1; b2 < k; b2++)
                    for (int a1 = 0; a1 < b1; a1++) for (int a2 = 0; a2 < b2; a2++) {
                        if (a1 == a2 || a1 == b2 || a2 == b1) continue;
                        if (!(a1 < r || a1 > s) || !(a2 < r || a2 > s)) continue;
                        bool cubre = true;
                        for (int x = 0; x <= k - 2 && cubre; x++)
                            if (!(x == p || x == h || x == r || x == s || x == a1 || x == b1 || x == a2 || x == b2)) cubre = false;
                        if (!cubre) continue;
                        Inst I; I.N = k; I.k = k; I.M = {p, h, r, s, a1, b1, a2, b2}; I.sigma = -1; I.z = -1;
                        I.sep = (b1 < a2);
                        out.push_back(I);
                    }
    return out;
}

// Agrega una letra en el lugar de peso w: toma el rotulo w; los rotulos >= w suben uno.
// tipo: 0 = z, 1 = sigma, 2 = segunda sigma.
static Inst con_letra(const Inst& B, int w, int tipo) {
    Inst I = B; I.N = B.N + 1;
    int* f[8] = {&I.M.p, &I.M.h, &I.M.r, &I.M.s, &I.M.a1, &I.M.b1, &I.M.a2, &I.M.b2};
    for (int i = 0; i < 8; i++) if (*f[i] >= w) (*f[i])++;
    if (I.sigma >= w) I.sigma++;
    if (I.z >= w) I.z++;
    if (I.sigma2 >= w) I.sigma2++;
    if (tipo == 1) I.sigma = w; else if (tipo == 2) I.sigma2 = w; else I.z = w;
    return I;
}

struct Cuenta {
    long disp = 0, muertas = 0, conSalida = 0, atrapadas = 0, exc = 0, muertasExc = 0, muertasNoExc = 0, vivasExc = 0;
    long atrapadas6 = 0;             // atrapadas que tampoco tienen la salida (S6) del revisor
    long dep[5] = {0, 0, 0, 0, 0};   // con salida, pero solo por la salida i
    long cont = 0;                   // continuaciones vistas (solo en modo completo)
    void suma(const Cuenta& o) {
        disp += o.disp; muertas += o.muertas; conSalida += o.conSalida; atrapadas += o.atrapadas; exc += o.exc;
        muertasExc += o.muertasExc; muertasNoExc += o.muertasNoExc; vivasExc += o.vivasExc; cont += o.cont;
        atrapadas6 += o.atrapadas6;
        for (int i = 0; i < 5; i++) dep[i] += o.dep[i];
    }
};

static void describe(const Inst& I, char* buf) {
    sprintf(buf, "N=%d phrs=%d%d%d%d Q1={%d,%d} Q2={%d,%d}%s", I.N, I.M.p, I.M.h, I.M.r, I.M.s, I.M.a1, I.M.b1, I.M.a2, I.M.b2,
            I.sep ? " sep" : " nosep");
    char t[40];
    if (I.sigma >= 0) { sprintf(t, " sigma=%d", I.sigma); strcat(buf, t); }
    if (I.sigma2 >= 0) { sprintf(t, " sigma2=%d", I.sigma2); strcat(buf, t); }
    if (I.z >= 0) { sprintf(t, " z=%d", I.z); strcat(buf, t); }
}

// Clasifica toda D* de la instancia. variantes: sigue hasta saber si la D*
// depende de una sola salida. ejemplo: guarda la primera atrapada.
static int MASCARA = 31;
static bool CON_S6 = false;
static Cuenta corre_inst(const Inst& I, bool variantes, std::string* ejemplo, std::string* ejemplo6 = nullptr) {
    Cuenta c;
    Word W = make_word(I.N, {{I.M.a1, I.M.b1}, {I.M.a2, I.M.b2}});
    int m = I.N - 1;
    int letras[MAXL]; for (int i = 0; i < m; i++) letras[i] = i;
    Paso paso;
    int libres[2]; int nl = 0;
    if (I.sigma >= 0) libres[nl++] = I.sigma;
    if (I.sigma2 >= 0) libres[nl++] = I.sigma2;
    do {
        Mask pre[MAXL + 2]; int posD[MAXL];
        Mask P = 0; pre[0] = 0;
        for (int i = 0; i < m; i++) { P |= 1u << letras[i]; pre[i + 1] = P; posD[letras[i]] = i; }
        c.disp++;
        bool exc = I.sep && en_excepcion(posD, m, I.M);
        if (exc) c.exc++;
        paso.prepara(pre, m, &W);
        if (!paso.existe()) {
            c.muertas++; if (exc) c.muertasExc++; else c.muertasNoExc++;
            continue;
        }
        if (exc) c.vivasExc++;
        int vistas = 0;       // union de mascaras de salida vistas
        int unica = -1;       // si toda salida vista es la misma mascara de un bit
        bool robusta = false, alguna = false, alguna6 = false;
        paso.todas([&](const int* seq, int d) {
            int pos[MAXL];
            for (int i = 0; i < d; i++) for (Mask b = W.blk[seq[i]]; b; b &= b - 1) pos[__builtin_ctz(b)] = i;
            int sal = salidas(pos, I.M, libres, nl) & MASCARA;
            if (CON_S6 && !alguna6 && salida6(pos, I.M, libres, nl)) alguna6 = true;
            c.cont++;
            if (sal) {
                alguna = true;
                if (!variantes) return true;
                if (pc((Mask)sal) >= 2) robusta = true;
                else if (unica < 0) unica = sal;
                else if (unica != sal) robusta = true;
                vistas |= sal;
                if (robusta) return true;
            }
            return false;
        });
        if (!alguna) {
            c.atrapadas++;
            if (!alguna6) {
                c.atrapadas6++;
                if (ejemplo6 && ejemplo6->empty()) { char b[200]; b[0] = 0; for (int i = 0; i < m; i++) { char t[8]; sprintf(t, "%d ", letras[i]); strcat(b, t); } *ejemplo6 = b; }
            }
            if (ejemplo && ejemplo->empty()) { char b[200]; b[0] = 0; for (int i = 0; i < m; i++) { char t[8]; sprintf(t, "%d ", letras[i]); strcat(b, t); } *ejemplo = b; }
        } else {
            c.conSalida++;
            if (variantes && !robusta) { int bit = __builtin_ctz((Mask)unica); c.dep[bit]++; }
        }
    } while (std::next_permutation(letras, letras + m));
    return c;
}

// --- fuerza bruta literal, con otra escritura de las salidas ---
static int lit_salidas(const LDisp& E, const Inst& I) {
    const Marcas& M = I.M;
    auto L = [&](int x) { return lit_lugar(E, x); };
    auto entre = [&](int x, int a, int b) { return (L(a) < L(x) && L(x) < L(b)) || (L(b) < L(x) && L(x) < L(a)); };
    int mask = 0;
    bool reg = entre(M.r, M.p, M.h) && entre(M.s, M.p, M.h);
    if (!reg) mask |= 1;
    int qa[2] = {M.a1, M.a2}, qb[2] = {M.b1, M.b2};
    int lado[2];
    for (int i = 0; i < 2; i++) {
        int antes = 0, despues = 0;
        for (int x : {M.p, M.h, M.r, M.s}) {
            if (x == qa[i] || x == qb[i]) continue;
            if (L(x) < L(qb[i])) antes++; else despues++;
        }
        lado[i] = (antes && despues) ? 0 : (antes ? +1 : -1);
    }
    if (lado[0] == 0 || lado[1] == 0) mask |= 2;
    else if (lado[0] == lado[1]) mask |= 4;
    for (int sg : {I.sigma, I.sigma2}) if (sg >= 0) {
        for (int i = 0; i < 2; i++) if (qa[i] < M.r && lado[i] != 0) {
            if (lado[i] == -1 && L(sg) < L(qb[i])) mask |= 8;
            if (lado[i] == +1 && L(sg) > L(qb[i])) mask |= 8;
        }
        if (reg) {
            int dr = abs(L(M.r) - L(M.p)), ds = abs(L(M.s) - L(M.p));
            int rho = dr > ds ? M.r : M.s;
            if (entre(sg, M.p, rho)) mask |= 16;
        }
    }
    // (S6), con otra escritura: una pareja con a > s, todas las letras de
    // {p,h,r,s} de un mismo lado, y las dos sigmas del otro lado.
    if (I.sigma >= 0 && I.sigma2 >= 0) {
        for (int i = 0; i < 2; i++) if (qa[i] > M.s) {
            bool todasDespues = true, todasAntes = true;
            for (int x : {M.p, M.h, M.r, M.s}) { if (L(x) < L(qb[i])) todasDespues = false; if (L(x) > L(qb[i])) todasAntes = false; }
            if (todasDespues && L(I.sigma) < L(qb[i]) && L(I.sigma2) < L(qb[i])) mask |= 32;
            if (todasAntes && L(I.sigma) > L(qb[i]) && L(I.sigma2) > L(qb[i])) mask |= 32;
        }
    }
    return mask;
}

// Cruza las salidas del nucleo con las literales, en disposiciones al azar del destino.
static long cruce_salidas(const Inst& I, long cuantas, unsigned semilla) {
    Word W = make_word(I.N, {{I.M.a1, I.M.b1}, {I.M.a2, I.M.b2}});
    int libres[2]; int nl = 0;
    if (I.sigma >= 0) libres[nl++] = I.sigma;
    if (I.sigma2 >= 0) libres[nl++] = I.sigma2;
    std::vector<int> idx(W.nb); for (int i = 0; i < W.nb; i++) idx[i] = i;
    unsigned long long st = semilla * 2654435761ull + 12345;
    auto azar = [&](int n) { st = st * 6364136223846793005ull + 1442695040888963407ull; return (int)((st >> 33) % (unsigned long long)n); };
    long dif = 0;
    for (long it = 0; it < cuantas; it++) {
        for (int i = W.nb - 1; i > 0; i--) std::swap(idx[i], idx[azar(i + 1)]);
        int pos[MAXL]; LDisp E;
        for (int i = 0; i < W.nb; i++) { LBloque b; for (Mask x = W.blk[idx[i]]; x; x &= x - 1) { pos[__builtin_ctz(x)] = i; b.push_back(__builtin_ctz(x)); } E.push_back(b); }
        int a = salidas(pos, I.M, libres, nl) | (salida6(pos, I.M, libres, nl) ? 32 : 0);
        int l = lit_salidas(E, I);
        if (a != l) dif++;
    }
    return dif;
}

static Cuenta corre_literal(const Inst& I) {
    Cuenta c;
    int m = I.N - 1;
    LDisp bloques;
    for (int x = 0; x < I.N; x++) {
        if (x == I.M.a1) bloques.push_back({I.M.a1, I.M.b1});
        else if (x == I.M.a2) bloques.push_back({I.M.a2, I.M.b2});
        else if (x != I.M.b1 && x != I.M.b2) bloques.push_back({x});
    }
    std::vector<int> letras(m); for (int i = 0; i < m; i++) letras[i] = i;
    do {
        LDisp D; for (int x : letras) D.push_back({x});
        c.disp++;
        bool exc = false;
        if (I.sep) {
            exc = true;
            int pa = lit_lugar(D, I.M.a1), pb = lit_lugar(D, I.M.b1);
            for (int z = I.M.a2; z <= I.M.b2; z++) {
                int pz = lit_lugar(D, z); if (pz < 0) continue;
                if (!((pa < pz && pz < pb) || (pb < pz && pz < pa))) exc = false;
            }
        }
        if (exc) c.exc++;
        long conts = 0; bool alguna = false;
        lit_toda(bloques, [&](const LDisp& E) {
            if (!lit_transicion(D, E)) return;
            conts++;
            if (lit_salidas(E, I) & MASCARA & 31) alguna = true;
        });
        c.cont += conts;
        if (conts == 0) { c.muertas++; if (exc) c.muertasExc++; else c.muertasNoExc++; }
        else { if (exc) c.vivasExc++; if (alguna) c.conSalida++; else c.atrapadas++; }
    } while (std::next_permutation(letras.begin(), letras.end()));
    return c;
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "uso: marcas parte [v] [lit N]\n"); return 2; }
    std::string parte = argv[1];
    bool variantes = false; int litN = 0;
    for (int i = 2; i < argc; i++) {
        if (!strcmp(argv[i], "v")) variantes = true;
        if (!strcmp(argv[i], "lit") && i + 1 < argc) litN = atoi(argv[i + 1]);
        if (!strcmp(argv[i], "m") && i + 1 < argc) MASCARA = atoi(argv[i + 1]);
    }
    std::vector<Inst> B = bases();
    int nsep = 0, nno = 0; for (auto& I : B) (I.sep ? nsep : nno)++;
    printf("instancias sin letra de mas: %zu (no separadas %d, separadas %d)\n", B.size(), nno, nsep);

    std::vector<Inst> lista;
    if (parte == "1") lista = B;
    else if (parte == "2") {
        // primero halla las instancias no separadas con atrapadas (con las cinco salidas)
        int guarda = MASCARA; MASCARA = 31;
        std::vector<Inst> conAtr;
        for (auto& I : B) if (!I.sep) { Cuenta c = corre_inst(I, false, nullptr); if (c.atrapadas) conAtr.push_back(I); }
        MASCARA = guarda;
        for (auto& I : conAtr) {
            Cuenta c; c.atrapadas = 1;
            if (c.atrapadas) for (int w = 0; w <= I.M.h; w++) lista.push_back(con_letra(I, w, true));
        }
    } else if (parte == "2a") {
        for (auto& I : B) if (!I.sep) for (int w = 0; w <= I.M.h; w++) lista.push_back(con_letra(I, w, true));
    } else if (parte == "3") {
        for (auto& I : B) if (I.sep) for (int w = I.M.a2 + 1; w <= I.M.b2; w++) lista.push_back(con_letra(I, w, false));
    } else if (parte == "4") {
        for (auto& I : B) if (I.sep) for (int w = 0; w <= I.k - 1; w++) lista.push_back(con_letra(I, w, false));
    } else if (parte == "5") {
        // separadas, con z mas pesada que b2 y ademas una letra especial libre sigma
        for (auto& I : B) if (I.sep && I.M.b2 < I.k - 1) {
            Inst Z = con_letra(I, I.M.b2 + 1, false);
            for (int w = 0; w <= Z.M.h; w++) lista.push_back(con_letra(Z, w, true));
        }
    } else if (parte == "6") {
        // dato del revisor: las dos bases con atrapadas del §5 (k = 8), con z mas pesada
        // que b2, dos letras especiales libres y la salida (S6)
        CON_S6 = true;
        for (auto& I : B) if (I.sep && I.M.b2 < I.k - 1 && I.k == 8) {
            Inst Z = con_letra(I, I.M.b2 + 1, 0);
            for (int w1 = 0; w1 <= Z.M.h; w1++) {
                Inst S1 = con_letra(Z, w1, 1);
                for (int w2 = w1 + 1; w2 <= S1.M.h; w2++) lista.push_back(con_letra(S1, w2, 2));
            }
        }
    } else { fprintf(stderr, "parte desconocida\n"); return 2; }

    Cuenta tot, totNo, totSep, totZliv, totZpes;
    long instAtr = 0, difLit = 0, nLit = 0;
    for (auto& I : lista) {
        std::string ej, ej6;
        Cuenta c = corre_inst(I, variantes, &ej, &ej6);
        tot.suma(c); (I.sep ? totSep : totNo).suma(c);
        if (I.z >= 0) { if (I.z < I.M.b2) totZliv.suma(c); else totZpes.suma(c); }
        char buf[300]; describe(I, buf);
        bool raro = c.atrapadas || (I.sep && (c.muertasNoExc || c.vivasExc)) || (!I.sep && c.muertas);
        if (raro || parte == "1" || parte == "2" || parte == "5" || parte == "6") {
            printf("%s | disp %ld muertas %ld atrapadas %ld exc %ld vivasExc %ld muertasNoExc %ld", buf, c.disp, c.muertas, c.atrapadas, c.exc, c.vivasExc, c.muertasNoExc);
            if (c.atrapadas) printf(" | ej atrapada: %s", ej.c_str());
            if (CON_S6) { printf(" | atrapadas tambien con (S6): %ld", c.atrapadas6); if (c.atrapadas6) printf(" | ej: %s", ej6.c_str()); }
            printf("\n");
            if (CON_S6) printf("   cruce de salidas (nucleo contra literal, 200000 disposiciones al azar): %ld diferencias\n", cruce_salidas(I, 200000, 7));
        }
        if (c.atrapadas) instAtr++;
        if (litN && I.N <= litN) {
            Cuenta l = corre_literal(I); nLit++;
            if (l.disp != c.disp || l.muertas != c.muertas || l.atrapadas != c.atrapadas || l.conSalida != c.conSalida || l.exc != c.exc || l.muertasExc != c.muertasExc) {
                difLit++; printf("  DIFERENCIA LITERAL en %s: literal muertas %ld atrapadas %ld conSalida %ld\n", buf, l.muertas, l.atrapadas, l.conSalida);
            }
        }
    }
    printf("--- parte %s%s, mascara de salidas %d ---\n", parte.c_str(), variantes ? " (variantes)" : "", MASCARA);
    printf("instancias: %zu\ndisposiciones: %ld\nmuertas: %ld\ncon salida: %ld\natrapadas: %ld\ninstancias con atrapadas: %ld\n", lista.size(), tot.disp, tot.muertas, tot.conSalida, tot.atrapadas, instAtr);
    if (CON_S6) printf("atrapadas tambien con la salida (S6) del revisor: %ld\n", tot.atrapadas6);
    printf("no separadas: disp %ld muertas %ld atrapadas %ld\n", totNo.disp, totNo.muertas, totNo.atrapadas);
    printf("separadas: disp %ld muertas %ld atrapadas %ld | en la excepcion %ld | muertas en la excepcion %ld | muertas fuera %ld | vivas en la excepcion %ld\n",
           totSep.disp, totSep.muertas, totSep.atrapadas, totSep.exc, totSep.muertasExc, totSep.muertasNoExc, totSep.vivasExc);
    if (parte == "4") {
        printf("z mas liviana que b2: disp %ld muertas %ld atrapadas %ld exc %ld muertasFuera %ld vivasExc %ld\n", totZliv.disp, totZliv.muertas, totZliv.atrapadas, totZliv.exc, totZliv.muertasNoExc, totZliv.vivasExc);
        printf("z mas pesada que b2: disp %ld muertas %ld atrapadas %ld exc %ld muertasFuera %ld vivasExc %ld\n", totZpes.disp, totZpes.muertas, totZpes.atrapadas, totZpes.exc, totZpes.muertasNoExc, totZpes.vivasExc);
    }
    if (variantes) {
        printf("con salida, pero solo por una salida (quedarian atrapadas sin ella):\n");
        printf("  no separadas: S1 %ld S2 %ld S3 %ld S4 %ld S5 %ld\n", totNo.dep[0], totNo.dep[1], totNo.dep[2], totNo.dep[3], totNo.dep[4]);
        printf("  separadas:    S1 %ld S2 %ld S3 %ld S4 %ld S5 %ld\n", totSep.dep[0], totSep.dep[1], totSep.dep[2], totSep.dep[3], totSep.dep[4]);
    }
    if (litN) printf("cruce literal: %ld instancias de hasta %d letras, diferencias %ld\n", nLit, litN, difLit);
    return 0;
}
