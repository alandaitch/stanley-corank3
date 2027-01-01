// Control independiente de Once unitarios.
// Adapta mi control anterior de Doce unitarios.
#include <fstream>
#include <map>
#include <functional>
#include <bitset>
#ifdef NDEBUG
#error Habilitar aserciones
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using LL=long long;
using List=vector<int>;
static int Q(int x){return x*(x-1)/2;}
static int up(int a,int b){return a/b+int(a%b>0);}

static const int from8[]={13,14,18,21,23,27};
static const int to8[]={13,16,20,22,26,29};
static List altura8(401,10000);
static void certificar8(){
    // Estados de fila anteriores, leídos de derecha a izquierda.
    // Para cada fila y k guardamos en bits los posibles números de marcas.
    using mask=bitset<64>;
    using DP=vector<array<mask,30>>;
    map<string,int> indice;
    vector<string> fila;
    vector<List> siguiente;
    auto num=[&](string v){
        if(!indice.count(v)){
            indice[v]=fila.size();
            fila.push_back(v);
        }
        return indice.at(v);
    };
    num("99999999");
    for(int m=0;m<(int)fila.size();m++){
        siguiente.emplace_back();
        function<void(string)> construir=[&](string v){
            int j=v.size();
            if(j==8){siguiente[m].push_back(num(v));return;}
            int u=fila[m][j]-'0',d=j?v.back()-'0':9;
            if(u==0&&d==0)return;
            if(j<7&&u&&d)construir(v+"0");
            if(min(u,d)<3&&(min(u,d)==0||(j&&m)))construir(v+char('1'+min(u,d)));
        };
        construir("");
    }
    DP actual(fila.size());
    actual[0][0].set(0);
    int cuantos=0;
    altura8[0]=0;
    for(int n=1;n<=20;n++){
        DP prox(fila.size());
        for(int j=0;j<(int)fila.size();j++) for(int l:siguiente[j]){
            int k=count(fila[l].begin(),fila[l].end(),'3');
            int t=count(fila[l].begin(),fila[l].end(),'0');
            for(int x=k;x<30;x++)
                prox[l][x]|=actual[j][x-k]<<t;
        }
        actual.swap(prox);
        if(n<10||n%2) continue;
        for(int k=from8[n/2-5];k<=to8[n/2-5];k++){
            bool ok=false;
            for(int j=1;j<(int)fila.size();j++) if(fila[j].find('0')==string::npos)
                for(int t=1;t<64;t++) if(actual[j][k][t]){
                    int c=8*n-3*t-k;
                    ok|=2*t-2*c+k<=0&&c<=2*k&&4*c>=8*n+k;
                }
            assert(ok);
            cuantos++;
            for(int j=k;j<=400;j++)altura8[j]=min(altura8[j],altura8[j-k]+n);
        }
    }
    cout<<"Piezas de ocho existentes "<<cuantos<<endl;
}
// Palabras de la tabla del §2, leídas de derecha a izquierda por filas.
struct Tile{int n,k,c,m,f;string word;};
static const Tile tiles[]={
    {4,3,7,-2,1,"010101121212012323120123"},
    {8,8,15,-6,2,"010101121212012323123012012123123012012123123230"},
    {6,6,11,-4,2,"010101121212012323123012012123123230"},
    {10,10,18,-5,1,"010101121212012323123012012123123230012011123101012212123323"},
    {10,11,18,-5,2,"010101121212012323123012012123123230012011123122012233123301"},
    {12,12,22,-7,1,"010101121212012323123012012123123012012123123230012011123101012212123323"},
    {12,13,22,-7,2,"010101121212012323123012012123123012012123123230012011123122012233123301"},
    {14,14,26,-9,1,"010101121212012323123012012123123201012312123012012123123230012011123101012212123323"},
    {14,15,26,-9,2,"010101121212012323123012012123123230012011123122012233123301012012123101012212123323"},
    {14,16,25,-6,2,"010101121212012323123012012123123230012011123122012233123301012310123011012122123233"},
};
static List P[2164];
static constexpr int INF=1000000;
static void prepare(){
    for(auto &a:tiles){
        assert(a.word.size()==size_t(6*a.n));
        array<int,4> cnt={};
        vector<int> current(6*a.n,11);
        for(int i=0;i<6*a.n;i++){
            if(a.word[i]=='0') current[i]=0;
            if(i<6 || i%6==0) assert(a.word[i]<='1');
        }
        for(int age=0;age<3;age++) for(int i=0;i<6*a.n;i++) if(current[i]==age){
            if(i+6<6*a.n) current[i+6]=min(current[i+6],age+1);
            if(i%6!=5) current[i+1]=min(current[i+1],age+1);
        }
        for(int i=0;i<6*a.n;i++){
            assert(a.word[i]-'0'==current[i]);
            cnt[current[i]]++;
        }
        assert(cnt[3]==a.k && cnt[2]==a.c && cnt[1]+a.k-2*a.c==a.m && 2*cnt[0]-cnt[1]==a.f);
        assert(a.m<=0&&a.c<=2*a.k+(a.n==4)&&4*a.c-6*a.n>=a.k);
    }
    // Precalcular todos los perfiles óptimos de una franja, por mochila.
    for(int i=0;i<=2163;i++) P[i].assign(401,INF),P[i][0]=0;
    for(auto &a:tiles)
        for(int i=a.n;i<=2163;i++)
            for(int j=0;j+a.k<=400;j++)
                P[i][j+a.k]=min(P[i][j+a.k],P[i-a.n][j]+1000*a.f+a.c);
}
struct Counts {
    LL bzero=0,special=0,mixed[2]={},t=0,r=0,s=0,r2=0,s2=0,six=0,eight=0,last=0,part=0;
} cnt;
struct Board {
    List h4,h6;
    int L,R,P;

