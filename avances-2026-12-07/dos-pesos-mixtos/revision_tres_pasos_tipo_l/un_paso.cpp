// un_paso.cpp -- pasos abstractos: Lema P, Lema X, Corolario X y ejemplos.
// Uso:
//   un_paso P n [mod res]   Lema P con palabras abstractas. Destino de n letras con
//                    exactamente dos parejas (todo par de parejas). Toda D de
//                    toda palabra de n-1 letras, compatible o no.
//   un_paso X n [mod res]   Lema X y Corolario X. Destino de n letras con dos parejas
//                    separadas. Toda D de la excepcion y toda continuacion.
//   un_paso E        Los tres ejemplos de la nota, con el nucleo y con la
//                    fuerza bruta literal.
#include "nucleo.h"
#include "literal.h"

static LDisp a_literal(const Mask* blk, int nb) {
    LDisp D;
    for (int i = 0; i < nb; i++) { LBloque b; for (Mask x = blk[i]; x; x &= x - 1) b.push_back(__builtin_ctz(x)); D.push_back(b); }
    return D;
}

static void modoP(int n, int mod, int res) {
    long idxPar = 0, paresUsados = 0;
    int m = n - 1;
    long casos = 0, noSep = 0, noSepMuertas = 0, sep = 0, sepFuera = 0, sepFueraMuertas = 0, exc = 0, excVivas = 0, excMuertas = 0;
    long cNoSep = 0, cSep = 0, cExc = 0, cExcVivas = 0, cExcMuertas = 0;   // solo casos compatibles
    long excSinPar = 0, excSinParVivas = 0;
    Paso paso;
    for (int a1 = 0; a1 < n; a1++) for (int b1 = a1 + 1; b1 < n; b1++)
        for (int a2 = 0; a2 < n; a2++) for (int b2 = a2 + 1; b2 < n; b2++) {
            if (b1 >= b2 || a1 == a2 || a1 == b2 || a2 == b1) continue;
            if (idxPar++ % mod != res) continue;
            paresUsados++;
            Word W = make_word(n, {{a1, b1}, {a2, b2}});
            bool separadas = b1 < a2;
            Marcas M = {0, 0, 0, 0, a1, b1, a2, b2};
            TodaD td;
            td.corre(m, true, [&](const Mask* blk, int nb, const Mask* pre) {
                casos++;
                // compatibilidad: una pareja nueva no es una pareja vieja, ni es {x,g} con x en una pareja vieja
                bool compat = true;
                Mask q1 = (1u << a1) | (1u << b1), q2 = (1u << a2) | (1u << b2);
                for (int i = 0; i < nb; i++) if (pc(blk[i]) == 2) {
                    if (blk[i] == q1 || blk[i] == q2) compat = false;
                    if (b2 == n - 1 && (blk[i] >> a2 & 1)) compat = false;
                }
                paso.prepara(pre, m, &W);
                bool viva = paso.existe();
                if (!separadas) { noSep++; if (compat) cNoSep++; if (!viva) noSepMuertas++; return; }
                sep++; if (compat) cSep++;
                int posD[MAXL]; lugares(blk, nb, posD);
                bool e = en_excepcion(posD, m, M);
                if (!e) { sepFuera++; if (!viva) sepFueraMuertas++; return; }
                exc++; if (viva) excVivas++; else excMuertas++;
                if (compat) { cExc++; if (viva) cExcVivas++; else cExcMuertas++; }
                if (nb == m) { excSinPar++; if (viva) excSinParVivas++; }
            });
        }
    printf("Lema P, destino de %d letras, palabras abstractas; pares de parejas recorridos: %ld de %ld (parte %d de %d)\n", n, paresUsados, idxPar, res, mod);
    printf("casos (par de parejas, D): %ld\n", casos);
    printf("no separadas: %ld; sin continuacion: %ld\n", noSep, noSepMuertas);
    printf("separadas: %ld; fuera de la excepcion: %ld; de esas, sin continuacion: %ld\n", sep, sepFuera, sepFueraMuertas);
    printf("en la excepcion: %ld; con continuacion: %ld; sin continuacion: %ld\n", exc, excVivas, excMuertas);
    printf("en la excepcion y D sin parejas: %ld; con continuacion: %ld\n", excSinPar, excSinParVivas);
    printf("solo compatibles: no separadas %ld; separadas %ld; excepcion %ld; con continuacion %ld; sin continuacion %ld\n", cNoSep, cSep, cExc, cExcVivas, cExcMuertas);
    printf(noSepMuertas == 0 && sepFueraMuertas == 0 ? "LEMA P: SIN VIOLACIONES\n" : "LEMA P: HAY VIOLACIONES\n");
}

