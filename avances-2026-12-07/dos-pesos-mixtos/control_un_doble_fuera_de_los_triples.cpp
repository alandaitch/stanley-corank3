// Control de UN_DOBLE_FUERA_DE_LOS_TRIPLES.md. C++17 con aserciones activas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <utility>
#include <vector>
using namespace std;
using Lista=vector<int>;
int s;
Lista c;
long long perfiles,uniformes,refinados,opciones;
int pares(int n){return n*(n-1)/2;}
int techo(int a,int b){return a/b+(a%b>0);}
int piso(int a,int b){return -techo(-a,b);}
struct Cotas{
    int dmax=-1,fmin=100000000,Y=0,U=-100000000,V=100000000;
};
struct Intervalo{int y,a,d;};
set<pair<int,int>> pendientes;

void ensayar(int b,int g,int C,int B,int G,const Cotas& L){
    pendientes.clear();
    int r=(b+g?0:s);
    int Rmin=max(1,3*b+g+max(0,techo(s-2-C+3-g,2)));
    vector<Intervalo> casos;
    for(int y=L.Y+r;y>=-B;--y){
        int m=y-r; // y_0
        int d=min({r+L.dmax,piso(2*B-L.fmin-r+3*y,8),r+piso(L.U-m,12),
                   r+piso(6*(B-3*r)-L.V+7*m,24)});
        int a=max(r,y+Rmin);
        for(int i=0;m>0;i++){assert(i<int(c.size()));m-=c[i];a=max(a,y+i+1);}
        if(a<=d)casos.push_back({y,a,d});
    }
    auto limpiar=[&](){
        casos.erase(remove_if(casos.begin(),casos.end(),
            [](Intervalo i){return i.a>i.d;}),casos.end());
    };
    for(int z=0;z<=(b+g?2:1)&&!casos.empty();++z){
        int G1=G+3*z,W1=s+G1,delta=z*s;
        for(int orden=0;orden<6&&!casos.empty();orden++){
            Lista lista=c;
            if(orden==1)reverse(lista.begin(),lista.end());
            if(orden==2)sort(lista.begin(),lista.end(),[](int a,int b){
                return a%2==b%2?a>b:a%2<b%2;
            });
            if(orden>=3)sort(lista.begin(),lista.end(),[&](int a,int b){
                return (a<orden)==(b<orden)?a>b:a<orden;
            });
            Lista h;
            if(orden==4)while(int(h.size())<s-C)h.push_back(W1-int(h.size()));
            for(int v:lista)h.insert(h.end(),v,W1-int(h.size())-v);
            while(int(h.size())<s)h.push_back(W1-int(h.size()));
            assert(accumulate(h.begin(),h.end(),0)==B+3*delta);
            int cap=0;
            for(int x=1;x<s;x+=2)cap+=h[x]/2;
            for(auto& i:casos)if(i.y+delta<=0&&L.fmin+r+delta>=W1+s)
                i.a=max(i.a,cap+1-delta);
            limpiar();
            // La primera franja empieza en j. La segunda empieza allí,
            // o en 1 si se retira una terna y su ancho se da con signo negativo.
            auto probar=[&](int l,int m,int j,int w,int w2){
                if(casos.empty())return;
                int n=0,A2=0,prev=0;
                for(int x=0;x<s;x++){
                    int j2=w2<0?1:j;
                    int d=3*((x>=j&&x<j+w)+(x>=j2&&x<j2+abs(w2)));
                    if(h[x]<d)return;
                    A2+=(h[x]-d)/2;
                    if(x%2){
                        n+=max(0,h[x]-max(prev,d))/2;
                        A2-=abs(prev-d)%2;
                    }
                    prev=d;
                }
                for(auto& i:casos){
                    int o=l-m-i.y-delta;
                    if(o<0||(o>0&&A2<o))continue;
                    int izq=l-delta,der=izq+(o?min(n,(A2-o)/2):n);
                    if(izq<=i.d&&i.d<=der)i.d=izq-1;
                    else if(izq<=i.a&&i.a<=der)i.a=der+1;
                }
                limpiar();
            };
            probar(0,0,0,0,0);
            if(G1>=3)for(int w=1;w<=s&&!casos.empty();w++)probar(w,0,s-w,w,0);
            for(int w=2;w<=s&&!casos.empty();w++)probar(w-1,1,0,w,0);
            for(int w=3;w<=s&&!casos.empty();w++){
                probar(2*w-1,1,0,w,w);
                if(w>=4)probar(2*w-2,1,0,w,1-w);
                if(w>=8)probar(2*w-1,0,0,w,w);
                if(w>=9)probar(2*w-2,0,0,w,1-w);
            }
            for(int w=2;w<=s&&!casos.empty();w++)
                for(int k=2;k<=w&&!casos.empty();k++)probar(w+k-2,2,0,w,k);
        }
    }
    for(auto i:casos)for(int d=i.a;d<=i.d;d++)pendientes.insert({i.y,d});
}