    void init(const List &hh){
        P=R=0;
        h4.clear();h6.clear();
        for(int x=1;x<=(int)hh.size();x++){
            int h=hh[x-1];
            if(x>=2)assert(h<=hh[x-2]);
            if(x%4==0){
                h4.push_back(h/2*2);
                if(x%8==0) P+=h/8;
                R+=max(0,h/2*2-2);
            }
            if(x%6==0) h6.push_back(h);
        }
    }
    void set(int W,int K,bool sorted,int t=-1,int delta=-1,int k=0,bool left=false){
        int B=W-K;

        assert(W%2==0);
        L=sorted||left?W+K:W+(K+2)/2;
        if(t>=0){
            if(!sorted&&!left)L=min(L,W+delta/2);

        }
        int mx=t<0?B:t;
        int last=t<0?K:K-t;
        List hh;
        for(int x=1;x<=K;x++){
            int h=max(B,W-x-mx+1);
            if(sorted){
                if(x>last) h=B;
                else if(mx==0) h=W-x+1;
                else for(int y=min(last,x-1+mx);y>=x;y--){
                    if(((last-y)/(y+1-x))*mx>=last-y){
                        h=W-y;
                        break;
                    }
                }
            }else if(left&&x<=t)h=W-t;
            hh.push_back(h);
        }
        init(hh);
    }
    bool wide(int k)const{
        bitset<401> dp;
        dp.set(0);
        for(int i=1;i<(int)h4.size();i+=2){
            bitset<401> nue=dp;
            for(int j=13;j<=k;j++)if(altura8[j]<=h4[i])nue|=(dp<<j);
            dp=nue;
            if(dp[k]){cnt.eight++;return true;}
        }
        return false;
    }
    bool six(int k,int f,int c)const{
        List costs(k+1,INF);
        costs[0]=0;
        for(int h:h6){
            if(h<4) break;
            List before=costs;
            const auto &p=::P[h];
            for(int j=0;j<=k;j++)if(before[j]<INF){
                for(int a=3;a<=k-j;a++)
                    costs[j+a]=min(costs[j+a],before[j]+p[a]);
            }
        }
        if(costs[k]<INF&&costs[k]/1000<=f&&costs[k]%1000<=c){cnt.six++;return true;}
        return false;
    }
    bool together(int j,int k)const{
        int cap=0,ceiling=100000,left=j;
        for(int i=0;i<(int)h4.size();i+=2){
            int use=i+1<(int)h4.size()?min(left,h4[i+1]/8):0;
            int base=8*use;
            left-=use;
            for(int a=i;a<=i+1&&a<(int)h4.size();a++){
                int level=min(ceiling,h4[a]);
                assert(base<=level);
                if(level-base<4) ceiling=base;
                else {
                    cap+=level-base-2;
                    ceiling=level;
                }
            }
        }
        return left==0&&cap+12*j>=k;
    }
};