static void modoX(int n, int mod, int res) {
    long idxPar = 0, paresUsados = 0, bordeK1 = 0, bordeKg = 0;
    int m = n - 1;       // letras de D: 0..m-1; g = m
    long Dexc = 0, DexcVivas = 0, pares = 0, conDosPrefijos = 0, viol = 0;
    long sinK = 0, sinKmenos1 = 0;
    long corD = 0, corViol = 0, corAltaMuertas = 0;          // Corolario X
    long varSuf = 0, varSufMuertas = 0;                      // variante: letra > y fuera del tramo => continuacion?
    long varPar = 0, varParFalla = 0;                        // variante: sin pedir el prefijo de tamano k
    Paso paso;
    for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) for (int x = v + 1; x < n; x++) for (int y = x + 1; y < n; y++) {
        if (idxPar++ % mod != res) continue;
        paresUsados++;
        Word W = make_word(n, {{u, v}, {x, y}});
        Marcas M = {0, 0, 0, 0, u, v, x, y};
        int jxy = W.blockOf[x];
        TodaD td;
        td.corre(m, true, [&](const Mask* blk, int nb, const Mask* pre) {
            int posD[MAXL]; lugares(blk, nb, posD);
            if (!en_excepcion(posD, m, M)) return;
            Dexc++;
            bool sinParejas = (nb == m);
            // letra mas pesada que y fuera del tramo entre u y v
            bool hayAlta = false;
            for (int z = y + 1; z < m; z++) if (!entre_estricto(posD[z], posD[u], posD[v])) hayAlta = true;
            paso.prepara(pre, m, &W);
            bool viva = paso.existe();
            if (viva) DexcVivas++;
            if (sinParejas) {
                corD++;
                if (viva && !hayAlta) corViol++;
                if (y >= m - 1 && viva) corAltaMuertas++;
                if (hayAlta) {
                    varSuf++;
                    if (!viva) {
                        varSufMuertas++;
                        if (varSufMuertas == 1) { printf("ejemplo (reciproca falsa): parejas {%d,%d} y {%d,%d}, D = ", u, v, x, y); imprime_disp(stdout, blk, nb); printf(" : en la excepcion, con una letra mas pesada que y fuera del tramo, y sin continuacion\n"); }
                    }
                }
            }
            if (!viva) return;
            paso.todas([&](const int* seq, int d) {
                pares++;
                Mask V = 0; int i = 0;
                while (seq[i] != jxy) { V |= W.blk[seq[i]]; i++; }
                int k = pc(V) + 1;
                bool tieneKm1 = pre[k - 1] != INV, tieneK = (k <= m) && pre[k] != INV;
                if (!tieneKm1) sinKmenos1++;
                if (!tieneK) sinK++;
                if (tieneKm1 && tieneK) {
                    conDosPrefijos++;
                    if (k == 1) bordeK1++;
                    if (k == m) bordeKg++;
                    Mask dm = pre[k] & ~pre[k - 1];
                    int dl = __builtin_ctz(dm);
                    bool uIn = pre[k - 1] >> u & 1, vIn = pre[k - 1] >> v & 1;
                    if (!(dl > y) || uIn != vIn) viol++;
                } else if (k <= m) {
                    // variante sin la hipotesis: la letra de D del lugar k (dentro de una pareja) pesa mas que y?
                    varPar++;
                    // letra del lugar k: esta en el bloque que cubre el lugar k
                    int cnt = 0; int dl = -1;
                    for (int b = 0; b < nb && dl < 0; b++) { int sz = pc(blk[b]); if (cnt + sz >= k) { dl = 31 - __builtin_clz(blk[b]); } cnt += sz; }
                    if (!(dl > y)) varParFalla++;
                }
                return false;
            });
        });
    }
    printf("Lema X, destino de %d letras, dos parejas separadas, toda D de la excepcion; pares de parejas recorridos: %ld de %ld (parte %d de %d)\n", n, paresUsados, idxPar, res, mod);
    printf("D en la excepcion: %ld; con continuacion: %ld\n", Dexc, DexcVivas);
    printf("pares (D, C): %ld; con los dos prefijos (k-1 y k): %ld; violaciones del lema: %ld\n", pares, conDosPrefijos, viol);
    printf("pares sin el prefijo de tamano k-1: %ld; sin el de tamano k: %ld\n", sinKmenos1, sinK);
    printf("bordes entre los pares con los dos prefijos: k-1 = 0 en %ld; k = g en %ld\n", bordeK1, bordeKg);
    printf("Corolario X: D sin parejas en la excepcion: %ld; con continuacion y sin letra alta fuera del tramo: %ld; con y>=g-1 y con continuacion: %ld\n", corD, corViol, corAltaMuertas);
    printf("variante (reciproca): D sin parejas, en la excepcion, con letra mas pesada que y fuera del tramo: %ld; sin continuacion: %ld\n", varSuf, varSufMuertas);
    printf("variante (sin el prefijo de tamano k): pares %ld; la letra mas pesada del bloque del lugar k no supera a y: %ld\n", varPar, varParFalla);
    printf(viol == 0 && corViol == 0 && corAltaMuertas == 0 ? "LEMA X: SIN VIOLACIONES\n" : "LEMA X: HAY VIOLACIONES\n");
}

