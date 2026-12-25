// C++17. Revisión independiente de DIFERENCIAS.md.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
constexpr int P=7, N=15;
bool corta=false;
using Perfil=array<int,N+1>;
using Masas=array<int,P>;
using Soportes=array<Perfil,(1<<P)>;
struct Caso { Masas a; int n; Soportes numero; };
int s, binomio[N+1][N+1];
vector<Caso> casos;
vector<int> candidatos, largas;
long long geometrias, total, simples, pesado, decrecen, igualdades, niveles, puros;
long long unfinal, umbral, vertical, damero, corolario, aciertos, fallos;
long long altos,altosPar,altosImpar;
set<pair<int,Perfil>> distintos;
using Tablero=array<int,N+1>;
int cuenta(int x) { return __builtin_popcount(unsigned(x)); }
int bit(int p) { return 1<<p; }
void exigir(bool vale) { if(!vale){puts("FALLO");exit(1);} }
void enumerar(Masas a,int p,int resto) {
    if(p<s) {
        for(int j=1;j<=resto-(s-p-1) && (!corta || j<=3);++j) {
            a[p]=j;
            enumerar(a,p+1,resto-j);
        }
        return;
    }
    // Subconjuntos de copias etiquetadas. Registrar soporte y tamaño.
    Caso c{a,0,{}};
    int clase[N]={};
    for(int j=0;j<s;++j) for(int t=0;t<a[j];++t) clase[c.n++]=bit(j);
    if(corta && c.n==3) return;
    int soporte[1<<N]={};
    for(int m=1;m<bit(c.n);++m) {
        soporte[m]=soporte[m&(m-1)]|clase[__builtin_ctz(unsigned(m))];
        ++c.numero[soporte[m]][cuenta(m)];
    }
    casos.push_back(c);
}
int masa(const Masas&a,int linea,int z=N) {
    int m=0;
    while(linea) { m+=min(z,a[__builtin_ctz(unsigned(linea))]); linea&=linea-1; }
    return m;
}
int pos(int a) { return max(0,a); }
int area(const Tablero&A) {
    int v=0;
    for(int b:A) v+=cuenta(b);
    return v;
}
Tablero paso(Tablero A,int d) {
    // Dividir por x, por y o por la tercera variable si su exponente es positivo.
    Tablero B{};
    for(int i=0;i<=d;++i) B[i]=(A[i]|(A[i]>>1)|A[i+1])&(bit(d-i+1)-1);
    return B;
}
bool reconstruye(Tablero A,const Tablero&B,int q,int r,const Perfil&h) {
    bool cumple=true,completo=true;
    for(int d=r;d>=0;--d) {
        if(area(A)!=h[d]) completo=false;
        if(d>=q && area(A)!=h[d]) cumple=false;
        if(d==q && A!=B) cumple=false;
        if(d) A=paso(A,d-1);
    }
    exigir(cumple==completo);
    return cumple;
}
void evaluar(const Perfil&delta,const Perfil&h,int r,int e) {
    Tablero B{};
    int q=0,H=0,bal=0;
    for(int d=0;d<=r;++d) if(delta[d]>0) {
        q=d; bal+=(d%2 ? -1:1)*delta[d];
        for(int i=0;i<delta[d];++i) { B[i]|=bit(d-i); ++H; }
    }
    exigir(H==h[q] && B[e-1] && !B[e]);
    vector<pair<int,int>> celdas;
    int pares=0;
    for(int i=0;i<e;++i) {
        pares+=cuenta(B[i])/2;
        for(int j=0;j<cuenta(B[i]);++j) celdas.emplace_back(i,j);
    }
    if(delta[r]<0 && delta[r-1]>=0) {
        ++unfinal;
        int quitar=H-h[r];
        if(2*h[r]-H>=e) { ++umbral; exigir(quitar<=pares); }
        if(quitar<=pares) {
            ++vertical;
            int falta=quitar;
            Tablero A=B;
            for(int i=0;i<e;++i) for(int j=0;j+1<cuenta(B[i]) && falta;j+=2) {
                A[i]^=bit(j); --falta;
            }
            exigir(!falta && reconstruye(A,B,q,r,h));
            exigir(2*h[r]-H>=abs(bal));
        }
        if(2*h[r]-H>=abs(bal)) {
            ++damero;
            int falta=quitar,tam=H;
            Tablero A=B,aux=B;
            while(tam>0) {
                int i=0;
                while(aux[i] && cuenta(aux[i])==cuenta(aux[i+1])+1) ++i;
                if(!aux[i]) break;
                int j=cuenta(aux[i])-1;
                if(aux[i]==aux[i+1]) {
                    while(aux[i+2]==aux[i]) ++i;
                    aux[i]^=bit(j);aux[i+1]^=bit(j);
                } else {
                    aux[i]^=bit(j)|bit(j-1); --j;
                }
                if(falta) { A[i]^=bit(j); --falta; }
                tam-=2;
            }
            for(int d=cuenta(aux[0])-2;d>=0;d-=2)
                for(int i=0;i<=d && falta;++i) {A[i]^=bit(d-i); --falta;}
            exigir(!falta && reconstruye(A,B,q,r,h));
        }
    }
    if(r-q>=2 && H<=12 && distintos.emplace(r,h).second) {
        bool exito=false;
        for(int a=1;a<bit(H);++a) if(cuenta(a)==h[r]) {
            Tablero A{};
            for(int k=0;k<H;++k) if(a&bit(k)) A[celdas[k].first]|=bit(celdas[k].second);
            if(reconstruye(A,B,q,r,h)) exito=true;
        }
        if(exito) ++aciertos; else ++fallos;
    }
}
// Ideal plano y columnas sobre él. Se comprueba por divisores inmediatos.
void ideal(const Perfil&delta,const Perfil&h,int r) {
    bool plano[N+1][N+1]={};
    int tope=-1;
    for(int d=0;d<=r;++d) {
        exigir(pos(delta[d])<=d+1);
        if(delta[d]>0) { exigir(d==tope+1); tope=d; }
        for(int i=0;i<delta[d];++i) {
            int j=d-i;
            exigir((!i || plano[i-1][j]) && (!j || plano[i][j-1]));
            plano[i][j]=true;
        }
    }
    int fin=delta[r]>=0 ? r:tope;
    bool orden[N+1][N+1][N+1]={};
    Perfil hilbert{};
    for(int i=0;i<=fin;++i) for(int j=0;i+j<=fin;++j) if(plano[i][j])
        for(int k=0;i+j+k<=fin;++k) {
            exigir((!i || orden[i-1][j][k]) && (!j || orden[i][j-1][k]) && (!k || orden[i][j][k-1]));
            orden[i][j][k]=true;
            ++hilbert[i+j+k];
        }
    for(int d=0;d<=fin;++d) exigir(hilbert[d]==h[d]);
    for(int d=0;d<fin;++d) for(int i=0;i<=d;++i) for(int j=0;i+j<=d;++j) {
        int k=d-i-j;
        if(orden[i][j][k]) exigir(orden[i][j][k+1]);
    }
    if(fin==r) ++puros;
}
void geometria() {
    ++geometrias;
    vector<int> lineas=largas, generan;
    for(int u=1;u<bit(s);++u) if(cuenta(u)>=2) {
        bool contenido=false;
        for(int l:largas) if((u&l)==u) {contenido=true;break;}
        if(!contenido) {
            if(cuenta(u)==2) lineas.push_back(u);
            else generan.push_back(u);
        }
    }
    int grado[P]={},exceso=0;
    for(int l:lineas) {
        exceso+=cuenta(l)-2;
        for(int p=0;p<s;++p) grado[p]+=(l>>p)&1;
    }
    for(const auto&c:casos) {
        ++total;
        int n=c.n, r=n-3;
        const auto &a=c.a;
        // f[k] cuenta independientes de M. El complemento debe generar N.
        Perfil f{},h{},delta{};
        for(int u:generan) for(int j=3;j<=n;++j) f[n-j]+=c.numero[u][j];
        for(int i=0;i<=r;++i) for(int j=0;i+j<=r;++j)
            h[i+j]+=f[i]*binomio[r-i][j]*(j%2 ? -1:1);
        exigir(h[0]==1);
        bool baja=false;
        for(int d=0;d<=r;++d) {
            ++niveles;
            int z=n-d-1;
            delta[d]=h[d]-(d?h[d-1]:0);
            if(baja) exigir(delta[d]<0);
            if(delta[d]<0) baja=true;
            int F=n-z,correccion=0;
            for(int l:lineas) F-=pos(masa(a,l)-z);
            for(int p=0;p<s;++p) {
                correccion+=(grado[p]-1)*pos(a[p]-z);
                if(a[p]<z) continue;
                ++igualdades;
                int valor=0;
                bool cabe=true;
                for(int l:lineas) if(!(l&bit(p))) {
                    valor-=pos(masa(a,l,z)-z);
                    if(masa(a,l)>z) cabe=false;
                }
                exigir(delta[d]==valor && (valor==0)==cabe);
            }
            exigir(delta[d]==F+correccion && pos(delta[d])==pos(F));
        }
        int k=0,pesada=-1;
        for(int p=0;p<s;++p) if(a[p]>=2) {++k;pesada=p;}
        bool clA=k==0 && exceso<=s-2;
        bool clB=k==1;
        if(clB) for(int l:largas) if(!(l&bit(pesada))) clB=false;
        exigir((delta[r]>=0)==(clA||clB) && baja==(delta[r]<0));
        int R=0,M=0,F=0,b=0;
        for(int p=0;p<s;++p) {
            if(a[p]>=2) R+=grado[p]-1;
            b+=(a[p]==2);
        }
        for(int l:lineas) { M=max(M,masa(a,l)); F+=pos(masa(a,l)-3); }
        int e=n-M,J=int(lineas.size())-1-R;
        exigir(h[r]+delta[r]==J);
        int A=0,o=0;
        for(int d=0;d<=r;++d) A+=((r-d)%2 ? -1:1)*h[d];
        for(int p=0;p<s;++p) if(a[p]%2) o|=bit(p);
        int dobleA=-cuenta(o)/2;
        for(int l:lineas) dobleA+=cuenta(o&l)/2;
        exigir(A>=0 && 2*A==dobleA);
        if(delta[r]<0 && delta[r-1]>=0) {
            int bal=0;
            for(int d=0;d<r;++d) bal+=(d%2 ? -1:1)*pos(delta[d]);
            exigir(abs(bal)==abs(2*A-J) && (J>=abs(bal))==(J>=A));
            for(int p=0;p<s;++p) if(a[p]>=3) {
                ++altos;
                int puras=0,impares=0;
                for(int l:lineas) {
                    if(l&bit(p)) impares+=cuenta(l&o&~bit(p))%2;
                    else {
                        exigir(masa(a,l)<=3);
                        if(masa(a,l)==cuenta(l)) ++puras;
                    }
                }
                if(a[p]%2) { ++altosImpar; exigir(2*A==puras+impares/2); }
                else { ++altosPar; exigir(2*A==puras-impares/2); }
                exigir(J==puras && J>=A);
            }
        }
        if(n==s+b && r>0) {
            exigir((F<=n-3)==(delta[r-1]>=0));
            if(F<=n-3) {
                exigir(6*J>=(n-3)*e-4*R);
                if((n-9)*e>=4*b*(s-2)) { ++corolario; exigir(J>=e); }
            }
        }
        evaluar(delta,h,r,e);
        if(clA) ++simples; else if(clB) ++pesado; else ++decrecen;
        ideal(delta,h,r);
    }
}
void recorrer(int desde) {
    geometria();
    for(int i=desde;i<int(candidatos.size());++i) {
        int l=candidatos[i];
        bool bien=true;
        for(int b:largas) if(cuenta(b&l)>=2) {bien=false;break;}
        if(!bien) continue;
        largas.push_back(l);
        recorrer(i+1);
        largas.pop_back();
    }
}
void ejemplo(int b) {
    // b grupos disjuntos de b+1 puntos, uno doble por grupo.
    int n=3*b*b+12, r=n-3, puntos=n-b, K=0,F=0,R=0;
    vector<int> grupo(puntos,-1),masaP(puntos,1),masas,inc(puntos,0);
    for(int g=0;g<b;++g) {
        int w=0;
        for(int j=0;j<=b;++j) {
            int i=g*(b+1)+j;
            grupo[i]=g; masaP[i]=1+(j==0); w+=masaP[i]; ++inc[i];
        }
        masas.push_back(w);
    }
    for(int i=0;i<puntos;++i) for(int j=0;j<i;++j)
        if(grupo[i]<0 || grupo[i]!=grupo[j]) {
            masas.push_back(masaP[i]+masaP[j]); ++inc[i]; ++inc[j];
        }
    for(int i=0;i<puntos;++i) if(masaP[i]==2) R+=inc[i]-1;
    vector<int> frecuencia(n);
    for(int w:masas) { ++frecuencia[w]; K=max(K,w); F+=pos(w-3); }
    exigir(K==b+2 && F==b*(b-1)+b*(b-1)/2);
    exigir(F<=n-3 && (n-9)*(n-K)>=4*b*(puntos-2));
    vector<int> altura(r+1);
    int H=0,quitar=0;
    for(int d=0;d<=r;++d) {
        int z=n-1-d, dif=d+1;
        for(int j=z+1;j<=K;++j) dif-=frecuencia[j]*(j-z);
        if(d<r) {
            exigir(dif>=0);
            H+=dif;
            for(int i=0;i<dif;++i) ++altura[i];
        } else quitar=-dif;
    }
    exigir(quitar>0 && H-2*quitar==int(masas.size())-1-R && H-2*quitar>=n-K);
    int suma=0;
    for(int l:altura) suma+=l/2;
    exigir(suma>=quitar);
}
int main() {
    for(int i=0;i<=N;++i) {
        binomio[i][0]=1;
        for(int j=1;j<=i;++j) binomio[i][j]=binomio[i-1][j]+binomio[i-1][j-1];
    }
    for(s=3;s<=P;++s) {
        int limite=s<7 ? 13:8;
        geometrias=0; casos.clear(); candidatos.clear();
        enumerar({},0,limite);
        for(int l=1;l<bit(s)-1;++l) if(cuenta(l)>=3) candidatos.push_back(l);
        long long base=total;
        recorrer(0);
        printf("s=%d n<=%d geometrias=%lld pesos=%zu casos=%lld\n",
               s,limite,geometrias,casos.size(),total-base);
    }
    exigir(puros==simples+pesado);
    printf("total=%lld niveles=%lld identidades_pesadas=%lld\n",total,niveles,igualdades);
    printf("simples=%lld una_pesada=%lld decrecen=%lld puros_completos=%lld\n",
           simples,pesado,decrecen,puros);
    printf("caida_final=%lld umbral_e=%lld vertical=%lld damero=%lld corolario=%lld\n",
           unfinal,umbral,vertical,damero,corolario);
    printf("perfiles_r-q>=2_H<=12 con_A=%lld sin_A=%lld\n",aciertos,fallos);
    printf("Caida unica al final con peso >=3: %lld, pares=%lld, impares=%lld\n",altos,altosPar,altosImpar);
    for(int b=3;b<=12;++b) ejemplo(b);
    puts("Familia del apartado 5 verificada para b=3,...,12.");
    corta=true;
    long long extra=0;
    for(s=3;s<=5;++s) {
        casos.clear(); candidatos.clear();
        total=simples=pesado=damero=vertical=unfinal=0;
        enumerar({},0,N);
        for(int l=1;l<bit(s)-1;++l) if(cuenta(l)>=3) candidatos.push_back(l);
        recorrer(0);
        printf("Pesos 1 a 3, r>0, s=%d casos=%lld sin_caidas=%lld cubiertos=%lld no_cubiertos=%lld varias=%lld\n",
               s,total,simples+pesado,damero,unfinal-damero,total-simples-pesado-unfinal);
        extra+=damero-vertical;
    }
    printf("Cubiertos por (6) fuera de (3) en esta segunda serie=%lld\n",extra);
    puts("Sin discrepancias.");
}
