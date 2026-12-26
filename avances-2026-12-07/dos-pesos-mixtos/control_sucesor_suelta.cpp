// Control de ONCE_PUNTOS_POR_CAPAS.md, §7. Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Enunciado que se intentó: «si la palabra nueva tiene una letra suelta, toda disposición de la
// palabra vieja tiene continuación (transición de un lado)».
// Palabra vieja: letras 0..c-2, con un emparejamiento parcial. Palabra nueva: letras 0..c-1.
// La letra pesada de la palabra nueva es g = c-1.
// Un caso es una terna (emparejamiento viejo, emparejamiento nuevo, disposición de la vieja).
// Los dos emparejamientos deben ser compatibles: las ternas {x, y, c-1} del viejo y {x, y, c}
// del nuevo no comparten dos puntos. El programa recorre todos los casos con un c dado.
// Cuenta los casos sin continuación según las letras sueltas de la palabra nueva.
//
// Compilar: c++ -O2 -std=c++17 -pthread -o control_sucesor_suelta control_sucesor_suelta.cpp
//   (incluye control_capas_cuatro.cpp; debe estar en la misma carpeta)
// Uso: ./control_sucesor_suelta c hilos        con c de 3 a 8.
// Líneas de salida:
//   SUELTAS: casos y casos sin continuación, por cantidad de letras sueltas de la palabra nueva.
//   LETRA x: lo mismo, entre los casos con la letra x suelta en la palabra nueva.
//   MENOR x: lo mismo, entre los casos cuya letra suelta más liviana es x.

#define main main_capas_cuatro
#include "control_capas_cuatro.cpp"
#undef main

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "uso: control_sucesor_suelta c hilos\n");
        return 1;
    }
    int c = atoi(argv[1]);
    HILOS = atoi(argv[2]);
    C = c;
    MT = 0;
    NM = 1 << C;
    for (int x = 0; x < 16; x++)
        for (int y = 0; y < 16; y++) pid_[x][y] = 63;
    sI.assign((size_t)NM * NM, 0);
    sII.assign((size_t)NM * NM, 0);
    for (u32 P = 0; P < (u32)NM; P++)
        for (u32 V = 0; V < (u32)NM; V++) {
            int kp = __builtin_popcount(P), kv = __builtin_popcount(V);
            if (kv == kp) {
                bool bien = true;
                for (int w = 0; w < C && bien; w++)
                    if (__builtin_popcount(P >> w) > __builtin_popcount(V >> w)) bien = false;
                sI[(size_t)P * NM + V] = bien;
            } else if (kv == kp + 1) {
                bool bien = true;
                for (int w = 0; w < C && bien; w++)
                    if (__builtin_popcount(V >> w) > __builtin_popcount(P >> w) + 1) bien = false;
                sII[(size_t)P * NM + V] = bien;
            }
        }
    EMP.resize(C + 1);
    for (int n = C - 1; n <= C; n++) {
        vector<pair<int, int>> act;
        vector<char> usado(n, 0);
        rec_emp(0, n, act, usado, EMP[n], n == C - 1);
    }
    const vector<Emp> &viejos = EMP[C - 1], &nuevos = EMP[C];
    struct Cuenta {
        long casos[13], fallas[13], lc[13], lf[13], mc[13], mf[13];
    };
    vector<Cuenta> cu(HILOS);
    for (auto &a : cu) memset(&a, 0, sizeof(a));
    mutex mu;
    int impresas = 0;
    atomic<int> sig(0);
    vector<thread> hs;
    for (int h = 0; h < HILOS; h++)
        hs.emplace_back([&, h]() {
            Sucesor suc;
            while (true) {
                int i = sig++;
                if (i >= (int)viejos.size()) break;
                const Emp &v = viejos[i];
                for (size_t j = 0; j < nuevos.size(); j++) {
                    const Emp &nv = nuevos[j];
                    if (!geom2(v, C - 1, nv, C)) continue;
                    u32 enpar = 0;
                    for (auto &p : nv.pares) enpar |= 1u << p.first | 1u << p.second;
                    u32 sueltas = ((1u << C) - 1) & ~enpar;
                    int ns = __builtin_popcount(sueltas);
                    int menor = ns ? __builtin_ctz(sueltas) : 12;
                    for (size_t d = 0; d < v.disps.size(); d++) {
                        bool falla = !suc.hay(nv, v.disps[d].porTam);
                        cu[h].casos[ns]++;
                        cu[h].mc[menor]++;
                        for (int x = 0; x < C; x++)
                            if (sueltas >> x & 1) cu[h].lc[x]++;
                        if (!falla) continue;
                        cu[h].fallas[ns]++;
                        cu[h].mf[menor]++;
                        for (int x = 0; x < C; x++)
                            if (sueltas >> x & 1) cu[h].lf[x]++;
                        if (ns > 0) {
                            lock_guard<mutex> g(mu);
                            if (impresas < 6) {
                                impresas++;
                                printf("EJEMPLO c=%d prefijos de la disposición vieja (máscaras):", C);
                                for (int k = 0; k < v.disps[d].nc; k++) printf(" %03x", v.disps[d].cortes[k]);
                                printf(" | parejas viejas:");
                                for (auto &p : v.pares) printf(" %d%d", p.first, p.second);
                                printf(" | parejas nuevas:");
                                for (auto &p : nv.pares) printf(" %d%d", p.first, p.second);
                                printf("\n");
                                fflush(stdout);
                            }
                        }
                    }
                }
            }
        });
    for (auto &t : hs) t.join();
    Cuenta T;
    memset(&T, 0, sizeof(T));
    for (auto &a : cu)
        for (int s = 0; s < 13; s++) {
            T.casos[s] += a.casos[s], T.fallas[s] += a.fallas[s];
            T.lc[s] += a.lc[s], T.lf[s] += a.lf[s], T.mc[s] += a.mc[s], T.mf[s] += a.mf[s];
        }
    printf("SUELTAS c=%d (cantidad: casos, sin continuación):", C);
    for (int s = 0; s <= C; s++)
        if (T.casos[s]) printf(" %d: %ld, %ld;", s, T.casos[s], T.fallas[s]);
    printf("\nLETRA c=%d (letra suelta: casos, sin continuación):", C);
    for (int x = 0; x < C; x++) printf(" %d: %ld, %ld;", x, T.lc[x], T.lf[x]);
    printf("\nMENOR c=%d (letra suelta más liviana: casos, sin continuación):", C);
    for (int x = 0; x < C; x++)
        if (T.mc[x]) printf(" %d: %ld, %ld;", x, T.mc[x], T.mf[x]);
    printf("\n");
    return 0;
}
