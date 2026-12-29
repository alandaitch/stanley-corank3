// Enumeración de los §§2 y 3 de CUATRO_PERFILES.md. C++17.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;

using Seis = array<int,6>;
int n, terna, o, T;
int perfiles, uniformes, detallados, residuos;
vector<int> largas;
Seis compartidas;

struct Orden {
    int a, b, d;
    array<int,3> resto, activas;
    int f4, w, ahorro;
};

vector<Orden> opciones;

int pares(int x) { return x*(x-1)/2; }

bool caras(const Orden &orden, int S) {
    auto [i,j,k] = orden.activas;
    int cantidad = (i>0) + (j>0) + (k>0);
    if (S>=3 || cantidad==3) return true;
    if (max({orden.a,orden.b,orden.d})>=3 && (S>=1 || cantidad<=1)) return true;
    if (k==0 && S>=1) return true;
    return k==0 && i<=1 && j<=1 && orden.a<=1 && orden.b<=1;
}

// Si z vale uno, las dos últimas privadas ya se han reservado.
// Un margen negativo indica la prueba uniforme para todos los T.
bool distribuir(Orden &orden, int h, int q3, int z, int margen) {
    if (h==int(largas.size())-2*z) {
        auto [i,j,k] = orden.resto;
        int U = i%2 + j%2 + 2*(k%2) + q3 + orden.w;
        if (U>T) return false;
        assert((T-U)%2==0);
        int S = orden.ahorro + z;
        if (margen>=0) {
            int numerador = orden.f4 - 3*z - k%2 - q3 - orden.w;
            assert(numerador>=0 && numerador%2==0);
            int E = numerador/2;
            S += margen + max(0, E-max(0,(T-U)/2-i/2-j/2));
        }
        return caras(orden,S);
    }
    int x = largas[h];
    for (int fila=0; fila<3; fila++) {
        if (orden.resto[fila]<x) continue;
        orden.resto[fila] -= x;
        orden.activas[fila]++;
        bool vale = distribuir(orden,h+1,q3+(fila==2)*(x%2),z,margen);
        orden.resto[fila] += x;
        orden.activas[fila]--;
        if (vale) return true;
    }
    return false;
}

bool colocar(int margen) {
    for (auto &orden: opciones)
        if (distribuir(orden,0,0,0,margen)) return true;
    int m = int(largas.size());
    if (m<2 || largas[m-2]!=3) return false;
    for (auto &orden: opciones) {
        if (orden.resto[2]<3) continue;
        orden.resto[2] -= 3;
        orden.activas[2]++;
        bool vale = distribuir(orden,0,0,1,margen);
        orden.activas[2]--;
        orden.resto[2] += 3;
        if (vale) return true;
    }
    return false;
}

void perfil(int C, int Q, int V, int q) {
    int T0 = max(V-2*min({C,Q,V/2}), o-q);
    if (T0>V) return;
    assert(T0>=0 && (V-T0)%2==0);
    perfiles++;
    T = T0;
    if (colocar(-1)) {
        uniformes++;
        return;
    }
    bool completo = true;
    for (T=T0; T<=V; T+=2) {
        int P = (V-T)/2;
        assert(P<=C && P<=Q);
        if (colocar((C-P)%2)) continue;
        completo = false;
        residuos++;
        printf("R %d %d %d %d %d %d",terna,n,T,P,C-P,Q-P);
        for (int a: compartidas) printf(" %d",a);
        for (int k: largas) printf(" %d",k);
        printf("\n");
    }
    if (completo) detallados++;
}

void privadas(int C, int Q, int V, int q, int limite) {
    if (C<0 || Q<0 || V<0) return;
    perfil(C,Q,V,q);
    for (int k=3; k<=limite && 2*k-3<=C && k<=V && pares(k)<=Q; k++) {
        largas.push_back(k);
        privadas(C-2*k+3,Q-pares(k),V-k,q+k%2,min(k,n+1-k));
        largas.pop_back();
    }
}

void asignaciones() {
    int b0 = terna ? compartidas[0] : 0;
    int X=0, C=2*n, Q=pares(n), mayor=0;
    for (int i=0; i<6; i++) {
        int t=compartidas[i];
        int j=(terna && i==0) ? 3 : 2;
        if (t>n-2-j) return;
        X += t;
        C -= max(0,2*t+j-4);
        Q -= pares(t);
        mayor = max(mayor,t);
        for (int r=0; r<i; r++) if (t+compartidas[r]>n+1) return;
    }
    if (C<0 || Q<0) return;
    opciones.clear();
    o=5;
    Seis p=compartidas;
    do {
        int a,b,c,d,e,f;
        if (terna) {
            b=p[0]; a=p[3]; d=p[4]; f=p[5]; e=c=0;
        } else {
            a=p[0]; b=p[1]; c=p[2]; d=p[3]; e=p[4]; f=p[5];
        }
        int i=n-a-b-e, j=n-a-d-f, k=n-b-d-c, l=n-c-f-(terna?b:e);
        if (min({i,j,k,l})<0) continue;
        o = min(o,i%2+j%2+k%2+l%2);
        if (d<f || (!terna && b<e)) continue;
        int w=(d-f)%2 + (terna ? 0 : (b-e)%2);
        int ahorro=(c>=2)+(e>=2)+(f>=2)+(terna && b>0);
        opciones.push_back({a,b,d,{i,j,k},{e>=3,f>=3,c>=3},l,w,ahorro});
    } while (next_permutation(p.begin()+(terna?3:0),p.end()));
    if (o==5) return;
    int limite = min(n-3,n+1-mayor);
    int por_haz = terna ? n+3-X : n-compartidas[0]-compartidas[1]-compartidas[2];
    privadas(C,Q,4*n-2*X-b0,0,min(limite,por_haz));
}

void listas(int i, int minimo, int disponible) {
    if (i==6) {
        asignaciones();
        return;
    }
    for (int t=minimo; t<=disponible; t++) {
        compartidas[i]=t;
        listas(i+1,t,disponible-t);
    }
}

int main() {
    for (terna=0; terna<=1; terna++) {
        for (n=4; n<=31; n++) {
            perfiles=uniformes=detallados=residuos=0;
            if (!terna) listas(0,0,n+3);
            else for (int b=0; b<=n-5; b++) {
                compartidas={b,0,0,0,0,0};
                listas(3,0,n-b);
            }
            printf("C %d %d %d %d %d %d\n",terna,n,perfiles,uniformes,detallados,residuos);
        }
    }
}