// Lista las continuaciones de D con el nucleo y las cuenta con la fuerza bruta literal.
static long continuaciones(const std::vector<std::vector<int>>& Dv, int n, const std::vector<std::pair<int, int>>& pares,
                           const Marcas* M, bool lista, const std::vector<std::vector<int>>* buscada, bool literal) {
    Word W = make_word(n, pares);
    int m = n - 1;
    Mask blk[MAXL], pre[MAXL + 2]; int nb = (int)Dv.size();
    for (int i = 0; i < nb; i++) { blk[i] = 0; for (int x : Dv[i]) blk[i] |= 1u << x; }
    prefijos(blk, nb, m, pre);
    Paso paso; paso.prepara(pre, m, &W);
    long cnt = 0; bool hallada = false;
    Mask bus[MAXL]; int nbus = 0;
    if (buscada) { nbus = (int)buscada->size(); for (int i = 0; i < nbus; i++) { bus[i] = 0; for (int x : (*buscada)[i]) bus[i] |= 1u << x; } }
    paso.todas([&](const int* seq, int d) {
        cnt++;
        Mask eb[MAXL]; for (int i = 0; i < d; i++) eb[i] = W.blk[seq[i]];
        if (buscada && d == nbus) { bool ig = true; for (int i = 0; i < d; i++) if (eb[i] != bus[i]) ig = false; if (ig) hallada = true; }
        if (lista) {
            printf("    "); imprime_disp(stdout, eb, d);
            if (M) { int pos[MAXL]; lugares(eb, d, pos); int s = salidas(pos, *M, nullptr, 0);
                     printf("   regimen %s, S1 %d S2 %d S3 %d", en_regimen(pos, *M) ? "si" : "no", s & 1, (s >> 1) & 1, (s >> 2) & 1); }
            printf("\n");
        }
        return false;
    });
    printf("  D = "); imprime_disp(stdout, blk, nb); printf(" : %ld continuaciones (nucleo)", cnt);
    if (literal) {
        long lit = 0; LDisp DL = a_literal(blk, nb), BW = a_literal(W.blk, W.nb);
        lit_toda(BW, [&](const LDisp& E) { if (lit_transicion(DL, E)) lit++; });
        printf(", %ld (literal)%s", lit, lit == cnt ? "" : "  DIFERENCIA");
    }
    if (buscada) printf("; la continuacion citada %s", hallada ? "esta" : "NO esta");
    if (M) { int posD[MAXL]; lugares(blk, nb, posD); printf("; excepcion: %s", en_excepcion(posD, m, *M) ? "si" : "no"); }
    printf("\n");
    return cnt;
}