static bool works(const Board &b,int K,int D,int lowH,int k,int F,int m,int c){
    int H=max(lowH,8*k+up(3*m+F-k,2));
    int R=max(b.R,up(H-3*D,4)), P=max(b.P,up(H-7*D,64));
    auto diff=[&](int bound){return max(0,2*b.L+k-bound-3*m)/8;};
    auto strips=[&](int bound){return R>=k&&!diff(bound)&&k+D+2*(k==1)<=2+bound;};
    if(strips(F)) return true;
    int j=max(up(diff(F),3),up(k-F+D-2,9));
    if(j<=P&&j>0&&12*j<=k){
        if(R>=k+4*j+2*(K/4-1) || b.together(j,k)) return true;
    }
    int p=max(j,up(k,12));
    if(p<=P && (c>=19*p || strips(max(F,up(2*lowH-8*(19*p-1)+k,4))))) return true;
    return k<=400&&diff(F)<=up(k,4)&&(b.wide(k)||b.six(k,F-D+2,c));
}
static int lowerF(int u0,int W,int K){
    int B=W-K;
    if(B==0) return up(u0*W,4);
    int best=100000000;
    for(int i=2;i<u0&&i<=B+5;i++){
        int bound=(u0-i)*W;
        if(i>=5){
            // Se elige de los dos extremos el que minimiza la función afín.
            int x=i-1>=2*(u0-i)?K:W+5-i;
            bound=max(bound,(i-1)*x+2*(u0-i)*(W+3+i-x));
        }
        best=min(best,bound);
    }
    return up(best,4);
}


static int Pmax(int n,int A,int i,int a,int j){
    int f=j*n;
    for(int x=1;x<=max(11,n+2);x++){
        int q=x*(x+1)/2;
        f=min({f,(A+n*q)/x,(Q(n)+11*q)/x,(Q(n+1)+11*q)/x-max(i,a),(Q(n+2)+11*q)/x-i-a});
    }
    return f;
}
static bool mezcla(List hh,int W,int k,int f,int m,int c,int modo);
static void particiones(int W,int K,int t,int e,int delta,int R,int k,int m,int c,int f,
                        int A,int G,int i,int a){
    cnt.last++;assert(t>0);
    List cortes{t};
    function<void(int,int)> buscar=[&](int rest,int area){
        if(2*(area-rest)<8*c+3*m+f-k)return;
        if(rest>0){
            int quedan=R+1-cortes.size();
            if(!quedan)return;
            for(int x=min(rest,cortes.back());x>=up(rest,quedan);x--){
                cortes.push_back(x);
                buscar(rest-x,area-Q(x+1));
                cortes.pop_back();
            }
            return;
        }
        int saldo=A+5*G-10*(R+1-(int)cortes.size());
        if(saldo<0||2*area<8*c+3*m+up(11*W-i*(W-K)-a*t-2*t*saldo/(t+4),4)-k)return;
        cnt.part++;
        for(int modo=0;modo<=6;modo++){
            List hh;
            int d=delta;
            auto hueco=[&](){d--;hh.push_back(W-(int)hh.size());};
            if(modo<=2)while(d)hueco();
            List v=cortes;
            if(modo==0||modo==6)reverse(v.begin(),v.end());
            if(modo==2)stable_partition(v.begin(),v.end(),[](int x){return x%2==0;});
            for(int x:v){
                int y=hh.size();
                if(modo==4&&d&&(y==5||y==7||y==11||y==15))hueco();
                hh.insert(hh.end(),x,W-(int)hh.size()-x);
            }
            while(d)hueco();
            assert((int)hh.size()==K&&accumulate(hh.begin(),hh.end(),0)==area);
            Board z;
            z.L=area;
            for(int j=1;j<K;j+=2)z.L-=4*(hh[j]/2);
            z.init(hh);
            if(modo>=5 ? mezcla(hh,W,k,f,m,c,modo-5) : works(z,K,W+K,area,k,f,m,c))return;
        }
        cerr<<"Falló "<<K<<" "<<W<<" "<<k<<" "<<t<<" "<<delta<<" "<<e<<endl;
        assert(false);
    };
    buscar(e,Q(W+1)-Q(W-K+1)-Q(t+1));
}

