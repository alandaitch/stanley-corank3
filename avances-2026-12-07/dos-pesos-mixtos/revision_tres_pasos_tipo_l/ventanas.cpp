// ventanas.cpp -- el Teorema M atacado de frente, en ventanas reales.
// No usa la prueba de la nota: decide "cerrada" por busqueda, en toda
// disposicion de W_{c-2} (sin el filtro del regimen), y busca para cada D
// una continuacion que no sea cerrada.
//
// Uso:
//   ventanas T c [mod res]            toda ventana de tipo L con dos parejas en W_{c-2}
//   ventanas A c filtro [mod res] [pares]   solo ventanas con los pesos de (a);
//                                     filtro: todas | sep | nosep | sepz
//   ventanas K c mod res              solo junta cerradas (toda ventana); no recorre D
//   ventanas Q c [mod res] [filtro]   solo junta cerradas, en las ventanas con los pesos de (a);
//                                     filtro: sep | nosep | sepz (separadas con b2 <= c-5)
//   ventanas M c nvent nD nT semilla filtro   muestra: ventanas al azar con los pesos de (a);
//                                     nD disposiciones D al azar y hasta nT por cerrada, hacia atras
//   ventanas S c [mod res] [z] [sp]   ventanas separadas con los pesos de (a): solo las D de la excepcion.
//                                     z: solo ventanas con b2 <= c-5. sp: solo D sin parejas.
//   ventanas L mod res                cruce literal de "cerrada" con c=9 (W_7 con 0, 1 o 2 parejas)
//
// Para cada D: muerta (sin continuacion), con salida S1-S3, con salida S4-S5,
// con cadena y sin salida, sin cadena. Ambito del Teorema M: parejas no
// separadas, o separadas y D fuera de la excepcion.
#include "ventana.h"
#include "literal.h"
#include <random>
#include <cctype>
#include <string>

struct ResD {
    long nD = 0, muertas = 0, conS123 = 0, conS45 = 0, cadenaSinSalida = 0, sinCadena = 0;
    long exc = 0, excMuertas = 0, excCadena = 0, excSinCadena = 0;
    long violM = 0, violP = 0, violPrueba = 0;
    void suma(const ResD& o) {
        nD += o.nD; muertas += o.muertas; conS123 += o.conS123; conS45 += o.conS45; cadenaSinSalida += o.cadenaSinSalida; sinCadena += o.sinCadena;
        exc += o.exc; excMuertas += o.excMuertas; excCadena += o.excCadena; excSinCadena += o.excSinCadena;
        violM += o.violM; violP += o.violP; violPrueba += o.violPrueba;
    }
};

static std::string primerViol, primerS45, primerExcCad, primerSinS6;
// D con cadena y sin continuacion con salida S1-S5 (ventanas con los pesos de (a));
// de esas, las que tienen una continuacion con la salida (S6) del revisor.
static long gCadSinSal = 0, gCadS6 = 0, gCerradasS6 = 0;
// Cerradas con continuacion B (fallas de dos pasos). D con continuacion y sin
// cadena; de esas, las que tienen una continuacion C con continuacion B.
static long gFallas2 = 0, gSinCad = 0, gSinCadDosPasos = 0;
static std::string primerSinCad, primerSinCadDos;

