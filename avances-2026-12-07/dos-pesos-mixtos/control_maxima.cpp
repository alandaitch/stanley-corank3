// C++17. Control de MAXIMA_EN_PAREJA.md para c=10,11.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Palabra = vector<int>;  // Cada bloque es una máscara de letras.
using Cortes = array<int,11>; // -1 si falta ese tamaño.
int m, w, x, y, t, libres, grandes;
bool gale[1024][1024];
long long cerradas, flechas, cambios, pasan, maxLibre, primera, mayor;

void exigir(bool ok) {
    if (!ok) { cerr << "FALLO\n"; exit(1); }
}
int n(int A) { return __builtin_popcount((unsigned)A); }
int bit(int j) { return 1 << j; }
int minimo(int A) { return __builtin_ctz((unsigned)A); }
int corteMayor(int A) { return 31-__builtin_clz((unsigned)A); }
bool comparar(int A, int B) {
    if (n(A)!=n(B)) return false;
    while (A) {
        if (corteMayor(A)>corteMayor(B)) return false;
        A ^= bit(corteMayor(A));
        B ^= bit(corteMayor(B));
    }
    return true;
}
Cortes tabla(const Palabra &C) {
    Cortes p;
    p.fill(-1);
    p[0]=0;
    int a=0;
    for (int b:C) { a|=b; p[n(a)]=a; }
    return p;
}
int servicio(int D, const Cortes &C) {
    int i=n(D), a=C[i], b=C[i+1];
    int r=(a>=0 && gale[D][a]) ? 1:0;
    if (b>=0 && gale[b][D|bit(m)]) r+=2;
    return r;
}
// Condiciones (a) y (b) del criterio de dos pasos. Probar ambas orientaciones.
bool abierta(Palabra C) {
    for (int j=0;j<2;++j) {
        int anteriores=0;
        for (int i=0;i<int(C.size());++i) {
            int b=C[i];
            if (b==bit(m) && (anteriores&grandes) && (grandes&~anteriores)) return true;
            anteriores |= b;
            if ((anteriores&bit(m)) && (anteriores&grandes) && n(b)==2 && i+1<int(C.size())) return true;
        }
        reverse(C.begin(),C.end());
    }
    return false;
}
struct Cambio { int u,b; Cortes destino; };
Cortes orig, D;
int a, finalC, prim, maxu;
vector<Cambio> pruebas;

