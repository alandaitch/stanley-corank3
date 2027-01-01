// subida.cpp -- la prueba del Teorema M, paso por paso, en ventanas al azar.
// Para cada D del ambito del teorema (parejas no separadas, o separadas y D
// fuera de la excepcion), en una ventana con los pesos de (a):
//   1. arma la lista D' y el conjunto M como dice la prueba (casos 1 y 2);
//   2. busca una continuacion C* de D* con una salida (S1-S3; con sigma, S1-S5);
//   3. sube C* a C+ con el Lema H, una letra por vez (Lema de subida);
//   4. comprueba D' -> C+ y D -> C+ con la transicion directa;
//   5. comprueba que C+ tiene una salida (Lema de orden);
//   6. comprueba que C+ tiene cadena, por busqueda (Lema de salida);
//   7. repite D -> C+ con la definicion literal (literal.h).
// Cuenta ademas los bordes visitados.
// Uso: subida c nvent nD semilla [todas|sep|nosep]
#include "ventana.h"
#include "literal.h"
#include <random>

int main(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "uso: subida c nvent nD semilla\n"); return 2; }
    int c = atoi(argv[1]); int nvent = atoi(argv[2]); long nD = atol(argv[3]); unsigned semilla = (unsigned)atoi(argv[4]);
    std::mt19937 rng(semilla);
    std::vector<Ventana> cand;
    const char* filtro = argc > 5 ? argv[5] : "todas";
    bool fs = !strcmp(filtro, "sep"), fn = !strcmp(filtro, "nosep");
    toda_ventana(c, [&](const Ventana& V, int) { if (V.pesosA() && !(fs && !V.sep()) && !(fn && V.sep())) cand.push_back(V); });
    std::shuffle(cand.begin(), cand.end(), rng);
    if ((int)cand.size() > nvent) cand.resize(nvent);
    int m = c - 3, np = c - 3;       // letras de D: 0..m-1; letra nueva n' = c-3
    long casos = 0, enExc = 0, caso1 = 0, caso2 = 0, conSigma = 0, sinCstar = 0, fallaSubida = 0, fallaTrans = 0, fallaOrden = 0, fallaSalida = 0, bien = 0;
    long sigmaFueraDeLasCuatro = 0;
    long bZmarca = 0, bZjunto = 0, bABjuntas = 0, bNuevaEnPareja = 0, bDconParejas = 0, bPHenPareja = 0, fallaLiteral = 0;
    Motor mo; Paso paso;
    for (auto& V : cand) {
        mo.pon_arriba(V); mo.pon_abajo(V);
        const Marcas& M = V.M;
        bool sep = V.sep();
        for (long it = 0; it < nD; it++) {
            // D al azar, con 0 a 3 parejas
            std::vector<int> pd(m); for (int i = 0; i < m; i++) pd[i] = i;
            std::shuffle(pd.begin(), pd.end(), rng);
            int nq = (int)(rng() % 4); if (2 * nq > m) nq = m / 2;
            std::vector<Mask> bl;
            for (int i = 0; i < nq; i++) bl.push_back((1u << pd[2 * i]) | (1u << pd[2 * i + 1]));
            for (int i = 2 * nq; i < m; i++) bl.push_back(1u << pd[i]);
            std::shuffle(bl.begin(), bl.end(), rng);
            int nb = (int)bl.size();
            Mask dblk[MAXL], dpre[MAXL + 2]; int posD[MAXL];
            for (int i = 0; i < nb; i++) dblk[i] = bl[i];
            prefijos(dblk, nb, m, dpre); lugares(dblk, nb, posD);
            casos++;
            bool dConParejas = nq > 0;
            int z = -1;
            if (sep) {
                if (en_excepcion(posD, m, M)) { enExc++; continue; }
                std::vector<int> zs;
                for (int w = M.a2; w <= M.b2 && w < m; w++) if (!entre_estricto(posD[w], posD[M.a1], posD[M.b1])) zs.push_back(w);
                z = zs[rng() % zs.size()];
                caso2++;
                if (z == M.a2 || z == M.b2) bZmarca++;
                if (posD[z] == posD[M.a1] || posD[z] == posD[M.b1]) bZjunto++;
                if (posD[M.a1] == posD[M.b1]) bABjuntas++;
            } else caso1++;
            // la lista D'
            std::vector<int> Dp;
            for (int i = 0; i < nb; i++) {
                if (pc(dblk[i]) == 1) { Dp.push_back(__builtin_ctz(dblk[i])); continue; }
                int a = __builtin_ctz(dblk[i]), b = 31 - __builtin_clz(dblk[i]);
                if (rng() & 1) std::swap(a, b);
                if (z >= 0 && (a == z || b == z)) {
                    int o = (a == z) ? b : a;       // la companera de z en el bloque
                    if (o == M.a1) { if (posD[M.b1] > posD[M.a1]) { a = z; b = o; } else { a = o; b = z; } }
                    else if (o == M.b1) { if (posD[M.a1] > posD[M.b1]) { a = z; b = o; } else { a = o; b = z; } }
                }
                Dp.push_back(a); Dp.push_back(b);
            }
            // el conjunto M: marcas menores que n', mas z
            Mask marcas = 0;
            for (int w : {M.p, M.h, M.r, M.s, M.a1, M.b1, M.a2, M.b2}) if (w < np) marcas |= 1u << w;
            if (z >= 0) marcas |= 1u << z;
            bool hallada = false; std::vector<Mask> Cstar; int sigma = -1;
            for (int intento = 0; intento < 2 && !hallada; intento++) {
                Mask Ms = marcas;
                if (intento == 1) {
                    if (sep || mo.nl == 0) break;
                    sigma = mo.libres[rng() % mo.nl]; Ms |= 1u << sigma; conSigma++;
                    bool cuatro = (M.a1 == M.p && M.a2 == M.h) || (M.a1 == M.h && M.a2 == M.p);
                    if (!cuatro) sigmaFueraDeLasCuatro++;
                }
                // rangos
                int rango[MAXL], letra[MAXL], k = 0;
                for (int w = 0; w < np; w++) if (Ms >> w & 1) { rango[w] = k; letra[k] = w; k++; }
                rango[np] = k; letra[k] = np; k++;
                Word W = make_word(k, {{rango[M.a1], rango[M.b1]}, {rango[M.a2], rango[M.b2]}});
                Marcas R = {rango[M.p], rango[M.h], rango[M.r], rango[M.s], rango[M.a1], rango[M.b1], rango[M.a2], rango[M.b2]};
                Mask pre[MAXL + 2]; Mask P = 0; pre[0] = 0; int t = 0;
                for (int w : Dp) if (Ms >> w & 1) { P |= 1u << rango[w]; pre[++t] = P; }
                paso.prepara(pre, k - 1, &W);
                int lib[1]; int nlib = 0; if (sigma >= 0) { lib[0] = rango[sigma]; nlib = 1; }
                paso.todas([&](const int* seq, int d) {
                    int pos[MAXL];
                    for (int i = 0; i < d; i++) for (Mask b = W.blk[seq[i]]; b; b &= b - 1) pos[__builtin_ctz(b)] = i;
                    if (!salidas(pos, R, lib, nlib)) return false;
                    Cstar.clear();
                    for (int i = 0; i < d; i++) { Mask ob = 0; for (Mask b = W.blk[seq[i]]; b; b &= b - 1) ob |= 1u << letra[__builtin_ctz(b)]; Cstar.push_back(ob); }
                    hallada = true; return true;
                });
                if (hallada) marcas = Ms;
            }
            if (!hallada) { sinCstar++; continue; }
            // subida: agrega las letras de D' fuera de M, una por vez (en orden al azar)
            std::vector<int> faltan; for (int w : Dp) if (!(marcas >> w & 1)) faltan.push_back(w);
            std::shuffle(faltan.begin(), faltan.end(), rng);
            Mask puestas = marcas; std::vector<Mask> arriba = Cstar; bool okSub = true;
            for (int w : faltan) {
                Mask Q = 0; for (int x : Dp) { if (x == w) break; if (puestas >> x & 1) Q |= 1u << x; }
                int nQ = pc(Q), nPuestas = pc(puestas);
                // prefijos de arriba
                std::vector<int> sirven;   // indices: cantidad de bloques del prefijo
                Mask acc = 0;
                if (nQ == 0) sirven.push_back(0);
                else if (nQ == nPuestas) sirven.push_back((int)arriba.size());
                else {
                    Mask g = 1u << np;
                    for (int j = 0; j <= (int)arriba.size(); j++) {
                        if (j > 0) acc |= arriba[j - 1];
                        if (pc(acc) == nQ && gale_le(Q, acc)) sirven.push_back(j);
                        else if (pc(acc) == nQ + 1 && gale_le(acc, Q | g)) sirven.push_back(j);
                    }
                }
                if (sirven.empty()) { okSub = false; break; }
                int j = sirven[rng() % sirven.size()];
                arriba.insert(arriba.begin() + j, 1u << w);
                puestas |= 1u << w;
            }
            if (!okSub) { fallaSubida++; continue; }
            // comprobaciones
            Mask cb[MAXL], cpre[MAXL + 2]; int cnb = (int)arriba.size();
            for (int i = 0; i < cnb; i++) cb[i] = arriba[i];
            prefijos(cb, cnb, c - 2, cpre);
            Mask lpre[MAXL + 2]; { Mask P = 0; lpre[0] = 0; int t = 0; for (int w : Dp) { P |= 1u << w; lpre[++t] = P; } }
            bool esDisp = (cnb == mo.Wa.nb);
            for (int i = 0; i < cnb && esDisp; i++) { bool es = false; for (int j = 0; j < mo.Wa.nb; j++) if (mo.Wa.blk[j] == cb[i]) es = true; if (!es) esDisp = false; }
            if (!esDisp || !transicion(lpre, m, cpre) || !transicion(dpre, m, cpre)) { fallaTrans++; continue; }
            int pos[MAXL]; lugares(cb, cnb, pos);
            if (!salidas(pos, M, mo.libres, mo.nl)) { fallaOrden++; continue; }
            if (!mo.tiene_cadena(cpre)) { fallaSalida++; continue; }
            {   // la misma transicion D -> C+, con la definicion literal
                LDisp LD, LC;
                for (int i = 0; i < nb; i++) { LBloque b; for (Mask x = dblk[i]; x; x &= x - 1) b.push_back(__builtin_ctz(x)); LD.push_back(b); }
                for (int i = 0; i < cnb; i++) { LBloque b; for (Mask x = cb[i]; x; x &= x - 1) b.push_back(__builtin_ctz(x)); LC.push_back(b); }
                if (!lit_transicion(LD, LC)) { fallaLiteral++; continue; }
            }
            bien++;
            if (M.b2 == np) bNuevaEnPareja++;
            if (dConParejas) bDconParejas++;
            if (M.a1 == M.p || M.a1 == M.h || M.a2 == M.p || M.a2 == M.h) bPHenPareja++;
        }
    }
    printf("subida: c=%d, %zu ventanas con los pesos de (a) (filtro %s), %ld D al azar por ventana, semilla %u\n", c, cand.size(), filtro, nD, semilla);
    printf("casos: %ld; en la excepcion (fuera del ambito): %ld; caso 1: %ld; caso 2: %ld\n", casos, enExc, caso1, caso2);
    printf("caso 1 que pidio sigma: %ld; de esos, fuera de las cuatro instancias: %ld\n", conSigma, sigmaFueraDeLasCuatro);
    printf("sin C* con salida: %ld; falla la subida: %ld; falla la transicion: %ld; C+ sin salida: %ld; C+ sin cadena: %ld\n", sinCstar, fallaSubida, fallaTrans, fallaOrden, fallaSalida);
    printf("falla la transicion literal: %ld\n", fallaLiteral);
    printf("cadenas armadas y comprobadas: %ld\n", bien);
    printf("bordes visitados: n' en la pareja pesada %ld; D con parejas %ld; p o h dentro de una pareja %ld\n", bNuevaEnPareja, bDconParejas, bPHenPareja);
    printf("bordes del caso 2: z igual a a2 o b2 %ld; z en un bloque con a1 o b1 %ld; a1 y b1 en el mismo bloque %ld\n", bZmarca, bZjunto, bABjuntas);
    printf(sinCstar + fallaSubida + fallaTrans + fallaOrden + fallaSalida + fallaLiteral + sigmaFueraDeLasCuatro == 0 ? "TODO BIEN\n" : "HAY FALLAS\n");
    return 0;
}