static void finaltest(int W,int K,int k,int u,int b,int i,int l,int f,int m,int c){
    int B=W-K,top=Q(W+1)-Q(B+1),D=W+K;
    for(int t=0;t<=min(K,B);t++){
        for(int h=0;h<=b&&2*h<=(t?t+5:0);h++){
            int a=t?t+5-2*h:0;
            int d2=u+b-a-h;
            if(t && (a>=u||d2<6||max(0,i+a-u)+max(0,l+h-b)>1))continue;
            int extra=t?(u-a)*(a+h-1)+max(a*d2-Q(d2),up((a-1)*(W-t),4)):0;
            int A=Q(u)-Q(i)-Q(a),G=u*b-i*l-a*h,Z=Q(b)-Q(l)-Q(h);
            if(min({A,G,Z})<0) continue;
            for(int e=0;e<=(t?K-t:0);e++){
                int delta=K-t-e,R=k+delta-(t>0);
                if(e>R*t)continue;
                int H=top-Q(t+1),high=H-e;
                int low=t?H-e/t*Q(t+1)-Q(e%t+1):H;
                int lz=l*(b-l);
                int c1=max({c,2*k+delta,k+lz-K+delta});
                int saldo=A+5*G+10*(e-R);
                if(saldo<0)continue;
                int e1=min(e,saldo/10);
                int j=min({u-i+1,u-a+1,u-i-a+3,t+5});
                int E=j*e1;
                if(t){
                    int n=e1/t,r=e1%t;
                    E=min(E,(t-r)*Pmax(n,A,i,a,j)+r*Pmax(n+1,A,i,a,j));
                }

                int f1=max({f,extra,i+a-u-2*Z+3*R+e,up(u*W-i*B-a*t-E,4)});
                if(8*c1+3*m+f1-k>2*high) continue;
                cnt.s++;
                Board x;
                x.set(W,K,false,t,delta,k);
                if(works(x,K,D,low,k,f1,m,c1))continue;
                x.set(W,K,true,t,delta);
                if(works(x,K,D,low,k,f1,m,c1)){cnt.s2++;continue;}
                x.set(W,K,false,t,delta,k,true);
                if(works(x,K,D,low,k,f1,m,c1)){cnt.s2++;continue;}
                particiones(W,K,t,e,delta,R,k,m,c1,f1,A,G,i,a);
            }
        }
    }
}

