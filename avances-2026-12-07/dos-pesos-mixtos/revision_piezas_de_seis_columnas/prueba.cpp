// Revisión independiente de Piezas de seis columnas.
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
// Palabras de la tabla del §2, leídas de derecha a izquierda por filas.
struct Tile{int n,k,c,m,f;string word;};
static const Tile tiles[]={
    {6,6,11,-4,2,"010101121212012323123012012123123230"},
    {10,10,18,-5,1,"010101121212012323123012012123123230012011123101012212123323"},
    {10,11,18,-5,2,"010101121212012323123012012123123230012011123122012233123301"},
    {12,12,22,-7,1,"010101121212012323123012012123123012012123123230012011123101012212123323"},
    {12,13,22,-7,2,"010101121212012323123012012123123012012123123230012011123122012233123301"},
    {14,14,26,-9,1,"010101121212012323123012012123123201012312123012012123123230012011123101012212123323"},
    {14,15,26,-9,2,"010101121212012323123012012123123230012011123122012233123301012012123101012212123323"},
    {14,16,25,-6,2,"010101121212012323123012012123123230012011123122012233123301012310123011012122123233"},
};
static List P[70];
static constexpr int INF=100000;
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
        assert(a.m<=0&&a.c<=2*a.k&&4*a.c-6*a.n>=a.k);
    }
    // Precalcular todos los perfiles óptimos de una franja, por mochila.
    for(int i=0;i<=69;i++) P[i].assign(2*i+1,INF),P[i][0]=0;
    for(auto &a:tiles)
        for(int i=a.n;i<=69;i++)
            for(int j=0;j<int(P[i-a.n].size());j++)
                P[i][j+a.k]=min(P[i][j+a.k],P[i-a.n][j]+a.f);
}
struct Counts {
    LL t=0,r=0,s=0,r2=0,s2=0,six=0;
} cnt;
struct Board {
    List h4,h6;
    int L,R,P;
    void set(int W,int K,bool sorted,int t=-1,int delta=-1){
        int B=W-K;
        L=sorted?W+K:W%2?W-(B%2?B:1)+K/2:W+(K+2)/2;
        if(t>=0){
            if(!sorted && W%2==0) L=min(L,W+delta/2);
            if(sorted && W%2 && !(K%2) && K>2*t+2) L=min(L,2*K-2-(delta==0));
        }
        int mx=t<0?B:t;
        int last=t<0?K:K-t;
        P=R=0;
        h4.clear();h6.clear();
        int prev=W;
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
            }
            assert(h<=prev);prev=h;
            if(!(x%4)){
                h4.push_back(h/2*2);
                if(x%8==0) P+=h/8;
                R+=max(0,h/2*2-2);
            }
            if(!(x%6)) h6.push_back(h);
        }
    }
    bool six(int k,int f)const{
        List costs(k+1,INF);
        costs[0]=0;
        for(int h:h6){
            if(h<6) break;
            List before=costs;
            for(int j=0;j<=k;j++)if(before[j]<=f){
                const auto &p=::P[h];
                for(int a=6;a<int(p.size())&&a<=k-j;a++)
                    costs[j+a]=min(costs[j+a],before[j]+p[a]);
            }
            if(costs[k]<=f){cnt.six++;return true;}
        }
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
    return diff(F)<=up(k,4)&&b.six(k,F-D+2);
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
                int c1=max(c,2*k+delta);
                int f1=max({f,extra,i+a-u-2*Z+3*R+e});
                if(8*c1+3*m+f1-k>2*high) continue;
                cnt.s++;
                Board x;
                x.set(W,K,false,t,delta);
                if(works(x,K,D,low,k,f1,m,c1))continue;
                x.set(W,K,true,t,delta);
                cnt.s2++;
                if(!works(x,K,D,low,k,f1,m,c1)){
                    cerr<<"Pendiente "<<K<<" "<<W<<" "<<k<<" "<<i<<" "<<l
                        <<" "<<u<<" "<<b<<" "<<t<<" "<<a<<" "<<h<<" "<<delta<<"\n";
                    assert(false);
                }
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
    int f0=lowerF(16,W,K);
    for(int k=1;16*k<=2*hMax-13+K&&(!B||4*k<=K*(K-1));k++){
        cnt.t++;
        if(works(normal,K,D,hMin,k,max({f0,D,k+13-K}),0,2*k))continue;
        if(!B){
            assert(15*k+8*W+max(f0,D)>2*hMax);
            continue;
        }
        for(int u=16;u<=19;u++){
            if((W+5-u)%2)continue;
            int b=(W+5-u)/2;
            if(b<3)continue;
            for(int z=0;z<=b&&2*z<K;z++){
                int v=K-2*z,d=K-z,l=b-z,i=u-v;
                if(d<6||Q(d)<k||i<0||u>=2*K+16)continue;
                assert(i+2*l==B+5);
                int j=min(v+1,B+5), A=i*v+Q(v), G=i*z+v*b,Z=l*z+Q(z);
                int m=v*max(0,l+1-d)+z*max(0,i+1-d);
                int c=max(2*k,k+l*z-Q(d));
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

int main() {
    prepare();
    for(int W=17;W<=69;W++)for(int K=6;K<=W;K++)sweep(W,K);
    cout<<"Ternas "<<cnt.t<<" un corte "<<cnt.r<<" dos cortes "<<cnt.s<<"\n";
    cout<<"Segundo orden "<<cnt.r2<<" y "<<cnt.s2<<" con las piezas de seis "<<cnt.six<<endl;
}