// Clasifica una D en la ventana del motor. Devuelve 0 muerta, 1 S123, 2 S45, 3 cadena sin salida, 4 sin cadena.
static int clasifica(Motor& mo, const Mask* blk, int nb, const Mask* pre, ResD& R) {
    const Ventana& V = mo.V;
    int m = V.c - 3;
    bool sep = V.sep(), pesos = V.pesosA();
    R.nD++;
    bool exc = false;
    if (sep) { int posD[MAXL]; lugares(blk, nb, posD); exc = en_excepcion(posD, m, V.M); }
    bool ambito = !sep || !exc;
    if (exc) R.exc++;
    mo.pasoDC.prepara(pre, m, &mo.Wa);
    auto anota = [&](const char* que) {
        if (primerViol.empty()) {
            char b[200]; V.texto(b); primerViol = std::string(que) + " en " + b + " D=";
            for (int i = 0; i < nb; i++) { char t[20]; if (pc(blk[i]) == 2) snprintf(t, 20, "[%d %d] ", __builtin_ctz(blk[i]), 31 - __builtin_clz(blk[i])); else snprintf(t, 20, "%d ", __builtin_ctz(blk[i])); primerViol += t; }
        }
    };
    if (!mo.pasoDC.existe()) {
        R.muertas++;
        if (exc) R.excMuertas++;
        if (ambito) { R.violP++; anota("LEMA P"); }
        return 0;
    }
    if (pesos) {
        if (mo.pasoDC.todas([&](const int* seq, int d) { return (mo.salidas_de(seq, d) & 7) != 0; })) { R.conS123++; if (exc) R.excCadena++; return 1; }
        if (mo.nl > 0 && mo.pasoDC.todas([&](const int* seq, int d) { return (mo.salidas_de(seq, d) & 24) != 0; })) {
            R.conS45++; if (exc) R.excCadena++;
            if (primerS45.empty()) { anota("ejemplo"); primerS45 = primerViol; primerViol.clear(); }
            return 2;
        }
    }
    int seqC[MAXL]; int dC = 0;
    bool cad = mo.K.empty() ? true : mo.pasoDC.todas([&](const int* seq, int d) { if (mo.es_cerrada(seq, d)) return false; dC = d; for (int i = 0; i < d; i++) seqC[i] = seq[i]; return true; });
    if (cad) {
        R.cadenaSinSalida++;
        if (exc) R.excCadena++;
        if (pesos) {
            gCadSinSal++;
            bool s6 = mo.nl >= 2 && mo.pasoDC.todas([&](const int* seq, int d) { return mo.salida6_de(seq, d); });
            if (s6) gCadS6++;
            else if (primerSinS6.empty()) { anota("ejemplo"); primerSinS6 = primerViol; primerViol.clear(); }
        }
        if (exc && pesos && dC > 0 && primerExcCad.empty()) {
            anota("ejemplo"); primerExcCad = primerViol + " C="; primerViol.clear();
            for (int i = 0; i < dC; i++) { char t[20]; Mask b = mo.Wa.blk[seqC[i]]; if (pc(b) == 2) snprintf(t, 20, "[%d %d] ", __builtin_ctz(b), 31 - __builtin_clz(b)); else snprintf(t, 20, "%d ", __builtin_ctz(b)); primerExcCad += t; }
        }
        if (ambito && pesos) { R.violPrueba++; anota("PRUEBA (cadena sin salida)"); }
        return 3;
    }
    R.sinCadena++;
    if (ambito) { R.violM++; anota("TEOREMA M"); } else R.excSinCadena++;
    {   // alguna continuacion C de D tiene continuacion B?
        long nCont = 0;
        bool dos = false;
        mo.pasoDC.todas([&](const int* seq, int d) {
            Mask cb[MAXL], cpre[MAXL + 2];
            for (int i = 0; i < d; i++) cb[i] = mo.Wa.blk[seq[i]];
            prefijos(cb, d, V.c - 2, cpre);
            nCont++;
            if (mo.tiene_continuacion(cpre)) dos = true;
            return false;
        });
        gSinCad++; if (dos) gSinCadDosPasos++;
        std::string* donde = dos ? &primerSinCadDos : &primerSinCad;
        if (donde->empty()) {
            char b[200]; V.texto(b); *donde = std::string(b) + " D=";
            for (int i = 0; i < nb; i++) { char t[20]; if (pc(blk[i]) == 2) snprintf(t, 20, "[%d %d] ", __builtin_ctz(blk[i]), 31 - __builtin_clz(blk[i])); else snprintf(t, 20, "%d ", __builtin_ctz(blk[i])); *donde += t; }
            char t[60]; snprintf(t, 60, "(%ld continuaciones)", nCont); *donde += t;
        }
    }
    return 4;
}

struct ResK { long cerradas = 0, violSalida = 0; };

// Junta las cerradas y mira el Lema de salida en cada una.
static ResK cerradas_y_salidas(Motor& mo) {
    ResK r;
    mo.junta_cerradas();
    r.cerradas = (long)mo.K.size();
    if (mo.V.pesosA()) {
        for (uint64_t code : mo.K) {
            int seq[MAXL]; uint64_t k = code;
            for (int i = mo.Wa.nb - 1; i >= 0; i--) { seq[i] = (int)(k & 15); k >>= 4; }
            if (mo.salidas_de(seq, mo.Wa.nb) != 0) r.violSalida++;
            if (mo.salida6_de(seq, mo.Wa.nb)) gCerradasS6++;
        }
    }
    // Cerradas con continuacion B: fallas de dos pasos.
    for (uint64_t code : mo.K) {
        Mask cb[MAXL], cpre[MAXL + 2];
        mo.bloques_de(code, cb); prefijos(cb, mo.Wa.nb, mo.V.c - 2, cpre);
        if (mo.tiene_continuacion(cpre)) gFallas2++;
    }
    return r;
}

