// Revisión independiente. Compilar con c++ -O3 -std=c++17 y aserciones activas.
#include <cassert>
#include <algorithm>
#include <map>
#include <vector>
#include <iostream>
#include <numeric>
#include <string>
using namespace std;
using V=vector<int>;
using ll=long long;
int Q(int x){return x*(x-1)/2;}
int T(int x){return Q(x+1);}
int pos(int x){return max(x,0);}
int ceilq(int x,int y){return x/y+(x%y>0);}

struct Pieza{int n,k,c,m,f; string w;};
const Pieza piezas[]={
    {6,6,11,-4,2,"010101121212012323123012012123123230"},
    {10,10,18,-5,1,"010101121212012323123012012123123230012011123101012212123323"},
    {10,11,18,-5,2,"010101121212012323123012012123123230012011123122012233123301"},
    {12,12,22,-7,1,"010101121212012323123012012123123012012123123230012011123101012212123323"},
    {12,13,22,-7,2,"010101121212012323123012012123123012012123123230012011123122012233123301"},
    {14,14,26,-9,1,"010101121212012323123012012123123201012312123012012123123230012011123101012212123323"},
    {14,15,26,-9,2,"010101121212012323123012012123123230012011123122012233123301012012123101012212123323"},
    {14,16,25,-6,2,"010101121212012323123012012123123230012011123122012233123301012310123011012122123233"},
    {4,3,7,-2,1,"010101121212012323120123"},
    {8,8,15,-6,2,"010101121212012323123012012123123012012123123230"}
};

void comprobar(){
    for(auto &p:piezas) {
        const string &s=p.w;
        assert(int(s.size())==6*p.n);
        int h[]={0,0,0,0};
        for(int i=0;i<6*p.n;i++){
            int r=8;
            if(i>=6)r=min(r,s[i-6]-'0');
            if(i%6)r=min(r,s[i-1]-'0');
            int d=s[i]-'0';
            assert(0<=d && d<4 && (!d||d==r+1));
            if(i<6||i%6==0)assert(d<=1);
            ++h[d];
        }
        assert(h[3]==p.k&&h[2]==p.c&&h[1]-2*h[2]+h[3]==p.m&&2*h[0]-h[1]==p.f);
        assert(p.n%2==0&&p.m<=0&&4*p.c>=6*p.n+p.k&&3*p.c<=7*p.k&&p.f<=p.k);
    }
    int cuenta=0, mc=1<<20, mh=mc;
    for(int d=6;d<53;d++){
        int K=2*d-1, z=d-1;
        int l=max((3*K)/4+5,12*d-Q(d)-2*K+5);
        for(int k=1;k<=Q(d);k++){
            int p=max(ceilq(k,9),ceilq(4*k+7*K+14,96));
            int j=ceilq(pos(8*p-k/3-max(10,k+11-K)+2+2*((K+2)/2)),8);
            mc=min(mc,max(2*k,k+l*z-K)-19*p-25*j);
            mh=min(mh,K/8*(2*l-6)-8*p-14*j);
            ++cuenta;
        }
    }
    assert(mc>=0&&mh>=0);
    cout<<"§2   "<<cuenta<<" pares, márgenes mínimos "<<mc<<" y "<<mh<<"\n";
}

using Coste=pair<int,int>;
const Coste infinito={100000,100000};
const int J=400;
map<V,vector<Coste>> memo;
Coste dp(const V &a,int k){
    V forma;
    for(int i=6;i<int(a.size());i+=6)if(a[i]>=4)forma.push_back(a[i]/2);
    auto &p=memo[forma];
    if(p.empty()){
        p.assign(J+1,infinito);
        p[0]={0,0};
        // Cada banda se agrega con actualizaciones ascendentes en altura.
        for(int r:forma){
            int H=min(r,2*((J+2)/3)+1); // n/2 <= (2/3) k en cada pieza
            vector<vector<Coste>> b(H+1,p);
            for(int y=2;y<=H;y++){
                b[y]=b[y-1];
                for(auto &z:piezas){
                    assert(3*z.n<=4*z.k);
                    if(y<z.n/2)continue;
                    const auto &g=b[y-z.n/2];
                    for(int i=0;i+z.k<=J;i++){
                        if(g[i]==infinito)continue;
                        Coste propuesto(g[i].first+z.f,g[i].second+z.c);
                        b[y][i+z.k]=min(b[y][i+z.k],propuesto);
                    }
                }
            }
            p.swap(b.back());
        }
    }
    return p[k];
}

