// Control independiente de Tres cortes para los triples de rango tres.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <map>
#include <vector>
using namespace std;

int P(int x){return x*(x-1)/2;}
int techo(int x,int d){assert(d>0);return x/d+int(x%d>0);}
int piso(int x,int d){return -techo(-x,d);}
int pos(int x){return max(0,x);}
struct Terna{
    int i,l,p;
    int c()const{return i+2*l+3*p-4;}
    int puntos()const{return i+l+p;}
    int s()const{return p==0?c():p==1?i+l-1:i;}
};
using Lista=vector<Terna>;
long long primero,segundo,casos,comunes,rects,lineas;
int u,b,t,m,tau,W,n,S,bes,B,K,D0;
struct Filtro{
    int T,Q,Z,r0,P1,P2,P3,s,e,ip,lp,pp,C,al,ms;
    int H,f,L,Y,F3,m0,lo,hi;
    int G0,Es;
    bool tomar(const Lista &ls,const Filtro *ant=nullptr){
        if(ls.size()==2){
            auto a=ls[0],d=ls[1];
            if(pos(a.i+d.i-u)+pos(a.l+d.l-b)+pos(a.p+d.p-t)>1)return false;
        }
        int maxp=0;
        auto cmin=ls.back().c();
        int i2=u+3,l2=b+3,p2=t+3;
        ip=u;lp=b;pp=m;
        T=tau+t-1;Q=P(t);Z=b*t;P1=P(u);P2=u*b;P3=P(b);
        r0=ms=m0=f=0; s=S;e=W; H=P(W+1);
        F3=t*(n-2);
        int tres=u*W;
        for(auto a:ls){
            int i=a.i,l=a.l,p=a.p,c=a.c(),v=n-a.puntos();
            if(v<6||i>u-pos(2*t+b-9)||p>m)return false;
            if(p==m?l<bes:bes>b-l+1)return false;
            if(c<2||i<0||l<0||p<0||l>b)return false;
            T-=pos(p-1); Q-=P(p);Z-=l*p; P1-=P(i);P2-=i*l;P3-=P(l);
            s-=a.s(); e-=c; r0+=p==0;ms+=a.s()+(p?0:2-l);
            maxp=max(maxp,p);
            ip=min(ip,u+1-i);lp=min(lp,b+1-l);pp=min(pp,t+1-p);
            i2-=i;l2-=l;p2-=p;
            H-=P(c+1);tres-=i*c;
            f=max(f,i*v-P(v)+(u-i)*(n-v-1));
            m0=max(m0,(b-l)*pos(i-v+1)+(u-i)*pos(l-v+1));
            F3-=p*(n-v-2);
        }
        if(min({T,Q,Z,P1,P2,P3,s,e})<0)return false;
        ip=min(ip,i2);lp=min(lp,l2);pp=min(pp,p2);
        if(T>Q||pp*T<2*Q)return false;
        C=min({cmin,e-2*pos(T-pos(pp-1)),s+pos(3*pp+2*lp-4)});
        if(C<2||(maxp<m&&C<3*m+2*bes-4))return false;
        ip=min({ip,s+4,C+4});lp=min(lp,(C+4)/2);
        al=max(ip+3,min(C,ip+2*lp-1));
        H-=max(3*T,9*Q-6*T+Z);
        f=max(f,techo(tres-min(ip*e,(C+4)*s),3));
        m0=max(m0,P2-lp*s-2*P1);
        int d=Q>T?techo(2*pp*(Q-T),pp-1):0;
        F3-=max(d,maxp<m?m*(m-2+bes):0);
        Y=F3-m0;
        lo=tau-r0-P1/3-P2-P3;
        hi=tau-r0-techo(pos(P2-lp*s),2);
        if(ant){
            f=max(f,ant->f);Y=min(Y,ant->Y);
            lo=max(lo,ant->lo);hi=min(hi,ant->hi);
            H=min(H,ant->H);
        }
        G0=2*(P1+P2);
        Es=pos(al-6)*s;
        L=max({techo(f-Y,2),techo(3*f-H-4*hi,5),
              ms+techo(G0-Es,6)-n+2,
              ms-S+s+techo(G0-al*s,6)+b-2*tau-b*t});
        if(ant)L=max(L,ant->L);
        return true;
    }
    bool colores()const{return f>=W+K-2&&(f>=2*(W+K)-7||L>=W+K-3);}
    int lambda(int sig,int m1,int R)const{
        return max({L,techo(3*f-H-4*sig,5),ms+techo(G0+4*m1-Es,6)-n+2,
                   ms+P1+P2-4*R-(al-2)*s/2-n+2});
    }
    bool negativo(int sig,int lim)const{
        int Lp=W+min(K,W%2?(W/2-tau-t+2):(S/2));
        int d=techo(pos(Lp+9-lim),4),h=W/6,w8=B>=8?K:K-7;
        return (!d||(f>=2*Lp+25&&6*d+4<=w8))&&7*d+3*h<=-sig&&
               lim-4*sig>=Lp+4*K+12*h+12*d+9;
    }
};
template<class T>void composiciones(int c,int im,int lm,int pm,T f){
    for(int i=0;i<=im&&i<=c+4;i++){
        int a=c+4-i;
        for(int p=a%2;p<=pm&&3*p<=a;p+=2){
            int l=(a-3*p)/2;
            if(l<=lm)f(Terna{i,l,p});
        }
    }
}
void perfil(Terna a,Filtro &r);
void resumen(int);
void contar(){
    for(u=1;u<=34;++u){
        for(b=0;b<=u+1;++b)
        for(t=3;2*t+b<=u+7;++t){
            W=u+2*b+3*t-4; n=u+b+t;
            if(W<44)continue;
            for(m=2;m<t;++m){
                int ini=max((m-1)*(t-m),techo((t-1)*(t-m),m));
                for(tau=ini;tau<=P(t-1)-P(m-1);++tau){
                    S=u+t-m-b-2*tau;
                    if(S<0)break;
                    bes=m==2?0:pos(b-S/(m-2));
                    int k=max({8,2*(tau+t-m),pos(2*t+b-9)+3*(t-m)});
                    for(K=W-3*m-2*bes+4;K>=k;--K){
                        B=W-K;
                        D0=max(K*(m-1),(t-m)*u+m*(2*tau-t+2)-t-tau);
                        composiciones(B,u,b,m,[](Terna a){
                            Filtro r;
                            if(!r.tomar({a}))return;
                            ++primero;
                            perfil(a,r);
                        });
                    }
                }
            }
        }
        if(u>=14)resumen(u);
    }
}