// §5.3. Las etiquetas se recorren en orden (0,0), (0,1), (2,0), (2,1), (3,0), (3,1).
struct Estado{
    int maxL=0,p=0,bx=0,ux=0,ub=0,ut=0,paresu=0,d0=0,y0=0,b5=0,t5=0,b4=0,t4=0;
    Lista us,usx;
};
void refina(int b,int i,int lo,Estado e){
    int X=s-2,n=c.size();
    if(e.p+n-i<3||e.ux>X||e.ub>b*X||e.paresu>pares(X)||e.bx>b)return;
    if(i<n){
        for(int h=lo;h<6;h++){
            int q=h<2?0:(h<4?2:3),x=h%2;
            if(q==2&&!b)continue;
            int l=c[i]+4-q,u=l-2*x;
            Estado a=e;
            a.p+=q==3&&x;
            a.bx+=q==2&&x;
            a.ux+=u*x;
            a.ub+=u*(q==2);
            a.ut+=u*(q==3);
            a.paresu+=pares(u);
            a.d0+=(c[i]+1)*(q!=3);
            a.y0+=c[i]*(q!=3);
            a.b5+=q==2&&l>=5;
            a.t5+=q==3&&l>=5;
            a.b4+=q==2&&l>=4;
            a.t4+=q==3&&l>=4;
            if(!x)a.maxL=max(a.maxL,u);
            if(u>=2)a.us.push_back(u);
            if(x&&u)a.usx.push_back(u);
            refina(b,i+1,i+1<n&&c[i+1]==c[i]?h:0,a);
        }
        return;
    }
    if(e.ut>e.p*X)return;
    if(e.t5+min(b,e.b5)<2&&!(e.b4&&e.t4>=e.p))return;
    int x0=X-e.ux,b0=b*X-e.ub,Q=pares(X)-e.paresu,r=b?0:s;
    ++opciones;
    for(int x2=0;x2<=min(x0/2,Q);x2++)for(int b2=0;b2<=min(b0/2,Q-x2);b2++){
        for(auto [y,d]:pendientes){
            int n4=d-(r+e.d0+b-e.bx+b2+x2);
            int n3=r+e.y0-(x0-2*x2)-(b0-2*b2)-y;
            int n2=Q-x2-b2-6*n4-3*n3;
            if(min({n2,n3,n4})<0)continue;
            Lista us=e.us;
            us.insert(us.end(),n2+x2+b2,2);
            us.insert(us.end(),n3,3);
            us.insert(us.end(),n4,4);
            sort(us.rbegin(),us.rend());
            assert(us.size()>=2);
            if(int(us.size())<2+(us[0]-1)*(us[1]-1))continue;
            Lista xx=e.usx;
            xx.insert(xx.end(),x2,2);
            xx.insert(xx.end(),x0-2*x2,1);
            sort(xx.rbegin(),xx.rend());
            int mx=max({e.maxL,4*int(n4>0),3*int(n3>0),2*int(n2+b2>0)});
            if(mx>int(xx.size()))continue;
            int mxpares=0;
            for(int t:xx)mxpares+=t>=2;
            if(xx.size()>1&&int(us.size())<mxpares+xx[0]*xx[1])continue;
            assert(false); // No se alcanza.
        }
    }
}

