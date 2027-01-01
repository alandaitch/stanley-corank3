// Revisión de perfiles por multiplicidades descendentes y saldos de capacidades.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
using namespace std;
constexpr int H = 19;
using Lista = array<int,H>;
using Deudas = array<Lista,2>;
int tr(int n) {return n*(n-1)/2;}
int n;
bool listar;
long long perfiles, especiales, inversos, sin_color;
Lista mult;
int total(const Lista& x) {return accumulate(x.begin(), x.end(), 0);}
int ult(const Lista& x) {
    int l=n-2;
    while(l && !x[l]) --l;
    return l;
}
int mayor(int mask) {assert(mask); return 31-__builtin_clz(mask);}
int menor(int mask) {assert(mask); return __builtin_ctz(mask);}
struct Cadena {
    int color, p;
    Lista valor;
};

bool ensayo(const Deudas& origen,int r0,int r1,int primero) {
    int libres=(1<<n)-2;
    Deudas d=origen;
    Cadena paso[H];
    int cnt=0, doble=0;
    while(true) {
        int a=ult(d[0]), b=ult(d[1]);
        if(a+b==0) break;
        int F=__builtin_popcount(libres);
        if(F<4 && a==1 && b==1) {
            doble=1;
            break;
        }
        int e=0;
        if(cnt==0) e=primero;
        else if(cnt==1) e=1-primero;
        else if(a<b || (a==b && total(d[0])<total(d[1]))) e=1;
        int p=e?b:a;
        if(!p || p>=F) return false;
        int mask=libres;
        for(int i=0;i<p;i++) mask&=~(1<<mayor(mask));
        int cima=mayor(mask)+p;
        int q=0;
        Cadena& c=paso[cnt++];
        c.color=e;
        c.p=p;
        for(int i=1;i<=p;i++) {
            if(i==q+1 && d[e][i]>=cima-i) ++q;
            c.valor[i]=i<=q?cima-i:d[e][i];
            d[e][i]-=c.valor[i];
        }
        if(q) for(int i=0;i<=q;i++) libres^=1<<mayor(libres);
        for(int i=p;i>q;i--) {
            if(c.valor[i]<1||c.valor[i]>=n) return false;
            for(int k=0;k<1+(i==1);k++) {
                int m=libres & ~((1<<c.valor[i])-1);
                if(!m) return false;
                libres^=1<<menor(m);
            }
        }
    }
    // Verificar el certificado fuera de la transición de pagos.
    Deudas calculado{};
    int sobrantes[2]={r0,r1};
    Lista exige{};
    for(int j=0;j<cnt;j++) {
        const Cadena& c=paso[j];
        --sobrantes[c.color];
        int previo=n;
        for(int i=1;i<=c.p;i++) {
            int v=c.valor[i];
            if(v<1||v>=previo) return false;
            exige[v]+=1+(i==1);
            calculado[c.color][i]+=v;
            previo=v;
        }
    }
    if(doble) {
        int u=d[0][1], v=d[1][1];
        if(!cnt || min(u,v)<1 || u+v+1>=n) return false;
        if(min(sobrantes[0],sobrantes[1])<1||max(sobrantes[0],sobrantes[1])<2)
            return false;
        calculado[0][1]+=u;
        calculado[1][1]+=v;
        exige[u+v+1]+=2;
    }
    if(calculado!=origen || min(sobrantes[0],sobrantes[1])<0) return false;
    int ocupadas=0;
    for(int j=n-1;j>=1;j--) {
        ocupadas+=exige[j];
        if(ocupadas>n-j) return false;
    }
    if(doble && listar){
        int parejas=tr(n);
        for(int t=3;t<n;t++) parejas-=tr(t)*mult[t];
        cout<<"X "<<n<<" "<<r0<<" "<<r1<<" "<<parejas<<" "<<d[0][1]<<" "<<d[1][1];
        for(int j=0;j<cnt;j++){
            cout<<" "<<paso[j].color<<" "<<paso[j].p;
            for(int i=1;i<=paso[j].p;i++) cout<<" "<<paso[j].valor[i];
        }
        cout<<"\n";
    }
    especiales+=doble;
    return true;
}

void pintar(int L,int K,int r0,int r1,Deudas d) {
    while(L>=3&&!mult[L]) --L;
    if(L<3) {
        if(!r1) return;
        ++perfiles;
        if(!ensayo(d,r0,r1,0)) {
            assert(ult(d[0])==ult(d[1]));
            bool res=ensayo(d,r0,r1,1);
            assert(res);
            ++inversos;
        }
        return;
    }
    for(int j=(L==K);j<=mult[L];++j) {
        int k=mult[L]-j;
        Deudas t=d;
        for(int i=1;i<=L-2;i++) {
            t[0][i]+=j*(L-1-i);
            t[1][i]+=k*(L-1-i);
        }
        pintar(L-1,K,r0+j,r1+k,t);
    }
}

void perfiles_desde(int l,int K,int M,int saldo,int fuera,int grandes) {
    if(l<3) {
        if(!M||saldo+grandes<max(n,(K-1)*(M-1)+2)) return;
        ++sin_color;
        pintar(K,K,0,0,Deudas{});
        return;
    }
    mult[l]=0;
    perfiles_desde(l-1,K,M,saldo,fuera,grandes);
    if(K && l+K>n+1) return;
    int tope=saldo/tr(l);
    for(int c=1;c<=tope;c++) {
        int restante=(K?fuera:tr(n-l))-(c-(K==0))*tr(l-1);
        if(restante<0) break;
        mult[l]=c;
        perfiles_desde(l-1,K?K:l,M?M:(K||c>1?l:0),saldo-c*tr(l),restante,grandes+c);
    }
    mult[l]=0;
}

int main(int argc,char**){
    listar=argc>1;
    long long nt=0,nd=0;
    for(n=5;n<=18;++n) {
        perfiles=especiales=inversos=sin_color=0;
        perfiles_desde(n-1,0,0,tr(n),0,0);
        cout<<n<<" sin color "<<sin_color<<" orientados "<<perfiles
            <<" compartidos "<<especiales<<" invertidos "<<inversos<<endl;
        nt+=perfiles;nd+=especiales;
    }
    cout<<"total "<<nt<<" compartidos "<<nd<<endl;
}