static void sweep(int W,int K){
    int B=W-K,D=W+K;
    int hMax=Q(W+1)-Q(B+1);
    int hMin=B?Q(W+1)-W/B*Q(B+1)-Q(W%B+1):hMax;
    Board normal,sorted;
    normal.set(W,K,false);
    if(B)sorted.set(W,K,true);
    int f0=lowerF(11,W,K);
    for(int k=1;16*k<=2*hMax-8+K&&(!B||4*k<=K*(K-1));k++){
        cnt.t++;
        if(works(normal,K,D,hMin,k,max({f0,D,k+8-K}),0,2*k))continue;
        if(!B){
            if(15*k+8*W+max(f0,k+8-K)<=2*hMax){
                cnt.bzero++;assert(works(normal,K,D,hMin,k,max({f0,D,k+8-K}),0,2*k+W));
            }
            continue;
        }
        for(int u=11;u<=11;u++){
            if((W+5-u)%2)continue;
            int b=(W+5-u)/2;
            if(b<3)continue;
            for(int z=0;z<=b&&2*z<K;z++){
                int v=K-2*z,d=K-z,l=b-z,i=u-v;
                if(d<6||Q(d)<k||i<0||u>=2*K+16)continue;
                assert(i+2*l==B+5);
                int j=min(v+1,B+5), A=i*v+Q(v), G=i*z+v*b,Z=l*z+Q(z);
                int m=v*max(0,l+1-d)+z*max(0,i+1-d);
                int c=max({2*k,k+l*z-Q(d),k+l*z-K});
                int s=max(u-2-K-(i==0),up(2*A-max(5,j-1)*K,5)-v);
                int x=max({D,f0,up(u*W-i*B-j*K,4),
                           v*(i+l-1)+max(i*d-Q(d),up((i-1)*K,4)),
                           k-v+up(2*(A+G-2*Z)-max(0,B-6)*K,B+6),k+s+m});
                if(8*c+3*m+x-k>2*hMax||15*k+3*m+x>2*(hMax-K)) continue;
                cnt.r++;
                if(works(normal,K,D,hMin,k,x,m,c)) continue;
                if(works(sorted,K,D,hMin,k,x,m,c)){
                    cnt.r2++;
                    continue;
                }
                finaltest(W,K,k,u,b,i,l,x,m,c);
            }
        }
    }
}


struct Forma {int w,h,k,f,c,m;};
static vector<Forma> formas;
static void catalogo(const char* name){
    ifstream in(name);assert(in);
    Forma p;string s;
    while(in>>p.w>>p.h>>p.k>>p.f>>p.c>>s){
        int w=p.w,h=p.h;
        assert(w>=4 && w<=8 && w%2==0 && h%2==0);
        assert(s.size()==size_t(w*h));
        LL count[4]={};
        for(int x=0;x<w;x++)for(int y=0;y<h;y++){
            int val=5;
            for(int l=0;l<=3;l++)for(int j=0;j<=l;j++)
                if(x>=j&&y>=l-j&&s[x-j+w*(y-l+j)]=='0')val=min(val,l);
            assert(val<=3 && s[x+w*y]=='0'+val);
            assert(min(x,y)>0||val<=1);
            count[val]++;
        }
        p.m=count[1]-2*count[2]+count[3];
        assert(p.k==count[3] && p.c==count[2] && p.f==2*count[0]-count[1]);
        assert(p.m<=0 && p.f>=0 && p.c<=2*p.k && 4*p.c>=w*h+p.k);
        formas.push_back(p);
    }
    cout<<"Piezas del catálogo "<<formas.size()<<endl;
    assert(formas.size()==150);
}

static void bajo10(){
    LL total=0,aceptados=0,altos=0;
    for(int z=5;z<=59;z++){
        int K=2*z+1,d=z+1;
        int l0=max(K/4+5,10*d-Q(d)-2*K+5);
        for(int l=l0;l<4*K+16;l++){
            int B=5+2*l,D=B+2*K,L=B+K+(K+2)/2;
            int s=(l-3)/4*4;
            for(int k=1;k<=min(Q(d),10*(d/2)+K+z);k++){
                int h=min(k,s-1);
                int m=max({0,l-z,l+9*z-10-2*k-2*K});
                int f=max({9+l+10*d-Q(d),9+l+up(9*K,4),k+m+9-K,up(9*K+45+4*l+m+k,5)});
                total++;
                if(f>=D)continue;
                int X=max(0,(2*L+k-f-3*m)/8);
                int p=0;
                while(3*p<X-h||12*p<k-h||9*p<k-2*h-f+D-s-2)p++;
                int n=(K-3)/8;
                int c=19*p+z*s+h-16*min(n*(s/4),p);
                assert(m>=s-2*h && f+s+h>=D && p<=n*(B/8) && c<=max(2*k,k+l*z-K));
                aceptados++;altos+=p>n*s/4;
            }
        }
    }
    cout<<"Diez unitarios en recta "<<total<<" con f<D "<<aceptados<<" altos "<<altos<<endl;
}

