// Revisión por bloques de símbolos constantes. Ningún humano revisó este texto.
// No se construyen geometrías. Compilar con c++ -std=c++17 -O2 revision_un_pago.cc -o revision
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;

struct Acumulado {
    int filas = 0, actuales = 0, oferta = 0;
    void bloque(int largo, int pago) {
        if (!largo) return;
        assert(filas >= pago + 2 * actuales);
        int previo = actuales;
        // La primera fila del bloque no crea pareja. A distancia j de ella
        // se llega al menor de los techos de velocidad y de letras libres.
        for (int j = 0; j < largo; ++j) {
            actuales = min(previo + j, (filas + j - pago)/2);
            oferta += actuales;
        }
        filas += largo;
    }
};

void largos() {
    constexpr int A=29, inf=1000000;
    using Capa = array<array<int,A/2+1>,A+1>;
    Capa inicial;
    for (auto& r : inicial) r.fill(inf);
    Capa anterior = inicial;
    anterior[0][0] = 0;
    // Un paso por símbolo disponible, incluida la posible longitud nula.
    for (int s = 0; s < 9; ++s) {
        int pago = (s%3 != 0);
        Capa siguiente = inicial;
        for (int i=0; i<=A; ++i)
            for (int f=0; f<=i/2; ++f) if (anterior[i][f]!=inf)
                for (int b=(s==0); b<=A-i; ++b) {
                    Acumulado v{i,f,0};
                    v.bloque(b,pago);
                    int &z = siguiente[v.filas][v.actuales];
                    z = min(z,anterior[i][f]+3*v.oferta+pago*b);
                }
        anterior = siguiente;
    }
    puts("Longitud   Exceso mínimo");
    for (int a=22; a<=A; ++a) {
        int d = *min_element(anterior[a].begin(),anterior[a].end()) - a*(a-1)/2;
        printf("%8d %15d\n",a,d);
        assert(d>=0);
    }
}

struct Tramo {
    int ceros, c, b;
    Acumulado agregar(Acumulado v) const {
        v.bloque(ceros,0);
        v.bloque(c,1);
        v.bloque(b,1);
        return v;
    }
};

vector<Tramo> posibilidades(int cantidad, bool inicial) {
    vector<Tramo> r;
    for (int b=0; b<=cantidad; ++b)
        for (int c=0; b+c+inicial<=cantidad; ++c)
            r.push_back({cantidad-b-c,c,b});
    return r;
}

struct Franja {
    // Para un P_C, P_B, D_B y estado fijos, los D_C realizables
    // y los que alcanzan la cota son dos intervalos iniciales.
    int admisibles=-1, suficientes=-1;
};

void cortos(int a) {
    long long revisados = 0, errores = 0;
    for (int i=1; i<=a; ++i) for (int j=0; j<=a-i; ++j) {
        int k=a-i-j;
        bool salto=(i>1 && !j && k);
        auto T0=posibilidades(i,true), T1=posibilidades(j,false), T2=posibilidades(k,false);
        // El valor 0 significa residuo inicial cero, 1 impar, 2 par positivo.
        for (int c=0; c<3; ++c) for (int b=0; b<3; ++b) {
            if (c==1 && b==1 && (i>1 && (j || k))) continue;
            int maxC=((c==1)? i+k : j)/2, maxB=((b==1)? i+k : j)/2;
            Franja tabla[22][22][11];
            for (auto u:T0) {
                if ((!c && u.c) || (!b && u.b)) continue;
                auto cu=u.agregar({});
                for (auto v:T1) {
                    auto cv=v.agregar(cu);
                    for (auto w:T2) {
                        int pc=u.c+v.c+w.c, pb=u.b+v.b+w.b, m=pc+pb;
                        if (m<2) continue;
                        if (salto && ((pc && pb) || ((u.c || u.b) && w.ceros))) continue;
                        if (c!=1 && b!=1 && i>1 && j==2 && k && pc>=2 && pb>=2) continue;
                        int dc=min(maxC,(c==1)? pc-v.c : v.c);
                        int db=min(maxB,(b==1)? pb-v.b : v.b);
                        int oferta=w.agregar(cv).oferta;
                        bool cumple=3*oferta+2 >= min(a*(a-1)/2-m, a*((a-1)/2));
                        for (int exigencia=0; exigencia<=db; ++exigencia) {
                            auto& franja=tabla[pc][pb][exigencia];
                            franja.admisibles=max(franja.admisibles,dc);
                            if (cumple) franja.suficientes=max(franja.suficientes,dc);
                        }
                    }
                }
            }
            for (int pc=0; pc<a; ++pc) for (int pb=0; pc+pb<a; ++pb)
                for (int db=0; db<=maxB; ++db) {
                    auto f=tabla[pc][pb][db];
                    revisados+=1+f.admisibles;
                    if (f.admisibles!=f.suficientes) {
                        if (!errores) printf("Primer fallo para %d: longitudes %d %d %d, tipos %d %d, pagos %d %d, requisitos %d %d\n",
                                            a,i,j,k,c,b,pc,pb,f.admisibles,db);
                        errores+=f.admisibles-f.suficientes;
                    }
                }
        }
    }
    printf("%8d %15lld %10lld\n",a,revisados,errores);
    assert(errores==0);
}

int main() {
    puts("Ningún humano revisó este texto.");
    largos();
    puts("Longitud         Estados     Fallos");
    for (int a=12; a<=21; ++a) cortos(a);
}
