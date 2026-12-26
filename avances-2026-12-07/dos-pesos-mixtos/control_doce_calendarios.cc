// 19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.
// Calendarios de etiquetas de DOCE_CALENDARIOS. Sin búsqueda de matroides.
// Compilar con c++ -O2 -std=c++17 control_doce_calendarios.cc -o doce
#include <algorithm>
#include <iostream>
using std::min;
using std::max;

constexpr int Max = 21;
int a, n[3], mitad[2], prohibido;
bool impar[2];
// Mejor oferta interna por pagos de C,B y mínimos requeridos sobre impares.
int mejor[Max+1][Max+1][Max/2+1][Max/2+1];
long long casos;

void niveles(int j, int pos, int pc, int pb, int oc, int ob, int f, int suma) {
    if (j == 3) {
        int &v = mejor[pc][pb][min(oc,mitad[0])][min(ob,mitad[1])];
        v = max(v, suma);
        return;
    }
    // El primer símbolo debe ser cero. Cada nivel tiene la forma 0* C* B*.
    for (int z = (j == 0); z <= n[j]; ++z) {
        for (int c = 0; c <= n[j]-z; ++c) {
            int b = n[j]-z-c;
            if (j == 0 && (((prohibido&1) && c) || ((prohibido&2) && b))) continue;
            // En un salto doble con varias filas iniciales se paga un sufijo.
            if (j == 2 && !n[1] && n[0]>1 && z && (pc || pb)) continue;
            int g = f, costo = suma, i = pos;
            int largo[] = {z,c,b};
            for (int t = 0; t < 3; ++t) {
                for (int r = 0; r < largo[t]; ++r, ++i) {
                    if (r > 0 && i-(t>0) >= 2*g+2) ++g;
                    costo += g;
                }
            }
            niveles(j+1, i, pc+c, pb+b, oc+(impar[0]^(j&1))*c,
                    ob+(impar[1]^(j&1))*b, g, costo);
        }
    }
}

bool comprobar() {
    for (int t = 0; t < 2; ++t)
        mitad[t] = ((n[0]+n[2])*impar[t]+n[1]*(!impar[t]))/2;
    for (int p = 0; p < a; ++p) for (int q = 0; p+q < a; ++q)
        for (int x = 0; x <= min(p,mitad[0]); ++x)
            for (int y = 0; y <= min(q,mitad[1]); ++y)
                mejor[p][q][x][y] = -1;
    niveles(0,0,0,0,0,0,0,0);
    for (int p = 0; p < a; ++p) for (int q = 0; p+q < a; ++q) {
        if (p+q < 2) continue;
        if (!n[1] && n[2] && n[0]>1 && p && q) continue;
        if (!impar[0] && !impar[1] && n[0]>1 && n[1]==2 && n[2] && p>=2 && q>=2)
            continue;
        int u = min(p,mitad[0]), v = min(q,mitad[1]);
        // De cantidades exactas truncadas a requisitos mínimos.
        for (int x = u; x >= 0; --x) for (int y = v; y >= 0; --y) {
            int &oferta = mejor[p][q][x][y];
            if (x < u) oferta = max(oferta, mejor[p][q][x+1][y]);
            if (y < v) oferta = max(oferta, mejor[p][q][x][y+1]);
            if (oferta < 0) continue;
            ++casos;
            int demanda = min((a*(a-1)/2-p-q)/3, a*((a-1)/2)/3);
            if (oferta < demanda) return false;
        }
    }
    return true;
}

int main() {
    for (a = 12; a <= Max; ++a) {
        casos = 0;
        for (n[0] = 1; n[0] <= a; ++n[0]) for (n[1] = 0; n[1] <= a-n[0]; ++n[1]) {
            n[2] = a-n[0]-n[1];
            for (int x = 0; x < 4; ++x) for (prohibido = 0; prohibido < 4; ++prohibido) {
                if (x & prohibido) continue;
                if (x==3 && n[0]>1 && n[0]<a) continue;
                impar[0] = x&1;
                impar[1] = x&2;
                if (!comprobar()) {
                    std::cerr << "Fallo con a=" << a << '\n';
                    return 1;
                }
            }
        }
        std::cout << a << " " << casos << '\n';
    }
}
