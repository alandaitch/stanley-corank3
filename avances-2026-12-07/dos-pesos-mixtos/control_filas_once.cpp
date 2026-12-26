// Control de ONCE_PUNTOS_POR_CAPAS.md, §5. Ningún humano revisó este archivo.
// Comprueba casos. No prueba ningún enunciado general.
//
// Lee la lista de sistemas malos mínimos de 11 puntos (orden puro, pila de un lado).
// Una fila es un sistema de 10 puntos. Una cima es el conjunto de parejas de la palabra de arriba.
// Una cima es mala sobre una fila si la fila con esa cima es un sistema malo mínimo.
//
// Parte A. Cimas malas por fila: cuántas hay, qué parejas comparten, si hay dos disjuntas.
// Parte B. Criticidad con 12 puntos y primer prefijo malo de 11 puntos.
//   Sea U malo mínimo de 11 puntos, z un punto de U y nu un emparejamiento perfecto de los otros
//   10 puntos, sin pares de U. S = U más el punto 11 con las ternas {x, y, 11}, {x, y} en nu.
//   S sin z es la fila (U sin z) con la cima nu. Como U sin z es bueno, S sin z es malo si y solo
//   si esa cima es mala sobre esa fila. Si nu no es perfecto en los otros 10 puntos, S sin z tiene
//   la cima incompleta y es bueno: ningún sistema malo mínimo de 11 puntos tiene la cima incompleta.
//   El programa busca (U, z, nu) con S sin z malo. nu no puede usar las parejas de z en U.
// Parte C. Criticidad con 12 puntos y primer prefijo malo U de 7 o de 9 puntos.
//   Sea S de 12 puntos con primer prefijo malo U de k puntos, y z un punto de U. Si S sin z es
//   malo, es malo mínimo de 11 puntos (ONCE_PUNTOS_POR_CAPAS.md, §5, Lema R). Sea V = S sin z.
//   Los k-1 puntos más livianos de V forman U sin z. Las parejas de z en U no pueden ser pares
//   de una terna de V. El programa busca (V, U, z) así: V en la lista de 11 puntos, U en la lista
//   de k puntos, (U sin z) igual al prefijo de k-1 puntos de V, y las parejas de z libres en V.
//
// Compilar: c++ -O2 -std=c++17 -pthread -o control_filas_once control_filas_once.cpp
//   (incluye control_listas_once.cpp; debe estar en la misma carpeta)
// Uso: ./control_filas_once minimos11.bin [min7 min9]
//   minimos11.bin: la salida binaria de control_capas_cuatro con N = 11. Tarda 2 minutos y usa 2 GB.
//   min7, min9: archivos con líneas "MINIMO t1 t2 ..." de los malos mínimos de 7 y de 9 puntos.
//   Sin ellos no corre la parte C.

#include <map>
#define main main_listas
#include "control_listas_once.cpp"
#undef main