void visita(int b,int g,int C,int S){
    int n=c.size();
    if(!b&&!g&&c[0]>s-5)return;
    Cotas L;
    auto toma=[&](int r1,int r2,int r3,int w,int pmin,int pmax){
        if(r2>b||r1>g||r3>pmax||r2+r3+r1>n)return;
        if(r3&&c[r3-1]<w-1)return;
        if(r2&&c[r3+r2-1]<w-2)return;
        int E=0;
        for(int p=1;p<=pmax&&p+r1+r2<=n;p++){
            E+=c[n-p]-1;
            if(p<max(pmin,r3))continue;
            int ct=0,cd=r2*(w-2),faltan=r3;
            for(int i=n-1;i>=0&&faltan;i--)
                if(c[i]>=w-1){ct+=c[i];faltan--;}
            assert(!faltan);
            // Omitir los r3 cortes ya escogidos.
            int resto=p-r3;
            for(int i=n-1;i>=0&&resto;i--){
                if(c[i]>=w-1&&faltan<r3){faltan++;continue;}
                ct+=c[i];--resto;
            }
            assert(!resto&&ct>=p+E);
            if(ct+cd+r1>C)continue;
            int h=p+b+g+s-3-E,h2=2*(p+b+g-1)+s-2+C-ct;
            int P=s*(s-1+2*b+2*g)-S-4*C+2*cd+3*ct;
            int Q=s*(s-1+5*b+2*g)+5*C-S-cd-6*ct;
            int D=piso(Q+2*h,12);
            int F=max(techo(P-4*h,3),(s-2)*(b+g)-2*(p-1)+3*g);
            L.U=max(L.U,Q+h2);L.V=min(L.V,P-2*h2);
            L.dmax=max(L.dmax,D);L.fmin=min(L.fmin,F);L.Y=max(L.Y,C-ct);
        }
    };
    toma(3,0,0,4,3,n);
    for(int j=0;j<=2;j++)toma(0,j,2-j,5,3,n);
    for(int p=3;p<=n;p++)for(int j=1;j<=min(b,p+1);j++)toma(0,j,p+1-j,4,p,p);
    if(L.dmax<0)return;
    ++perfiles;
    int G=2*b+g-1+3*int(b+g==0),B=s*G+(s*(s+1)-S-C)/2;
    if(b+g&&L.fmin-L.Y>=2*(2*s+G+(G>=3?3:5))){++uniformes;return;}
    ensayar(b,g,C,B,G,L);
    if(pendientes.empty())return;
    ++refinados;
    assert(!g&&b<=1);
    refina(b,0,0,Estado());
}

void rec(int C,int S,int tope){
    if(c.size()>=3)for(int bg=0;(s-6)*bg<6*s+4;bg++)
        for(int b=0;b<=bg;b++)visita(b,bg-b,C,S);
    for(int i=1;i<=tope&&C+i<=s;i++){
        c.push_back(i);
        rec(C+i,S+i*i,i);
        c.pop_back();
    }
}
int main(){
    cout<<"s perfiles uniformes refinados etiquetados"<<endl;
    long long a=0,b=0,d=0,e=0;
    for(s=8;s<=30;s++){
        perfiles=uniformes=refinados=opciones=0;
        rec(0,0,s-4);
        cout<<s<<' '<<perfiles<<' '<<uniformes<<' '<<refinados<<' '<<opciones<<endl;
        a+=perfiles;b+=uniformes;d+=refinados;e+=opciones;
    }
    cout<<"Total "<<a<<' '<<b<<' '<<d<<' '<<e<<endl;
}