ll done[5],n0,n1,n2,n3,n4,o1,o2,o3,ndp,ndp0,pendientes,sinB;
struct Tablero{
    V a;
    int P,R;
    void usar(V v){
        a=std::move(v); P=R=0;
        for(int x=4;x<int(a.size());x+=4){
            if(x>4)assert(a[x]<=a[x-4]);
            R+=2*pos(a[x]/2-1);
            if(x%8==0)P+=a[x]/8;
        }
    }
    bool combinado(int k,int j) const{
        int alto=1000000, libre=0;
        for(int x=4;x<int(a.size());x+=8){
            int n=(x+4<int(a.size())?min(j,a[x+4]/8):0);
            j-=n;
            for(int y:{x,x+4})if(y<int(a.size())){
                int t=min(alto,a[y]/2*2);
                assert(t>=8*n);
                if(t-8*n<=2)alto=8*n;
                else alto=t,libre+=t-8*n-2;
            }
        }
        return j==0&&libre>=k;
    }
};
int K,W,B,D;
struct Datos{int k,f,m,c,H;};
bool probar(const Tablero &A,int L,Datos d){
    int k=d.k;
    int H=max(d.H,ceilq(15*k+3*d.m+d.f,2));
    int R=max(A.R,ceilq(H-3*D,4));
    int P=max(A.P,ceilq(H-7*D,64));
    auto deficit=[&](int f){return pos(2*L+k-f-3*d.m)/8;};
    auto franjas=[&](int f){return k<=R&&deficit(f)==0&&f>=k+D-2+2*(k==1);};
    if(franjas(d.f)){done[0]++;return true;}
    int r=deficit(d.f);
    int j=max(ceilq(r,3),ceilq(k-d.f+D-2,9));
    int p=max(j,ceilq(k,12));
    if(j>0&&12*j<=k&&j<=P){
        if(R>=k+4*j+2*(K/4-1)||A.combinado(k-12*j,j)){done[1]++;return true;}
    }
    if(p<=P){
        if(d.c>=19*p){done[2]++;return true;}
        if(franjas(max(d.f,ceilq(2*d.H-8*(19*p-1)+k,4)))){done[3]++;return true;}
    }
    if(k>J||r>ceilq(k,4))return false;
    auto v=dp(A.a,k);
    if(v.first<=d.f-D+2&&v.second<=d.c){
        done[4]++;ndp++; ndp0+=(v.second>2*k);return true;
    }
    return false;
}
int perdida(){
    return W%2 ? W-(B%2?B:1)+K/2 : W+(K+2)/2;
}
void creciente(Tablero &A,int n,int t){
    V a(K+1,B);
    for(int x=1;x<=n;x++){
        a[x]=W-x+1;
        if(t==0)continue;
        for(int y=min(n,x+t-1);y>=x;y--){
            if(ceilq(n-y,t)<=(n-y)/(y-x+1)){a[x]=W-y;break;}
        }
    }
    A.usar(a);
}
void ultimos(Datos d,int t,int delta,int e,int R,int techo,V &partes){
    if(e){
        int sup=min(e,partes.back());
        for(int j=ceilq(e,max(R,1));R&&j<=sup;j++){
            if(2*(d.H-T(j)-e+j)<techo)break;
            partes.push_back(j);
            d.H-=T(j);
            ultimos(d,t,delta,e-j,R-1,techo,partes);
            d.H+=T(j);
            partes.pop_back();
        }
        return;
    }
    assert(2*d.H>=techo);
    n4++;
    for(int cual=0;cual<4;cual++){
        V v(partes);
        if(cual==0)reverse(v.begin(),v.end());
        if(cual==2)stable_partition(v.begin(),v.end(),[](int x){return x%2==0;});
        v.insert(cual<3?v.begin():v.end(),delta,0);
        V a={0}; int x=0;
        for(int b:v){
            int alto=W-x-b;
            a.insert(a.end(),max(1,b),alto);
            x+=max(1,b);
        }
        assert(x==K&&accumulate(a.begin(),a.end(),0)==d.H);
        int L=d.H;
        for(int i=2;i<=K;i+=2)L-=4*(a[i]/2);
        Tablero A;A.usar(a);
        if(probar(A,L,d))return;
    }
    cerr<<"Pendiente K="<<K<<" W="<<W<<" k="<<d.k<<" t="<<t<<" H="<<d.H<<"\n";
    ++pendientes;
}