static long pares_atras(Motor& mo) {
    long pares = 0;
    for (uint64_t code : mo.K) {
        Mask blk[MAXL], pre[MAXL + 2];
        mo.bloques_de(code, blk);
        prefijos(blk, mo.Wa.nb, mo.V.c - 2, pre);
        Atras at; at.corre(pre, mo.V.c - 3, true, [&](const Mask*, int, const Mask*) { pares++; });
    }
    return pares;
}

static void imprime_res(const char* titulo, const ResD& R) {
    printf("%s: D %ld | muertas %ld | con salida S1-S3 %ld | con salida solo S4-S5 %ld | con cadena y sin salida %ld | sin cadena %ld\n",
           titulo, R.nD, R.muertas, R.conS123, R.conS45, R.cadenaSinSalida, R.sinCadena);
    printf("   en la excepcion %ld: muertas %ld, con cadena %ld, con continuacion y sin cadena %ld\n", R.exc, R.excMuertas, R.excCadena, R.excSinCadena);
    printf("   violaciones: Teorema M %ld | Lema P %ld | paso de la prueba (cadena sin salida, en el ambito) %ld\n", R.violM, R.violP, R.violPrueba);
}

static void imprime_s6() {
    printf("salida (S6) del revisor: cerradas que la cumplen %ld | D con cadena y sin continuacion con S1-S5: %ld; de esas, con una continuacion con (S6): %ld\n", gCerradasS6, gCadSinSal, gCadS6);
    if (!primerSinS6.empty()) printf("primera D con cadena y sin continuacion con S1-S6: %s\n", primerSinS6.c_str());
    printf("cerradas con continuacion (fallas de dos pasos): %ld\n", gFallas2);
    printf("D con continuacion y sin cadena: %ld; de esas, con una continuacion C que tiene continuacion B: %ld\n", gSinCad, gSinCadDosPasos);
    if (!primerSinCad.empty()) printf("primera D con continuacion y sin cadena (ninguna C suya tiene continuacion): %s\n", primerSinCad.c_str());
    if (!primerSinCadDos.empty()) printf("primera D con continuacion, sin cadena y con dos pasos D -> C -> B: %s\n", primerSinCadDos.c_str());
}

