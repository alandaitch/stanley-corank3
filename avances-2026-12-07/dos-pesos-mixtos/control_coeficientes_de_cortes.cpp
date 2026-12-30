// COEFICIENTES_DE_CORTES, §§3 y 5. Adaptado de CORTES_DE_MASA_SEIS. C++17 con aserciones activas.
#ifdef NDEBUG
#error Ejecutar sin -DNDEBUG
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <fstream>
#include <string>
#include <numeric>
#include <vector>
using namespace std;
using Lista=vector<int>;

long long casos=0, pruebas=0;
int triangular(int x) {return x*(x+1)/2;}

using Entero=long long;

void verificar_racionales() {
    ifstream f("racionales_coeficientes_de_cortes.txt");
    assert(f);
    int filas=0, comparaciones=0;
    for(int u:{8,10,12,14,16,18,20,19,21}) {
        int pi=u%2;
        for(int t=pi?2:1; t<=u; t+=(pi?1:2)) {
            int x,y;
            Entero den, A,B,C,D,E;
            f>>x>>y>>den>>A>>B>>C>>D>>E;
            assert(f && x==u && y==t && den>0 && E>=0);
            ++filas;
            int z=u-t, mult=z%2?z:1;
            for(int a=0;a<=2;++a) {
                for(int i=0;i<=z;++i) {
                    int m=i+(a==1);
                    if(pi && m>t) continue;
                    Entero previo=0;
                    for(int j=0;j<=8;++j) {
                        if(i+j+(a>0)<2) continue;
                        int w=i+2*j+a, c=max(0,w-6);
                        int g=m/2+2*(w==3 || w==5)+pi*(c%2)*(c-1);
                        Entero coste=(a==1)*(A*i+B*j)+C*triangular(i-1)+D*i*j-E*c;
                        Entero margen=mult*(den*g-coste)-den*2*i*(a==2)*(z%2);
                        assert(margen>=0);
                        if(j==8) assert(margen>=previo);
                        previo=margen;
                        ++comparaciones;
                    }
                }
            }
            int y0=max(0,(9-z)/2);
            int corte=!pi?t-7+(z+1)/2 : z%2?u-7+z/2:z+z/2;
            Entero U=A*t*z+C*triangular(z-1)-E*z;
            Entero V=B*t+D*z-2*E;
            assert(V>=2*pi*den);
            assert(U+(V-2*pi*den)*y0>(corte-1)*den);
        }
    }
    string sobra;
    assert(!(f>>sobra));
    cout<<"Certificados "<<filas<<", comparaciones de (3) "<<comparaciones<<endl;
}

// Nuevo orden del §2, resto según CMSX, §3.
Lista ordenar(const Lista &c,int W,int delta) {
    Lista P,pares,impares;
    for(int x:c) (x%2?impares:pares).push_back(x);
    int k=impares.size(),r=c[0];
    auto camino=[&](int v,int w) {
        while(v>=w) P.push_back(v--);
    };
    auto caminos_pares=[&](){for(int v:pares) camino(v,1);};
    auto caminos_impares=[&](){for(int v:impares) camino(v,2);};
    auto paquetes=[&](){
        for(int j=0;j<delta/2;++j) {P.push_back(0); P.push_back(-1);}
    };
    if(W%2==0) {
        if(r%2==0) caminos_pares();
        for(int i=0;i+1<k;i+=2) {
            int v=impares[i],w=impares[i+1];
            camino(v,w+1);
            P.push_back(w); P.push_back(w);
            camino(w-1,1); camino(w-1,1);
        }
        if(delta%2) camino(impares.back(),0);
        if(r%2) caminos_pares();
        paquetes();
    } else if(delta%2 && k>0) {
        assert(k>=2);
        if(r%2==0) caminos_pares();
        caminos_impares();
        if(r%2) caminos_pares();
        P.push_back(1); P.push_back(0);
        paquetes();
        P.insert(P.end(),k-1,1);
    } else if(k==0) {
        caminos_pares(); paquetes(); P.push_back(0);
    } else if(!pares.empty()) {
        if(r%2) caminos_impares();
        caminos_pares(); paquetes();
        if(r%2==0) caminos_impares();
        P.insert(P.end(),k,1);
    } else {
        assert(k>=3);
        caminos_impares();
        P.push_back(1); P.push_back(1);
        paquetes();
        P.insert(P.end(),k-2,1);
    }
    return P;
}