struct Meta{int d,a,b;};
using Metas=vector<Meta>;
long long vacios,tramo,metasN,normales;
Metas objetivos(const Filtro& r,bool inicio=false){
    int M=W/3;
    int inferior=max(r.lo,techo(r.f+5-2*r.H,8));
    if(r.L>=max(W+2*M,2*K+W+2-M))inferior=max(inferior,1-M);
    Metas metas;
    if(r.Y<1||inferior>r.hi){
        vacios+=inicio;
        return metas;
    }
    for(int d=inferior;d<=r.hi;++d){
        int R=tau-d-r.r0;
        int m1=max(r.m0,techo(12*R-2*r.P1-5*r.P2-12*r.P3,7));
        int la=r.lambda(d,m1,R);
        int a=max(D0,1-d);
        int b=min({r.Y,r.F3-m1,piso(2*r.H-r.f+8*d,5),piso(r.H-la+4*d,3)})-d;
        if(a<=b&&!r.negativo(d,la))metas.push_back({d,a,b});
    }
    return metas;
}

struct Intervalo{
    short a=9000,b=-9000;
    // Conservar menor inicio en el recorrido de celdas.
    void bajo(int lo,int hi){
        if(lo<=b+1&&hi+1>=a){a=min(lo,int(a));b=max(hi,int(b));}
        else if(lo<a){a=lo;b=hi;}
    }
    // Conservar mayor final en la concatenación de bloques.
    void alto(int lo,int hi){
        if(lo<=b+1&&hi+1>=a){a=min(lo,int(a));b=max(hi,int(b));}
        else if(hi>b){a=lo;b=hi;}
    }
};
vector<Meta> caja[3][9][61];
void construir(int modo,int h){
    // La cifra menos significativa es el extremo superior de la columna.
    int pot[9]={1};
    for(int i=1;i<=h;++i)pot[i]=3*pot[i-1];
    int N=pot[h];
    using Fila=vector<Intervalo>;
    vector<Fila> antes(N),despues(N);
    antes.back()={{0,0}};
    for(int w=1;w<=60;w++){
        for(int j=0;j<h;j++){
            for(auto &v:despues)v.clear();
            for(int s=0;s<N;s++){
                const auto &a=antes[s];
                if(a.empty())continue;
                int der=s/pot[j]%3,arr=j?s/pot[j-1]%3:2;
                int val=1+min(der,arr);
                bool seguro=(w>1||modo>0)&&(j>0||modo>1);
                auto agregar=[&](int v){
                    int z=s+pot[j]*(v-der),d=v==2,k=v==1;
                    auto &b=despues[z];
                    if(b.size()<a.size()+d)b.resize(a.size()+d);
                    for(size_t i=0;i<a.size();i++)if(a[i].a<=a[i].b)
                        b[i+d].bajo(a[i].a+k,a[i].b+k);
                };
                agregar(0);
                if(val==1||(val==2&&seguro))agregar(val);
            }
            antes.swap(despues);
        }
        if(w<3)continue;
        Fila sum(h*w+1);
        for(auto &v:antes)
            for(size_t i=0;i<v.size();i++)if(v[i].a<=v[i].b)
                sum[i].bajo(v[i].a,v[i].b);
        for(int sig=-28;sig<=h*w;sig++){
            int ini=-1;
            for(int i=0;i<=h*w+1;i++){
                bool ok=i<=h*w&&sum[i].a<=i-sig&&i-sig<=sum[i].b;
                if(ok&&ini<0)ini=i;
                if(!ok&&ini>=0){caja[modo][h][w].push_back({sig,ini,i-1});ini=-1;}
            }
        }
        rects+=caja[modo][h][w].size();
    }
}
void preparar(){
    for(int h=2;h<=8;h++)for(int modo=0;modo<3;modo++)construir(modo,h);
    printf("Intervalos en rectángulos %lld\n",rects);fflush(stdout);
}