static void modoTA(int c, bool soloA, const char* filtro, int mod, int res, bool pares, bool soloK) {
    Motor mo;
    long nvent = 0, npesos = 0, nsep = 0, conK = 0, totK = 0, violSal = 0, viol21 = 0, usadas = 0, totPares = 0, idx = 0;
    ResD T, Tsep, Tno;
    int arribaActual = -1;
    bool fs = !strcmp(filtro, "sep"), fn = !strcmp(filtro, "nosep"), fz = !strcmp(filtro, "sepz");
    toda_ventana(c, [&](const Ventana& V, int arriba) {
        nvent++;
        bool pa = V.pesosA();
        if (pa) { npesos++; if (V.sep()) nsep++; }
        if (soloA && !pa) return;
        if (fs && !V.sep()) return;
        if (fn && V.sep()) return;
        if (fz && !(V.sep() && V.M.b2 <= c - 5)) return;      // separadas con una letra de D mas pesada que b2
        long mi = idx++;
        if (mi % mod != res) return;
        usadas++;
        if (arriba != arribaActual) { mo.pon_arriba(V); arribaActual = arriba; }
        mo.pon_abajo(V);
        ResK rk = cerradas_y_salidas(mo);
        totK += rk.cerradas; violSal += rk.violSalida;
        if (rk.cerradas) conK++;
        if (rk.cerradas && !pa) viol21++;
        if (soloK) { if (rk.cerradas) { char b[200]; V.texto(b); printf("%s | pesos(a) %d sep %d gen %d | cerradas %ld\n", b, pa, V.sep(), V.genericas(), rk.cerradas); } return; }
        if (!soloA && rk.cerradas == 0) return;     // sin cerradas: cadena equivale a continuacion (Lema P, aparte)
        ResD R;
        TodaD td;
        td.corre(c - 3, true, [&](const Mask* blk, int nb, const Mask* pre) { clasifica(mo, blk, nb, pre, R); });
        long np = pares ? pares_atras(mo) : -1;
        if (np > 0) totPares += np;
        T.suma(R); (V.sep() ? Tsep : Tno).suma(R);
        char b[200]; V.texto(b);
        printf("%s | pesos(a) %d sep %d gen %d | cerradas %ld con salida %ld | pares %ld | D %ld muertas %ld S123 %ld S45 %ld cadSinSal %ld sinCad %ld | exc %ld excMuertas %ld excCad %ld excSinCad %ld | violM %ld violP %ld violPrueba %ld\n",
               b, pa, V.sep(), V.genericas(), rk.cerradas, rk.violSalida, np, R.nD, R.muertas, R.conS123, R.conS45, R.cadenaSinSalida, R.sinCadena, R.exc, R.excMuertas, R.excCadena, R.excSinCadena, R.violM, R.violP, R.violPrueba);
        fflush(stdout);
    });
    printf("--- c=%d, modo %s, filtro %s, parte %d de %d ---\n", c, soloK ? "K" : (soloA ? "A" : "T"), filtro, res, mod);
    printf("ventanas de tipo L con dos parejas en W_{c-2}: %ld; con los pesos de (a): %ld; de esas, separadas: %ld\n", nvent, npesos, nsep);
    printf("ventanas recorridas: %ld; con cerradas: %ld; cerradas: %ld\n", usadas, conK, totK);
    printf("cerradas con alguna salida (viola el Lema de salida): %ld\n", violSal);
    printf("ventanas sin los pesos de (a) y con cerradas (viola la Consecuencia 21): %ld\n", viol21);
    if (!soloK) {
        if (pares) printf("pares (C,D) con C cerrada y D -> C: %ld\n", totPares);
        imprime_res("total", T); imprime_res("no separadas", Tno); imprime_res("separadas", Tsep);
        if (!primerViol.empty()) printf("PRIMERA VIOLACION: %s\n", primerViol.c_str());
        if (!primerS45.empty()) printf("primera D sin continuacion con S1-S3 (pide S4 o S5): %s\n", primerS45.c_str());
        if (!primerExcCad.empty()) printf("primera D de la excepcion con cadena y sin ninguna continuacion con salida: %s\n", primerExcCad.c_str());
        printf(T.violM == 0 && T.violP == 0 && violSal == 0 && viol21 == 0 ? "SIN VIOLACIONES\n" : "HAY VIOLACIONES\n");
    }
    imprime_s6();
    printf("evaluaciones: cadena %ld, viva %ld\n", mo.evalCadena, mo.evalViva);
}

// --- ventanas separadas con los pesos de (a): solo las D de la excepcion ---
static void modoS(int c, int mod, int res, bool soloZ, bool sinParejas) {
    Motor mo; long usadas = 0, idx = 0, totK = 0, violSal = 0; ResD T; int arribaActual = -1;
    int m = c - 3;
    toda_ventana(c, [&](const Ventana& V, int arriba) {
        if (!V.pesosA() || !V.sep()) return;
        if (soloZ && V.M.b2 > c - 5) return;        // pide una letra de D mas pesada que b2
        long mi = idx++;
        if (mi % mod != res) return;
        usadas++;
        if (arriba != arribaActual) { mo.pon_arriba(V); arribaActual = arriba; }
        mo.pon_abajo(V);
        ResK rk = cerradas_y_salidas(mo);
        totK += rk.cerradas; violSal += rk.violSalida;
        ResD R; TodaD td;
        long antesSin = gCadSinSal, antesS6 = gCadS6, antesDos = gSinCadDosPasos;
        td.corre(m, !sinParejas, [&](const Mask* blk, int nb, const Mask* pre) {
            int posD[MAXL]; lugares(blk, nb, posD);
            if (!en_excepcion(posD, m, V.M)) return;
            clasifica(mo, blk, nb, pre, R);
        });
        T.suma(R);
        char b[200]; V.texto(b);
        printf("%s | gen %d | cerradas %ld con salida %ld | D de la excepcion %ld muertas %ld S123 %ld S45 %ld cadSinSal %ld (con S6 %ld) sinCad %ld (con dos pasos %ld)\n",
               b, V.genericas(), rk.cerradas, rk.violSalida, R.nD, R.muertas, R.conS123, R.conS45, gCadSinSal - antesSin, gCadS6 - antesS6, R.sinCadena, gSinCadDosPasos - antesDos);
        fflush(stdout);
    });
    printf("--- c=%d, modo S (separadas%s, solo D de la excepcion%s), parte %d de %d ---\n", c, soloZ ? " con b2 <= c-5" : "", sinParejas ? " y sin parejas" : "", res, mod);
    printf("ventanas separadas con los pesos de (a): %ld; recorridas: %ld; cerradas: %ld; cerradas con alguna salida: %ld\n", idx, usadas, totK, violSal);
    imprime_res("D de la excepcion", T);
    if (!primerExcCad.empty()) printf("primera D de la excepcion con cadena y sin ninguna continuacion con salida: %s\n", primerExcCad.c_str());
    imprime_s6();
    printf(T.sinCadena == 0 && violSal == 0 ? "NINGUNA D CON CONTINUACION Y SIN CADENA\n" : "HAY D CON CONTINUACION Y SIN CADENA\n");
}