// Matriz e[n][b] para n conjuntos con a lo sumo b parejas en total.
int emax[108][5500];
void precalc(){
    for(int n=1;n<=103;n++)
        for(int b=0;b<5500;b++){
            int best=100000;
            for(int q=1;q<=106;q++)best=min(best,(2*b+n*q*(q+1))/(2*q));
            emax[n][b]=best;
        }
}
Tablero uno,dos,seg[104][3];
void nivel2(Datos d,int i,int l,int u,int b,int A,int G,int Z,int U){
    for(int t=0;t<=min(K,B);t++){
        if(seg[t][0].a.empty()){
            V v(K+1);
            for(int x=1;x<=K;x++)v[x]=max(B,W-x-t+1);
            seg[t][0].usar(v);
            creciente(seg[t][1],K-t,t);
            fill(v.begin()+1,v.begin()+t+1,W-t);
            seg[t][2].usar(v);
        }
        for(int h=0;h<=(t?(t+5)/2:0);h++){
            int a=t?t+5-2*h:0;
            int d2=u+b-a-h;
            if(a>=u||h>b||d2<6||pos(i+a-u)+pos(l+h-b)>1)continue;
            int Ap=A-Q(a),Gp=G-a*h,Zp=Z-Q(h);
            if(min({Ap,Gp,Zp})<0)continue;
            int f=d.f;
            if(t)f=max(f,(u-a)*(a+h-1)+max(a*d2-Q(d2),ceilq((a-1)*(W-t),4)));
            int j=min({u-i+1,u-a+1,u-i-a+3,t+5});
            auto P=[&](int n){
                if(n==0)return 0;
                return min({n*j,emax[n][Ap],emax[u][Q(n)],emax[u][Q(n+1)]-max(i,a),emax[u][Q(n+2)]-i-a});
            };
            for(int e=0;e<=K-t;e++){
                int delta=K-t-e,R=d.k+delta-(t!=0);
                if(e>R*t)break;
                int sig=Ap+5*Gp+10*(e-R);
                if(sig<0)continue;
                int e1=min(e,sig/10);
                int lam=e1*j;
                if(t){
                    int n=e1/t,z=e1%t;
                    lam=min(lam,(t-z)*P(n)+z*P(n+1));
                }
                Datos z=d;
                z.f=max({f,ceilq(u*W-i*B-a*t-lam,4),i+a-u-2*Zp+3*R+e});
                z.c=max({d.c,2*d.k+delta,d.k+l*(b-l)-K+delta});
                int techo=8*z.c+3*d.m+z.f-d.k;
                if(techo>2*(U-T(t)-e))continue;
                n2++;
                z.H=U-T(t)-(t?(e/t)*T(t)+T(e%t):0);
                int L=perdida();
                if(W%2)L=min(L,W-(B%2?B:1)+max(1,d.k/2-2*delta));
                else L=min(L,W+delta/2);
                if(probar(seg[t][0],L,z))continue;
                int L2=(W%2&&K%2==0&&K>2*t+2)?2*K-2-(delta==0):D;
                if(probar(seg[t][1],L2,z)){o2++;continue;}
                if(probar(seg[t][2],D,z)){o3++;continue;}
                assert(t>0);n3++;
                V partes={t}; z.H=U-T(t);
                ultimos(z,t,delta,e,R,techo,partes);
            }
        }
    }
}
void nivel1(int k,int f0,int H,int U){
    if(dos.a.empty())creciente(dos,K,B);
    for(int u=13;u<=15;u++){
        int b=(W+5-u)/2;
        if(2*b+u!=W+5||b<3)continue;
        for(int i=B%2==0;i<=min(u-1,B+5);i+=2){
            int l=(B+5-i)/2,v=u-i,z=b-l,d=v+z;
            if(z<0||d<6||k>Q(d))continue;
            int A=Q(u)-Q(i),G=u*b-i*l,Z=Q(b)-Q(l);
            int j=min(v+1,B+5);
            int m=v*pos(l-d+1)+z*pos(i-d+1);
            int c=max(2*k,k+l*z-min(K,Q(d)));
            int s=max(u-2-K-(i==0),i-u+ceilq(2*A-max(5,j-1)*K,5));
            int f=max({D,f0,k+s+m,ceilq(u*W-i*B-j*K,4),
                       v*(i+l-1)+max(i*d-Q(d),ceilq((i-1)*K,4)),
                       k+i-u+ceilq(2*(A+G-2*Z)-pos(B-6)*K,B+6)});
            if(max(8*c+3*m+f-k,15*k+3*m+f+2*K)>2*U)continue;
            n1++;
            Datos datos={k,f,m,c,H};
            if(probar(uno,perdida(),datos))continue;
            if(probar(dos,D,datos)){o1++;continue;}
            nivel2(datos,i,l,u,b,A,G,Z,U);
        }
    }
}
void nivel0(){
    B=W-K; D=W+K;
    int U=T(W)-T(B);
    int H=T(W)-(B?(W/B)*T(B)+T(W%B):0);
    V v(K+1);
    for(int x=1;x<=K;x++)v[x]=max(B,K-x+1);
    uno.usar(v);
    dos.a.clear();
    for(int t=0;t<=min(K,B);t++)seg[t][0].a.clear();
    int f0=ceilq(13*W,4);
    if(B)for(int i=2;i<=min(12,B+5);i++){
        int f=(13-i)*W;
        if(i>=5){
            auto cuatro=[&](int x){return (i-1)*x+2*(13-i)*(W+3+i-x);};
            f=max(f,min(cuatro(K),cuatro(W+5-i)));
        }
        f0=min(f0,ceilq(f,4));
    }
    int sup=(2*U-10+K)/16;
    if(B)sup=min(sup,K*(K-1)/4);
    int L=perdida();
    for(int k=sup;k>=1;k--){
        n0++;
        if(probar(uno,L,{k,max({D,f0,k+10-K}),0,2*k,H}))continue;
        if(!B){
            assert(15*k+8*W+max(D,f0)>2*U);
            sinB++;
            continue;
        }
        nivel1(k,f0,H,U);
    }
}
int main(){
    comprobar();precalc();
    for(K=6;K<=103;K++)
        for(W=max(14,K);W<21*K;W++)
            nivel0();
    cout<<"Nivel 0   "<<n0<<", exclusiones sin corte "<<sinB<<"\n";
    cout<<"Nivel 1   "<<n1<<", segundo orden "<<o1<<"\n";
    cout<<"Nivel 2   "<<n2<<", segundo orden "<<o2<<", tercero "<<o3<<", juntos "<<o2+o3<<"\n";
    cout<<"Nivel 3   "<<n3<<", particiones "<<n4<<", pendientes "<<pendientes<<"\n";
    cout<<"Pilas de seis columnas   "<<ndp<<", con consumo superior a 2k "<<ndp0
        <<", formas consultadas "<<memo.size()<<"\n";
    cout<<"Cierres";for(auto x:done)cout<<" "<<x;cout<<"\n";
    assert(!pendientes);
}
