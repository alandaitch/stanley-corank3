// Verificador independiente global de la parte finita para D.
// g++ -std=c++17 -O2 verificador_global.cpp -o verificador_global
#include <algorithm>
#include <iostream>
#include <vector>
using LL = long long;

// Máximo M cuyas incidencias caben distribuidas sobre k puntos.
// Cada vuelta completa agrega k incidencias, con coste k*multiplicidad.
int capacidad(int k, int B) {
    int presupuesto = B*(B-1)/2, multiplicidad=1, incidencias=k;
    while (presupuesto>=k*multiplicidad) {
        presupuesto-=k*multiplicidad;
        incidencias+=k;
        ++multiplicidad;
    }
    return incidencias+presupuesto/multiplicidad;
}

int main() {
    LL clases=0, interv=0, falla=0;
    for(int B=2; B<3072; ++B) {
        const int max_k=(B<=101?std::max(1023,B*B-1):1023);
        for(int k=B/3+1; k<=max_k; ++k) {
            const int P=capacidad(k,B);
            std::vector<int> q(16);
            for(int h=1;h<=15;++h) q[h]=std::min((B-1)/2,(P-h*k)/B);
            int suma=0;
            for(int H=1; H<=15 && q[H]>=2; ++H) {
                if(H>=2) {
                    for(int i=2;i<=q[H];++i) {
                        ++clases;
                        const int M=H+q[1]+suma+i+1;
                        const int J=std::min({B-1,k-1,M-3});
                        if(J<i) continue;
                        const int c=std::max(B-J+i,H*(i-1)+3);
                        const int U=std::min({(H+1)*k,P-i*B,(J+1-i)*B});
                        if(U<=H*k) continue;
                        ++interv;
                        const LL F=c+LL(i+1)*c*(c-1)/2;
                        if (k+F>U) continue;
                        int minimo=0;
                        for(int h=0;h<=c && minimo<=U;++h)
                            minimo+=std::max(1,k-std::max(0,h*(q[1]+1)-1));
                        if(minimo>U) continue;
                        ++falla;
                        if(falla<5) std::cout<<"Sin certificado: "<<B<<" "<<k<<" "<<H<<" "<<i<<" "<<J<<"\n";
                    }
                }
                suma+=q[H];
            }
        }
    }
    std::cout<<"Clases (B,k,H,i): "<<clases<<"\n";
    std::cout<<"Con intervalo no vacio para R_i: "<<interv<<"\n";
    std::cout<<"Clases sin certificado: "<<falla<<"\n";
    return falla?1:0;
}