// --- muestra con c grande ---
static bool atras_azar(const Mask* Cpre, int m, std::mt19937& rng, Mask P, int t, Mask* blk, Mask* pre, int& nb, int pParejas) {
    if (t == m) return true;
    Mask g = 1u << m;
    auto servido = [&](Mask Q, int tt) {
        if (tt > m - 1) return true;
        if (Cpre[tt] != INV && gale_le(Q, Cpre[tt])) return true;
        if (Cpre[tt + 1] != INV && gale_le(Cpre[tt + 1], Q | g)) return true;
        return false;
    };
    std::vector<Mask> hijos;
    Mask rem = ((1u << m) - 1) & ~P;
    bool quiereParejas = (int)(rng() % 100) < pParejas;
    for (Mask r = rem; r; r &= r - 1) { Mask b = r & (~r + 1); if (servido(P | b, t + 1)) hijos.push_back(b); }
    std::vector<Mask> hp;
    if (t + 2 <= m) for (Mask r = rem; r; r &= r - 1) { Mask a = r & (~r + 1); for (Mask r2 = r & (r - 1); r2; r2 &= r2 - 1) { Mask b = r2 & (~r2 + 1); if (servido(P | a | b, t + 2)) hp.push_back(a | b); } }
    std::shuffle(hijos.begin(), hijos.end(), rng); std::shuffle(hp.begin(), hp.end(), rng);
    std::vector<Mask> orden;
    if (quiereParejas) { orden = hp; orden.insert(orden.end(), hijos.begin(), hijos.end()); }
    else { orden = hijos; orden.insert(orden.end(), hp.begin(), hp.end()); }
    for (Mask b : orden) {
        int sz = pc(b);
        blk[nb++] = b; if (sz == 2) pre[t + 1] = INV; pre[t + sz] = P | b;
        if (atras_azar(Cpre, m, rng, P | b, t + sz, blk, pre, nb, pParejas)) return true;
        nb--;
    }
    return false;
}