const int qneg=185,qpos=32,dim=qneg+qpos+1;
struct Serie{
    array<Intervalo,dim>v;
    int a=dim,b=-1;
    void sumar(const Serie& p,int d,int l,int r){
        if(r<l)return;
        int i=max(0,p.a+d),j=min(dim-1,p.b+d);
        if(i>j)return;
        a=min(a,i);b=max(b,j);
        for(int z=i;z<=j;z++){
            auto q=p.v[z-d];
            if(q.a<=q.b)v[z].alto(q.a+l,q.b+r);
        }
    }
};
map<array<int,5>,Serie> cache;
const Serie& tabla(int A,int B,int C,int c){
    array<int,5> key{W,A,B,C,c};
    auto it=cache.find(key);
    if(it!=cache.end())return it->second;
    int alto=A+B+C+pos(W-A-B-C-c);
    assert(alto<=W&&A+B+C<=W&&A>0);
    vector<Serie> dp(alto+1);
    dp[0].v[qneg]={0,0};
    dp[0].a=dp[0].b=qneg;
    for(int j=1;j<=alto;j++){
        int w= W-(j<=A?A:j<=A+B?A+B:j<=A+B+C?A+B+C:j-1+c);
        int borde= j<=A?j:j<=A+B?j-A:j<=A+B+C?j-A-B:0;
        int salto= j==A?B:j==A+B?C:0;
        auto &S=dp[j];
        for(int i=0;2*i<=w;++i){
            S.sumar(dp[j-1],-i,0,0);
            if(j>=2)S.sumar(dp[j-2],-i,i,i);
        }
        if(j>=3){
            S.sumar(dp[j-3],-1,1,w-1);
            if(borde>=3)S.sumar(dp[j-3],0,1,w);
        }
        for(int h=2;h<=j;h++){
            if(h>=5&&w>=3)S.sumar(dp[j-h],-1,2,h*(w/3)-1);
            if(h%3==0&&w>=5)S.sumar(dp[j-h],-1,2,w*(h/3)-1);
        }
        if(w>=3)for(int h=2;h<=min(j,8);h++){
            auto incluir=[&](int mode,int width){
                for(auto [d,a,b]:caja[mode][h][min(60,width)])S.sumar(dp[j-h],d,a,b);
            };
            incluir(borde>=h,w);
            if(borde>=h&&salto>=3)incluir(2,min(salto,w));
        }
    }
    lineas+=alto;
    return cache[key]=dp[alto];
}
bool sirve(const Metas& m,int a,int b,int c,int r){
    if(m.empty())return true;
    auto &z=tabla(a,b,c,r);
    for(auto [d,l,u]:m){
        if(d< -qneg||d>qpos)return false;
        Intervalo t=z.v[qneg+d];
        if(t.a>l||t.b<u)return false;
    }
    return true;
}