void comprobar() {
    ++flechas;
    if (maxu==m-1) ++maxLibre;
    for (const auto &pr:pruebas) {
        ++cambios;
        int u=pr.u,b=pr.b;
        bool vale=true, requisito=false;
        for (int i=0;i<=m;++i) if (D[i]>=0) {
            if (!servicio(D[i],pr.destino)) vale=false;
            if (i<a || i>=b || servicio(D[i],orig)!=1) continue;
            for (int d=u+1;d<=m;++d)
                if (n(D[i]>>d)==n(orig[i]>>d)) requisito=true;
        }
        exigir(vale || requisito);
        if ((orig[b]>>(u+1))==1<<(m-u-1)) exigir(vale!=requisito);
        if (vale) { ++pasan; continue; }
        if (u==maxu) {
            ++mayor;
            exigir(u<m-1);
            bool visto=false;
            for (int i=a;i<b;++i) if (D[i]>=0) {
                int altas=(D[i]>>(u+1))<<(u+1);
                if (n(altas)==1 && (altas&finalC)) visto=true;
            }
            exigir(visto);
        }
        if (u==prim) {
            ++primera;
            int i=1;
            while (i<=m && (D[i]<0 || !(D[i]&grandes))) ++i;
            exigir(i<b && n(D[i]&grandes)==1 && corteMayor(D[i])>u);
        }
    }
}
// El centro m impide emparejar w. Tampoco se puede repetir una pareja de C.
int prohibidos[9];
void predecesor(int usados) {
    if (usados==libres) { comprobar(); return; }
    int faltan=libres^usados;
    for (int r=faltan;r;r&=r-1) {
        int u=minimo(r), p=bit(u);
        auto agregar=[&](int b) {
            int conjunto=usados|b;
            if (!servicio(conjunto,orig)) return;
            D[n(conjunto)]=conjunto;
            predecesor(conjunto);
            D[n(conjunto)]=-1;
        };
        agregar(p);
        if (u==w) continue;
        for (int z=(faltan&~(bit(w)|prohibidos[u]))&~(2*p-1);z;z&=z-1)
            agregar(p|(z&-z));
    }
}
void revisar(Palabra C) {
    if (abierta(C)) return;
    ++cerradas;
    bool invertir=false;
    for (int b:C) {
        if (b==bit(m)) break;
        if (b&grandes) invertir=true;
    }
    if (invertir) reverse(C.begin(),C.end());
    orig=tabla(C);
    int k=0,im=-1;
    prim=maxu=-1;
    finalC=C.back();
    pruebas.clear();
    fill(begin(prohibidos),end(prohibidos),0);
    for (int j=0;j<int(C.size());++j) {
        int b=C[j];
        k+=n(b);
        if (b==bit(m)) { im=j; a=k; }
        if (n(b)==2) prohibidos[minimo(b)]=b;
        if (!(b&grandes)) continue;
        if (prim<0) { exigir(n(b)==1); prim=minimo(b); }
        if (n(b)!=1) continue;
        int u=minimo(b);
        maxu=max(maxu,u);
        exigir(im>=0 && j>im);
        swap(C[im],C[j]);
        exigir(abierta(C));
        pruebas.push_back({u,k,tabla(C)});
        swap(C[im],C[j]);
    }
    exigir(maxu>=0 && prim>=0);
    D.fill(-1);
    D[0]=0;
    predecesor(0);
}
// Particiones en tres parejas y las sueltas restantes, con m,x sueltas.
void palabras(int r,int pares,Palabra bloques) {
    if (n(r)<2*pares) return;
    if (!r) {
        sort(bloques.begin(),bloques.end());
        do { revisar(bloques); } while (next_permutation(bloques.begin(),bloques.end()));
        return;
    }
    int p=r&-r;
    r-=p;
    bloques.push_back(p);
    palabras(r,pares,bloques);
    if (pares) for(int z=r;z;z&=z-1) {
        int q=z&-z;
        bloques.back()=p|q;
        palabras(r^q,pares-1,bloques);
    }
}
void intento() {
    m=9;
    grandes=bit(m)-bit(4);
    Palabra C={bit(9),3,12,bit(5),bit(6),bit(4),384};
    exigir(!abierta(C));
    Cortes antes=tabla(C);
    swap(C[0],C[5]);
    exigir(abierta(C));
    Cortes despues=tabla(C);
    int p=0;
    for (int i:{0,1,2,3,4,7,5,6,8}) {
        p|=bit(i);
        exigir(servicio(p,antes) && servicio(p,despues));
        if (n(p)==6) {
            exigir(servicio(p,antes)==1 && servicio(p,despues)==2);
            exigir(n(p>>7)==n(antes[6]>>7));
        }
    }
    cout << "c=12 ejemplo en i=6 verificado.\n";
}
int main() {
    for(int i=0;i<1024;++i) for(int j=0;j<1024;++j) gale[i][j]=comparar(i,j);
    for(m=7;m<=8;++m) {
        cerradas=flechas=cambios=pasan=maxLibre=primera=mayor=0;
        libres=bit(m)-1;
        for(w=0;w<m;++w) for(x=0;x<m;++x) for(y=0;y<m;++y) {
            if(w==x || x==y || w==y) continue;
            t=min({w,x,y});
            grandes=libres&~(bit(t)-1);
            palabras(libres^bit(x),3,{bit(m),bit(x)});
        }
        cout << "c="<<m+3<<" C_cerradas="<<cerradas<<" D_a_C="<<flechas
             <<" con_maxima_suelta="<<maxLibre<<" intercambios="<<cambios
             <<" pasan="<<pasan<<" fallan_primera="<<primera<<" fallan_mayor="<<mayor<<'\n';
    }
    intento();
    cout << "Sin discrepancias.\n";
}