static void modoM(int c, int nvent, long nD, long nT, unsigned semilla, const char* filtro) {
    std::mt19937 rng(semilla);
    bool fs = !strcmp(filtro, "sep"), fn = !strcmp(filtro, "nosep"), fz = !strcmp(filtro, "sepz");
    std::vector<Ventana> cand;
    toda_ventana(c, [&](const Ventana& V, int) {
        if (!V.pesosA()) return;
        if (fs && !V.sep()) return;
        if (fn && V.sep()) return;
        if (fz && !(V.sep() && V.M.b2 <= c - 5)) return;      // separadas con una letra de D mas pesada que b2
        cand.push_back(V);
    });
    printf("ventanas candidatas (pesos de (a), filtro %s): %zu\n", filtro, cand.size());
    std::shuffle(cand.begin(), cand.end(), rng);
    if ((int)cand.size() > nvent) cand.resize(nvent);
    Motor mo; ResD T, Tsep, Tno, Taz, Tat;
    long totK = 0, violSal = 0, conK = 0;
    int m = c - 3;
    for (auto& V : cand) {
        mo.pon_arriba(V); mo.pon_abajo(V);
        ResK rk = cerradas_y_salidas(mo);
        totK += rk.cerradas; violSal += rk.violSalida; if (rk.cerradas) conK++;
        ResD R, Raz, Rat;
        // D al azar
        for (long it = 0; it < nD; it++) {
            std::vector<int> pd(m); for (int i = 0; i < m; i++) pd[i] = i;
            std::shuffle(pd.begin(), pd.end(), rng);
            int nq = (int)(rng() % 4); if (2 * nq > m) nq = m / 2;
            std::vector<Mask> bl;
            for (int i = 0; i < nq; i++) bl.push_back((1u << pd[2 * i]) | (1u << pd[2 * i + 1]));
            for (int i = 2 * nq; i < m; i++) bl.push_back(1u << pd[i]);
            std::shuffle(bl.begin(), bl.end(), rng);
            Mask blk[MAXL], pre[MAXL + 2]; int nb = (int)bl.size();
            for (int i = 0; i < nb; i++) blk[i] = bl[i];
            prefijos(blk, nb, m, pre);
            clasifica(mo, blk, nb, pre, Raz);
        }
        // D hacia atras desde cada cerrada
        for (uint64_t code : mo.K) {
            Mask cb[MAXL], cpre[MAXL + 2];
            mo.bloques_de(code, cb); prefijos(cb, mo.Wa.nb, c - 2, cpre);
            for (long it = 0; it < nT; it++) {
                Mask blk[MAXL], pre[MAXL + 2]; int nb = 0; pre[0] = 0;
                for (int t = 1; t <= m; t++) pre[t] = INV;
                if (!atras_azar(cpre, m, rng, 0, 0, blk, pre, nb, (int)(it % 3) * 40)) break;
                // pre queda bien: cada nivel escribe sus entradas
                Mask pre2[MAXL + 2]; prefijos(blk, nb, m, pre2);
                clasifica(mo, blk, nb, pre2, Rat);
            }
        }
        R.suma(Raz); R.suma(Rat); Taz.suma(Raz); Tat.suma(Rat);
        T.suma(R); (V.sep() ? Tsep : Tno).suma(R);
        char b[200]; V.texto(b);
        printf("%s | sep %d gen %d | cerradas %ld con salida %ld | D %ld muertas %ld S123 %ld S45 %ld cadSinSal %ld sinCad %ld | exc %ld excMuertas %ld excCad %ld excSinCad %ld | violM %ld violP %ld violPrueba %ld\n",
               b, V.sep(), V.genericas(), rk.cerradas, rk.violSalida, R.nD, R.muertas, R.conS123, R.conS45, R.cadenaSinSalida, R.sinCadena, R.exc, R.excMuertas, R.excCadena, R.excSinCadena, R.violM, R.violP, R.violPrueba);
        fflush(stdout);
    }
    printf("--- muestra c=%d, %zu ventanas, %ld D al azar y hasta %ld por cerrada, semilla %u, filtro %s ---\n", c, cand.size(), nD, nT, semilla, filtro);
    printf("ventanas con cerradas: %ld; cerradas: %ld; cerradas con alguna salida: %ld\n", conK, totK, violSal);
    imprime_res("total", T); imprime_res("D al azar", Taz); imprime_res("D hacia atras desde una cerrada", Tat);
    imprime_res("no separadas", Tno); imprime_res("separadas", Tsep);
    if (!primerViol.empty()) printf("PRIMERA VIOLACION: %s\n", primerViol.c_str());
    if (!primerS45.empty()) printf("primera D sin continuacion con S1-S3 (pide S4 o S5): %s\n", primerS45.c_str());
    if (!primerExcCad.empty()) printf("primera D de la excepcion con cadena y sin ninguna continuacion con salida: %s\n", primerExcCad.c_str());
    imprime_s6();
    printf(T.violM == 0 && T.violP == 0 && violSal == 0 ? "SIN VIOLACIONES\n" : "HAY VIOLACIONES\n");
}