static void bajo8(){
    LL total=0, pila=0;
    for(int K=27;K<=103;K++)
        for(int B=2;2*B<K;B++)if((K+B)%2==0){
            int W=K+B,D=K+W,e=(2*B-4)/3, L=W+e/2, f=2*K+up(B,2);
            int P=0,u=D+e-10;
            for(int x=8;x<=K;x+=8)P+=max(B,K-x+1)/8;
            List dp(u+1,INF);
            dp[0]=0;
            for(int x=6;x<=K;x+=6)
                for(int j=u;j>0;j--)
                    for(auto &t:formas)if(t.w==6&&t.h<=max(B,K-x+1)&&t.k<=j)
                        dp[j]=min(dp[j],dp[j-t.k]+t.f-t.m);
            for(int k=1;k<=u;k++){
                total++;
                int g=max(2*K-B-3,k+7-2*B);
                int c=max(2*k,up(K*W+k-4*(D-1)+3*(2*K+1),8));
                int p=max({1,up(k-2,9),up((2*L+k-f)/8,3)});
                if(p<=P && 19*p<=c && 8*p-k/3+k%3<=g)continue;
                assert(k>=2*L-f && dp[k]<=g);
                pila++;
            }
        }
    cout<<"Máximo de ocho en recta "<<total<<" con piezas de seis "<<pila<<endl;
}

// Por suma y ancho usado, la mochila agrega tipos en altura decreciente.
static bool mezcla(List h,int W,int k,int f,int m,int c,int modo){
    int K=h.size(),L=accumulate(h.begin(),h.end(),0);
    for(int x=1;x<K;x+=2)L-=4*(h[x]/2);
    int X=max(0,2*L+k-f-3*m)/8;
    if(k==9&&K>=10&&h[3]>=10&&h[9]>=4&&c>=19&&f>=W+K+1&&X<=3){
        cnt.special++;return true;
    }
    if(W>48||k>160||X>up(k,4))return false;
    int limit=f-K-h[0]+2;
    static vector<Forma> tipos;
    if(tipos.empty()){
        tipos=formas;
        for(auto a:formas){swap(a.w,a.h);tipos.push_back(a);}
        sort(tipos.begin(),tipos.end(),[](auto a,auto b){return a.h>b.h;});
        assert(any_of(tipos.begin(),tipos.end(),[](auto p){return p.w==4&&p.h==10&&p.k==6&&p.c==12&&p.f==2;}));
    }
    int dp[25][161];
    for(int x=0;x<=K/2;x++)fill(dp[x],dp[x]+k+1,INF);
    dp[0][0]=0;
    for(auto a:tipos)if(a.f<=limit&&a.k<=k)
        for(int x=a.w;x<=K&&h[x-1]>=a.h;x+=2){
            auto pre=dp[(x-a.w)/2],pro=dp[x/2];
            for(int j=a.k;j<=k;j++)pro[j]=min(pro[j],pre[j-a.k]+a.f);
            if(pro[k]<=limit){cnt.mixed[modo]++;return true;}
        }
    return false;
}
int main(int argc,char** argv) {
    catalogo(argc>1?argv[1]:"../piezas_once_unitarios.txt");
    certificar8();
    prepare();
    bajo10();
    bajo8();
    for(int K=6;K<=103;K++)
        for(int W=max(K,12);W<21*K;W++)if(!(W%2))sweep(W,K);
    cout<<"Ternas "<<cnt.t<<" un corte "<<cnt.r<<" dos cortes "<<cnt.s<<endl;
    cout<<"Sin cortes "<<cnt.bzero<<" último nivel "<<cnt.last<<" particiones "<<cnt.part<<endl;
    cout<<"Especial "<<cnt.special<<" mezclas "<<cnt.mixed[0]<<" y "<<cnt.mixed[1]<<endl;
}