void comprobar(const Lista &c,int W,int delta,int A,int h) {
    ++casos;
    int r=c[0],s=W-r;
    Lista P=ordenar(c,W,delta);
    assert((int)P.size()==W && P[0]==r && P.back()<=1);
    Lista a,b;
    int area=0, saltos=0, L=0, prev=s;
    for(int x=0;x<W;++x) {
        int H=W-x-P[x];
        assert(H>=0 && H<=prev);
        prev=H; area+=H;
        (x%2?b:a).push_back(H);
    }
    if(W%2) b.push_back(0);
    int n=a.size();
    for(int i=0;i<n;++i) {
        int d=a[i]-b[i];
        assert(d==0 || d==1);
        saltos+=d;
        L+=d+2*(b[i]%2);
    }
    assert(area==A && saltos==h);
    a.push_back(0); b.push_back(0);

    Lista m(n,0);
    int X=0,Z=0;
    auto aportar=[&](int i,int signo) {
        int libres=b[i]-m[i], j=b[i+1]-m[i], t=libres/3;
        if(a[i+1]>b[i+1] && libres%3==0 && j>=0 &&
           j%3==0 && j<libres) --t;
        assert(t>=0);
        X+=signo*((t+b[i]%2)/2);
        Z+=signo*t;
    };
    auto fijar=[&](int i,int y) {
        assert(i<n && m[i]<=y && y<=b[i]);
        aportar(i,-1); m[i]=y; aportar(i,1);
    };
    for(int i=0;i<n;++i) aportar(i,1);

    int D=triangular(s-1);
    int J=h+(W%2 && W<=24 ? 8 : W%2==0 && W<=18 ? 6 : 0);
    if(A<J) return;
    int tope=min((A-J)/12,D/4);
    int alfa=0;
    auto probar=[&]() {
        int beta=min((A-J-12*alfa)/8,(D-4*alfa)/2);
        int minimo=J;
        if(W%2==0 && W>=20 && W<=24 && beta<8) {
            minimo=h+6;
            if(A<12*alfa+minimo) return;
            beta=min((A-minimo-12*alfa)/8,(D-4*alfa)/2);
        }
        int x=min(max(0,(L-minimo)/4),beta/2);
        assert(Z>=beta && X>=x);
        ++pruebas;
    };
    probar();
    for(int y=0;y+4<=s && alfa<tope;y+=4) {
        for(int i=0;i<n && b[i]>=y+4 && alfa<tope;++i) {
            if(b[i+1]<y+2 && a[i+1]>y) continue;
            fijar(i,y+4);
            if(a[i+1]>y) fijar(i+1,y+2);
            ++alfa;
            probar();
        }
    }
    assert(alfa==tope);
}

// Se fija s y se recorren las particiones no vacías de suma
// a lo sumo s. La diferencia entre s y la suma elegida es delta.
void recorrer(int s,int delta,int maximo,Lista &c) {
    if(c.size()>=2) {
        int D=triangular(s)+delta/2, impares=0;
        for(int i=1;i<(int)c.size();++i) {
            D-=triangular(c[i]);
            impares+=c[i]%2;
        }
        for(int r=c[1];r+s<=109;++r) {
            int k=impares+r%2,W=r+s,h=k/2;
            if(W%2 && W<13) continue;
            if(W%2 && delta%2) h=k ? k/2-1 : 1;
            int A=r*s+D;
            if(A>=12*W+6*s+13*h) continue;
            c[0]=r;
            comprobar(c,W,delta,A,h);
        }
    }
    for(int v=min(delta,maximo);v>0;--v) {
        c.push_back(v);
        recorrer(s,delta-v,v,c);
        c.pop_back();
    }
}

int main() {
    verificar_racionales();
    cout<<"Acumulados"<<endl<<"s listas valores_de_alfa"<<endl;
    for(int s=8;s<=49;++s) {
        Lista c{0};
        recorrer(s,s,s-4,c);
        cout<<s<<" "<<casos<<" "<<pruebas<<endl;
    }
    cout<<"Sin discrepancias."<<endl;
}