struct Fila {
    Sis fila, cima;
    bool operator<(const Fila &o) const { return fila < o.fila; }
};

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "uso: control_filas_once minimos11.bin\n");
        return 1;
    }
    NTR = 0;
    for (int c = 2; c < 11; c++)
        for (int a = 0; a < c; a++)
            for (int b = a + 1; b < c; b++) {
                tid[a][b][c] = NTR;
                tr_de[NTR][0] = a, tr_de[NTR][1] = b, tr_de[NTR][2] = c;
                NTR++;
            }
    C = 10;
    MT = 7;
    NM = 1 << C;
    for (int x = 0; x < 16; x++)
        for (int y = 0; y < 16; y++) pid_[x][y] = 63;
    int np = 0;
    for (int x = 0; x < MT; x++)
        for (int y = x + 1; y < MT; y++) pid_[x][y] = pid_[y][x] = np++;
    EMP.assign(C + 1, {});
    for (int k = 7; k <= C; k++) {
        vector<pair<int, int>> act;
        vector<char> usado(k, 0);
        rec_emp(0, k, act, usado, EMP[k], false);
    }
    vector<array<int, 3>> todas;
    for (int a = 0; a < MT; a++)
        for (int b = a + 1; b < MT; b++)
            for (int c = b + 1; c < MT; c++) todas.push_back({a, b, c});
    vector<array<int, 3>> act;
    BASES.clear();
    rec_base(0, todas, act, 0);
    vector<Fila> v;
    {
        FILE *f = fopen(argv[1], "rb");
        if (!f) {
            fprintf(stderr, "no abre %s\n", argv[1]);
            return 1;
        }
        u32 reg[5];
        while (fread(reg, sizeof(u32), 5, f) == 5) {
            Fila x;
            x.fila = {{0, 0, 0}};
            x.cima = {{0, 0, 0}};
            for (auto &t : BASES[reg[0]].ternas) pon(x.fila, t[0], t[1], t[2]);
            for (int k = 0; k < 3; k++)
                for (auto &p : EMP[7 + k][reg[1 + k]].pares) pon(x.fila, p.first, p.second, 7 + k);
            for (auto &p : EMP[10][reg[4]].pares) pon(x.cima, p.first, p.second, 10);
            v.push_back(x);
        }
        fclose(f);
    }
    sort(v.begin(), v.end());

    // Parte A
    long por_cantidad[64] = {0}, por_comunes[8] = {0}, filas = 0, max_cimas = 0, disjuntas = 0, pares_de_cimas = 0;
    long comun_con_9 = 0, companero_de_9[11] = {0};
    for (size_t i = 0; i < v.size();) {
        size_t j = i;
        Sis y = v[i].cima;
        while (j < v.size() && v[j].fila == v[i].fila) {
            for (int k = 0; k < 3; k++) y.m[k] &= v[j].cima.m[k];
            for (auto &t : ternas_de(v[j].cima))
                if (t[1] == 9) companero_de_9[t[0]]++;
            j++;
        }
        for (size_t a = i; a < j; a++)
            for (size_t b = a + 1; b < j; b++) {
                pares_de_cimas++;
                if (!((v[a].cima.m[0] & v[b].cima.m[0]) | (v[a].cima.m[1] & v[b].cima.m[1]) | (v[a].cima.m[2] & v[b].cima.m[2])))
                    disjuntas++;
            }
        long cant = j - i;
        auto com = ternas_de(y);
        filas++;
        max_cimas = max(max_cimas, cant);
        por_cantidad[min(cant, 63L)]++;
        if (cant > 1) por_comunes[min((int)com.size(), 7)]++;
        bool con9 = false;
        for (auto &t : com)
            if (t[1] == 9) con9 = true;
        if (con9) comun_con_9++;
        i = j;
    }
    printf("A sistemas_malos_minimos=%zu filas_con_cima_mala=%ld maximo_de_cimas_malas_por_fila=%ld\n", v.size(), filas, max_cimas);
    printf("A filas por cantidad de cimas malas:");
    for (int c = 0; c < 64; c++)
        if (por_cantidad[c]) printf(" %d: %ld;", c, por_cantidad[c]);
    printf("\nA pares de cimas malas de una misma fila: %ld; sin ninguna pareja en comun: %ld\n", pares_de_cimas, disjuntas);
    printf("A filas con dos cimas malas o mas, por cantidad de parejas comunes a todas:");
    for (int c = 0; c < 8; c++)
        if (por_comunes[c] || c == 0) printf(" %d: %ld;", c, por_comunes[c]);
    printf("\nA filas donde alguna pareja comun a todas las cimas malas tiene la letra 9: %ld\n", comun_con_9);
    printf("A sistemas malos minimos por el punto x de la terna {x, 9, 10}:");
    for (int x = 0; x < 9; x++) printf(" %d: %ld;", x, companero_de_9[x]);
    printf("\n");

    // Parte B
    long consultas[11] = {0}, fila_mala[11] = {0}, cimas_vistas[11] = {0}, fallas[11] = {0};
    for (size_t i = 0; i < v.size(); i++) {
        Sis U;
        for (int k = 0; k < 3; k++) U.m[k] = v[i].fila.m[k] | v[i].cima.m[k];
        auto ts = ternas_de(U);
        for (int z = 0; z <= 10; z++) {
            consultas[z]++;
            Sis R = quita(U, z);
            Sis L = {{0, 0, 0}};
            for (auto &t : ts) {
                if (t[0] != z && t[1] != z && t[2] != z) continue;
                int o[2], no = 0;
                for (int k = 0; k < 3; k++)
                    if (t[k] != z) o[no++] = t[k] > z ? t[k] - 1 : t[k];
                pon(L, min(o[0], o[1]), max(o[0], o[1]), 10);
            }
            Fila clave;
            clave.fila = R;
            clave.cima = {{0, 0, 0}};
            auto rango = equal_range(v.begin(), v.end(), clave);
            if (rango.first == rango.second) continue;
            fila_mala[z]++;
            for (auto it = rango.first; it != rango.second; ++it) {
                cimas_vistas[z]++;
                if ((it->cima.m[0] & L.m[0]) | (it->cima.m[1] & L.m[1]) | (it->cima.m[2] & L.m[2])) continue;
                fallas[z]++;
                if (fallas[z] <= 3) {
                    printf("FALLA z=%d U:", z);
                    for (auto &t : ts) printf(" %x%x%x", t[0], t[1], t[2]);
                    printf(" | cima nueva, con los rotulos de U sin z:");
                    for (auto &t : ternas_de(it->cima)) printf(" %x%x", t[0], t[1]);
                    printf("\n");
                }
            }
        }
    }
    long tc = 0, tf = 0;
    for (int z = 0; z <= 10; z++) {
        printf("B z=%d pares_(U,z)=%ld con_(U_sin_z)_fila_con_cima_mala=%ld cimas_malas_sobre_esa_fila=%ld compatibles_con_U=%ld\n", z,
               consultas[z], fila_mala[z], cimas_vistas[z], fallas[z]);
        tc += consultas[z], tf += fallas[z];
    }
    printf("B total pares_(U,z)=%ld sistemas_de_12_puntos_con_S_sin_z_malo=%ld\n", tc, tf);

    // Parte C
    for (int paso = 0; paso < 2 && argc >= 4; paso++) {
        int k = paso == 0 ? 7 : 9;
        vector<Sis> us;
        {
            FILE *f = fopen(argv[2 + paso], "r");
            if (!f) {
                fprintf(stderr, "no abre %s\n", argv[2 + paso]);
                return 1;
            }
            char linea[4096];
            while (fgets(linea, sizeof(linea), f))
                if (strncmp(linea, "MINIMO", 6) == 0) us.push_back(lee_linea(linea + 6));
            fclose(f);
        }
        // tabla: (U sin z) -> parejas de z en U, con los rótulos de U sin z. Bit 8a + b para la pareja {a, b}.
        map<Sis, vector<u64>> tabla;
        long claves = 0;
        for (auto &U : us)
            for (int z = 0; z < k; z++) {
                u64 L = 0;
                for (auto &t : ternas_de(U)) {
                    if (t[0] != z && t[1] != z && t[2] != z) continue;
                    int o[2], no = 0;
                    for (int q = 0; q < 3; q++)
                        if (t[q] != z) o[no++] = t[q] > z ? t[q] - 1 : t[q];
                    L |= 1ull << (8 * min(o[0], o[1]) + max(o[0], o[1]));
                }
                tabla[quita(U, z)].push_back(L);
                claves++;
            }
        long con_prefijo = 0, candidatos = 0, compatibles = 0;
        for (size_t i = 0; i < v.size(); i++) {
            Sis V;
            for (int q = 0; q < 3; q++) V.m[q] = v[i].fila.m[q] | v[i].cima.m[q];
            Sis pref = {{0, 0, 0}};
            u64 cubiertas = 0;
            auto ts = ternas_de(V);
            for (auto &t : ts) {
                if (t[2] < k - 1) pon(pref, t[0], t[1], t[2]);
                else if (t[1] < k - 1) cubiertas |= 1ull << (8 * t[0] + t[1]);
            }
            auto it = tabla.find(pref);
            if (it == tabla.end()) continue;
            con_prefijo++;
            for (u64 L : it->second) {
                candidatos++;
                if (L & cubiertas) continue;
                compatibles++;
                if (compatibles <= 3) {
                    printf("FALLA k=%d V:", k);
                    for (auto &t : ts) printf(" %x%x%x", t[0], t[1], t[2]);
                    printf("\n");
                }
            }
        }
        printf("C k=%d malos_minimos_de_k_puntos=%zu pares_(U,z)=%ld sistemas_(U_sin_z)_distintos=%zu\n", k, us.size(), claves, tabla.size());
        printf("C k=%d V_con_prefijo_de_%d_puntos_igual_a_algun_(U_sin_z)=%ld ternas_(V,U,z)=%ld compatibles=%ld\n", k, k - 1,
               con_prefijo, candidatos, compatibles);
    }
    return 0;
}