// --- cruce literal de "cerrada": c=9, W_7 sin parejas ---
static LDisp lit_de(const Mask* blk, int nb) {
    LDisp D; for (int i = 0; i < nb; i++) { LBloque b; for (Mask x = blk[i]; x; x &= x - 1) b.push_back(__builtin_ctz(x)); D.push_back(b); }
    return D;
}
static void modoL(int mod, int res) {
    int c = 9; long idx = 0, vent = 0, dif = 0, totC = 0, totCerr = 0;
    Motor mo;
    for (int p = 0; p < 4; p++) for (int tipo = 0; tipo < 3; tipo++) {
        if (idx++ % mod != res) continue;
        Ventana V; V.c = c; V.u = 0; V.v = 1; V.x = 2; V.y = 3; V.M = {p, 4, 5, 6, 0, 0, 0, 0};
        mo.pon_arriba(V);
        // W_7: sin parejas, una pareja {0,6}, o las parejas {0,5},{1,6}
        std::vector<std::pair<int, int>> pa;
        if (tipo == 1) pa = {{0, 6}};
        if (tipo == 2) pa = {{0, 5}, {1, 6}};
        mo.Wa = make_word(7, pa);
        // literal: vivas de W_8
        LDisp BB = lit_de(mo.Wb.blk, mo.Wb.nb), EE = lit_de(mo.Wc.blk, mo.Wc.nb), CC = lit_de(mo.Wa.blk, mo.Wa.nb);
        std::vector<LDisp> vivas;
        lit_toda(BB, [&](const LDisp& B) {
            bool v = false;
            std::vector<int> ix(EE.size()); for (size_t i = 0; i < ix.size(); i++) ix[i] = (int)i;
            LDisp E(EE.size());
            do { for (size_t i = 0; i < ix.size(); i++) E[i] = EE[ix[i]]; if (lit_transicion(B, E)) { v = true; break; } } while (std::next_permutation(ix.begin(), ix.end()));
            if (v) vivas.push_back(B);
        });
        long cerrLit = 0, cerrMio = 0;
        toda_disposicion(mo.Wa, [&](const Mask* blk, int nb, const Mask* pre, const int*) {
            LDisp C = lit_de(blk, nb);
            bool cadLit = false;
            for (auto& B : vivas) if (lit_transicion(C, B)) { cadLit = true; break; }
            bool cadMio = mo.tiene_cadena(pre);
            totC++;
            if (!cadLit) cerrLit++;
            if (!cadMio) cerrMio++;
            if (cadLit != cadMio) dif++;
        });
        vent++; totCerr += cerrLit;
        printf("c=9 p=%d W_7 tipo %d: vivas de W_8 %zu de 720; cerradas literal %ld, nucleo %ld\n", p, tipo, vivas.size(), cerrLit, cerrMio);
        fflush(stdout);
    }
    printf("ventanas %ld, disposiciones %ld, cerradas %ld, diferencias %ld\n", vent, totC, totCerr, dif);
    printf(dif == 0 ? "SIN DIFERENCIAS\n" : "HAY DIFERENCIAS\n");
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "uso: ver el encabezado\n"); return 2; }
    char modo = argv[1][0];
    if (modo == 'T' || modo == 'K') {
        int c = atoi(argv[2]); int mod = argc > 4 ? atoi(argv[3]) : 1, res = argc > 4 ? atoi(argv[4]) : 0;
        modoTA(c, false, "todas", mod, res, true, modo == 'K');
    } else if (modo == 'S') {
        int c = atoi(argv[2]); int mod = 1, res = 0; bool soloZ = false, sinPar = false;
        if (argc > 4 && isdigit((unsigned char)argv[3][0])) { mod = atoi(argv[3]); res = atoi(argv[4]); }
        for (int i = 3; i < argc; i++) { if (!strcmp(argv[i], "z")) soloZ = true; if (!strcmp(argv[i], "sp")) sinPar = true; }
        modoS(c, mod, res, soloZ, sinPar);
    } else if (modo == 'Q') {
        int c = atoi(argv[2]); int mod = 1, res = 0; const char* filtro = "todas";
        if (argc > 4 && isdigit((unsigned char)argv[3][0])) { mod = atoi(argv[3]); res = atoi(argv[4]); }
        for (int i = 3; i < argc; i++) if (!strcmp(argv[i], "sep") || !strcmp(argv[i], "nosep") || !strcmp(argv[i], "sepz")) filtro = argv[i];
        modoTA(c, true, filtro, mod, res, false, true);
    } else if (modo == 'A') {
        int c = atoi(argv[2]); const char* filtro = argc > 3 ? argv[3] : "todas";
        int mod = argc > 5 ? atoi(argv[4]) : 1, res = argc > 5 ? atoi(argv[5]) : 0;
        bool pares = argc > 6 && !strcmp(argv[6], "pares");
        modoTA(c, true, filtro, mod, res, pares, false);
    } else if (modo == 'M') {
        modoM(atoi(argv[2]), atoi(argv[3]), atol(argv[4]), atol(argv[5]), (unsigned)atoi(argv[6]), argc > 7 ? argv[7] : "todas");
    } else if (modo == 'L') {
        modoL(atoi(argv[2]), atoi(argv[3]));
    }
    return 0;
}