long long sondas,exitos,finales;
void perfil(Terna a,Filtro&r){
    assert(r.colores());
    auto metas=objetivos(r,true);
    if(sirve(metas,B,0,0,r.C))return;
    ++tramo;
    for(int x=2;x<=r.C;++x){
        int zmax=min(x,K-x-2*pos(r.T-min(t-1,2*r.pp-2)));
        if(zmax<2)continue;
        if(sirve(metas,B,x,0,zmax)||sirve(metas,x,B,0,zmax))continue;
        ++sondas;
        composiciones(x,r.ip,r.lp,r.pp,[&](Terna d){
            Filtro p;
            if(!p.tomar({a,d},&r))return;
            ++segundo;
            auto m2=objetivos(p);
            if(sirve(m2,B,x,0,p.C)||sirve(m2,x,B,0,p.C))return;
            ++exitos;
            int desde=max(2,max(a.p,d.p)<m?3*m+2*bes-4:0);
            for(int z=desde;z<=p.C;z++){
                int c0=min(z,K-x-z-2*pos(p.T-min(t-1,2*p.pp-2)));
                if(c0<0)continue;
                ++finales;
                auto q=p;
                q.H=min(p.H,P(W+1)-P(B+1)-P(x+1)-P(z+1));
                auto m3=objetivos(q);
                if(sirve(m3,B,x,z,c0)||sirve(m3,x,B,z,c0)||
                   sirve(m3,z,B,x,c0)||sirve(m3,B,z,x,c0))continue;
                fprintf(stderr,"Pendiente %d %d %d %d %d B=%d x=%d z=%d c=%d\n",
                        u,b,t,m,tau,B,x,z,c0);
                assert(false);
            }
        });
    }
}
void resumen(int u){
    printf("%d %lld %lld %lld %lld %lld %lld %lld %zu\n",u,primero,vacios,
           primero-vacios-tramo,tramo,segundo,exitos,finales,cache.size());
    fflush(stdout);
}
int main(){
    preparar();
    puts("u primera sin_ensayo uno desgloses segunda tres longitudes tablas (acumulados)");
    contar();
    printf("Primera etiqueta %lld, vacíos iniciales %lld, primer corte %lld\n",
           primero,vacios,primero-vacios-tramo);
    printf("Desgloses %lld, segundos cortes por etiquetar %lld, segundas etiquetas %lld\n",
           tramo,sondas,segundo);
    printf("Desgloses finales %lld, terceros cortes %lld\n",exitos,finales);
    printf("Tablas de filas %zu, filas procesadas %lld\n",cache.size(),lineas);
    assert(primero==894767&&vacios==733853&&tramo==17646&&segundo==8170);
    assert(exitos==251&&finales==2001&&cache.size()==17027);
}
