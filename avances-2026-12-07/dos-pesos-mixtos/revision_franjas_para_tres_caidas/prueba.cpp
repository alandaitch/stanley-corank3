// Revisión independiente de Franjas para tres caídas.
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
static void lowF() {
    LL count=0;
    int m1=10000,m2=10000;
    for(int z=5;z<=51;z++) {
        int K=2*z+1,d=z+1;
        int lower=max(K+z+5,15*d-Q(d)-2*K+5);
        for(int k=1;k<=Q(d);k++) {
            int p=0;
            while(9*p<k || 24*p<k+2*K+5) p++;
            int minusM=5*(k/9)+8*(p-k/9)-(k%9)/3;
            assert(minusM==8*p-k/3);
            int J=0;
            while(8*J<minusM-13+2+2*((K+2)/2)) J++;
            int a=lower*z-Q(d)-19*p-25*J;
            int b=(K/8)*(2*lower-3)-8*p-14*J;
            assert(a>=0 && b>=0);
            m1=min(m1,a); m2=min(m2,b); count++;
        }
    }
    cout<<"F menor que D "<<count<<" márgenes "<<m1<<" "<<m2<<"\n";
}

static void stripes(){
    for(int n=2;n<=500;n++) {
        vector<string> C={"0101","1212"};
        for(int i=0;i<n-1-n%2;i++) C.push_back("0123");
        C.push_back("1230");
        if(n%2){C.push_back("0121");C.push_back("1230");}
        int w=C.size();
        // Sombras desde las marcas. Ambas franjas exteriores llevan marcas.
        vector<array<int,5>> ages(w+1);
        for(int i=1;i<=w;i++) for(int j=1;j<=4;j++)
            ages[i][j]=C[i-1][j-1]=='0'?0:20;
        for(int t=1;t<=3;t++)
            for(int i=1;i<=w;i++) for(int j=1;j<=4;j++)
                if(ages[i][j-1]<t || ages[i-1][j]<t)
                    ages[i][j]=min(ages[i][j],t);
        array<int,4> H={};
        for(int i=1;i<=w;i++) for(int j=1;j<=4;j++){
            assert(ages[i][j]==C[i-1][j-1]-'0');
            H[ages[i][j]]++;
        }
        assert(w==n+2+n%2 && H[0]==w && H[1]==2*w-n && H[2]==w && H[3]==n);
    }
    cout<<"Franjas "<<499<<"\n";
}


struct Counts {
    LL examined=0,split=0,valid=0,second=0;
} cnt;

struct Board {
    List h4;
    int L,R,P;
    void set(int W,int K,bool sorted){
        int B=W-K;
        L=sorted?W+K:W%2?W-(B%2?B:1)+K/2:W+(K+2)/2;
        P=R=0;
        h4.clear();
        for(int x=4;x<=K;x+=4){
            int h=max(B,K-x+1);
            if(sorted){
                assert(B>0);
                // Basta recorrer el posible fin del corte desde el más lejano.
                for(int y=min(K,x-1+B);y>=x;y--){
                    int low=y+1-x;
                    int count=(K-y)/low;
                    if(count*B>=K-y){
                        h=W-y;
                        break;
                    }
                }
            }
            if(!h4.empty()) assert(h4.back()>=h/2*2);
            h4.push_back(h/2*2);
            if(x%8==0) P+=h/8;
            R+=max(0,h/2*2-2);
        }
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
static bool works(const Board &b,int K,int D,int lowH,int k,int f,int m,int s,int c){
    int F=max({f,k+m+s,D});
    int H=max(lowH,8*k+up(3*m+F-k,2));
    int R=max(b.R,up(H-3*D,4)), P=max(b.P,up(H-7*D,64));
    // (6) escrito sin divisiones. Para 7, las dos cotas que contienen
    // C-q y k-F se usan directamente tras multiplicar por sus denominadores.
    auto strips=[&](int bound){
        return R>=k && 2*b.L+k<=bound+3*m && k+D+2*(k==1)<=2+bound;
    };
    if(strips(F)) return true;
    int j=max({0,up(2*b.L+k-F-3*m,24),up(k-F+D-2,9)});
    if(j>P) return false;
    if(0<j&&12*j<=k) {
        if(R>=k+4*j+2*(K/4-1)) return true;
        if(b.together(j,k)) return true;
    }
    int p=max(j,up(k,12));
    if(p>P) return false;
    if(c>=19*p) return true;
    return strips(max(F,up(2*lowH-8*(19*p-1)+k,4)));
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

static void test(int W,int K){
    int B=W-K,D=W+K,u0=W<70?20:16;
    int hMax=Q(W+1)-Q(B+1);
    int hMin=B?Q(W+1)-W/B*Q(B+1)-Q(W%B+1):hMax;
    Board b1,b2;
    b1.set(W,K,false);
    int f0=lowerF(u0,W,K);
    bool ready=false;
    for(int k=1;16*k<=2*hMax-u0+3+K&&(!B||4*k<=K*(K-1));k++) {
        cnt.examined++;
        if(works(b1,K,D,hMin,k,f0,0,u0-3-K,2*k)) continue;
        cnt.split++;
        assert(B>0);
        for(int z=0;2*z<K;z++){
            int v=K-2*z, d=K-z;
            if(d<6||Q(d)<k) continue;
            for(int l=0;2*l<=B+5;l++){
                int i=B+5-2*l,u=i+v,b=l+z;
                if(u<u0||u>=2*K+16||b<3) continue;
                int j=min(v+1,B+5), A=i*v+Q(v), G=i*z+v*b,Z=l*z+Q(z);
                int m=v*max(0,l+1-d)+z*max(0,i+1-d);
                int c=max(2*k,k+l*z-Q(d));
                int s=max(u-2-K-(i==0),up(2*A-max(5,j-1)*K,5)-v);
                int x=max({D,f0,up(u*W-i*B-j*K,4),
                           v*(i+l-1)+max(i*d-Q(d),up((i-1)*K,4)),
                           k-v+up(2*(A+G-2*Z)-max(0,B-6)*K,B+6), k+s+m});
                if(8*c+3*m+x-k>2*hMax || 15*k+3*m+x>2*(hMax-K)) continue;
                cnt.valid++;
                if(works(b1,K,D,hMin,k,x,m,s,c)) continue;
                cnt.second++;
                if(!ready){b2.set(W,K,true);ready=true;}
                if(!works(b2,K,D,hMin,k,x,m,s,c)){
                    cerr<<"Sin cubrir "<<W<<" "<<K<<" "<<k<<" "<<i<<" "<<l<<" "<<v<<" "<<z<<"\n";
                    assert(false);
                }
            }
        }
    }
}

int main(){
    lowF();
    stripes();
    for(int W=21;W<21*103;W++)
        for(int K=max(W/21+1,6);K<=min(103,W);K++) test(W,K);
    cout<<"Ternas "<<cnt.examined<<" con desglose "<<cnt.split
        <<" válidas "<<cnt.valid<<" segunda disposición "<<cnt.second<<"\n";
    assert(cnt.examined==137685053&&cnt.split==7075&&cnt.valid==600754&&cnt.second==1032);
}