static void modoE() {
    printf("Ejemplo 1 (§3): k=6, parejas {0,4} y {1,5}, D* = 0 1 2 3 4\n");
    { Marcas M = {0, 1, 2, 3, 0, 4, 1, 5};
      continuaciones({{0}, {1}, {2}, {3}, {4}}, 6, {{0, 4}, {1, 5}}, &M, true, nullptr, true); }
    printf("Ejemplo 2 (§5): k=9, phrs=0123, parejas {0,4} y {5,6}, z=7, D* = 0 2 5 6 4 3 1 7\n");
    { Marcas M = {0, 1, 2, 3, 0, 4, 5, 6};
      std::vector<std::vector<int>> cit = {{0, 4}, {7}, {8}, {2}, {3}, {1}, {5, 6}};
      continuaciones({{0}, {2}, {5}, {6}, {4}, {3}, {1}, {7}}, 9, {{0, 4}, {5, 6}}, &M, true, &cit, true); }
    printf("Ejemplo 3 (§5): c=12, W_10 con {1,7} y {8,9}, D = [0 1] 8 5 6 2 3 4 7\n");
    { Marcas M = {0, 0, 0, 0, 1, 7, 8, 9};
      std::vector<std::vector<int>> cit = {{8, 9}, {0}, {2}, {5}, {3}, {4}, {6}, {1, 7}};
      continuaciones({{0, 1}, {8}, {5}, {6}, {2}, {3}, {4}, {7}}, 10, {{1, 7}, {8, 9}}, &M, false, &cit, true);
      printf("  sus dos partidas:\n");
      continuaciones({{0}, {1}, {8}, {5}, {6}, {2}, {3}, {4}, {7}}, 10, {{1, 7}, {8, 9}}, &M, false, nullptr, true);
      continuaciones({{1}, {0}, {8}, {5}, {6}, {2}, {3}, {4}, {7}}, 10, {{1, 7}, {8, 9}}, &M, false, nullptr, true); }
    printf("Ejemplo 4 (del revisor; reciproca del Corolario X): destino de 8 letras con {0,1} y {2,3}, D = 0 2 3 1 4 5 6\n");
    { Marcas M = {0, 0, 0, 0, 0, 1, 2, 3};
      continuaciones({{0}, {2}, {3}, {1}, {4}, {5}, {6}}, 8, {{0, 1}, {2, 3}}, &M, false, nullptr, true); }
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "uso: un_paso P n | X n | E\n"); return 2; }
    if (argv[1][0] == 'P') modoP(atoi(argv[2]), argc > 4 ? atoi(argv[3]) : 1, argc > 4 ? atoi(argv[4]) : 0);
    else if (argv[1][0] == 'X') modoX(atoi(argv[2]), argc > 4 ? atoi(argv[3]) : 1, argc > 4 ? atoi(argv[4]) : 0);
    else modoE();
    return 0;
}
