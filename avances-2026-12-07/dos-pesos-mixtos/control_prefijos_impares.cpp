// PREFIJOS_IMPARES. El primer barrido adapta el de COEFICIENTES_DE_CORTES.
// C++17 con aserciones activas.
#ifdef NDEBUG
#error Ejecutar sin -DNDEBUG
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <functional>
#include <string>
#include <numeric>
#include <vector>
using namespace std;
using Lista=vector<int>;

long long casos=0, pruebas=0;
int triangular(int x) {return x*(x+1)/2;}


using Bloques=vector<Lista>;
Bloques descomponer(const Lista& c,int delta){
    Lista o;
    Bloques b;
    auto p=[&](int x,int y){while(x>=y) b.back().push_back(x--);};
    for(int x:c) if(x%2)o.push_back(x);else{b.emplace_back();p(x,1);}
    for(int i=0;i+1<(int)o.size();i+=2) {
        int v=o[i],w=o[i+1];
        b.emplace_back();p(v,w);p(w,1);p(w-1,1);
    }
    if(delta%2) {b.emplace_back();p(o.back(),0);}
    for(int i=0;i<delta/2;++i)b.push_back({0,-1});
    return b;
}
bool probar(const Lista &c,int W,int A,int h,const Lista &P,int al) {
    ++casos;
    int r=c[0],s=W-r;

    assert((int)P.size()==W && P.back()<=1);
    Lista a,b;
    int area=0, saltos=0, L=0, prev=W;
    for(int x=0;x<W;++x) {
        int H=W-x-P[x];
        assert(H>=0 && H<=prev);
        prev=H; area+=H;
        (x%2?b:a).push_back(H);
    }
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

    int alfa=0;
    for(int y=0;y+4<=W && alfa<al;y+=4) {
        for(int i=0;i<n && b[i]>=y+4 && alfa<al;++i) {
            if(b[i+1]<y+2 && a[i+1]>y) continue;
            fijar(i,y+4);
            if(a[i+1]>y) fijar(i+1,y+2);
            ++alfa;
        }
    }
    int B=min((A-h-12*al)/8,(D-4*al)/2);
    int x=min(B/2,(L-h)/4);
    return alfa==al && Z>=B && X>=x;
}
void comprobar(const Lista&c,int W,int delta,int A,int h) {
    Bloques b=descomponer(c,delta);
    int s=W-c[0],D=triangular(s-1);
    for(int al=max(delta/2+1,(int)c.size()-1-(delta+1)/2);al<=min((A-h)/12,D/4);++al){
        sort(b.begin(),b.end(),greater<Lista>());
        bool ok=false;
        do{
            Lista P;
            for(const auto&r:b)P.insert(P.end(),r.begin(),r.end());
            ok=probar(c,W,A,h,P,al);
            if(ok)break;
        }while(prev_permutation(b.begin(),b.end()));
        assert(ok);
        ++pruebas;
    }
}
void recorrer(int s,int delta,int maximo,Lista &c) {
    if(c.size()>=2) {
        int D=triangular(s)+delta/2, impares=0;
        for(int i=1;i<(int)c.size();++i) {
            D-=triangular(c[i]);
            impares+=c[i]%2;
        }
        for(int r=c[1];r+s<=24;++r) {
            int k=impares+r%2,W=r+s,h=k/2;
            if(W%2) continue;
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


// Piezas mixtas del §4.
void mixtas(){
    auto pieza=[](const vector<string>&p,const Lista&q) {
        int v[12][9];
        for(int x=0;x<9;++x) for(int y=0;y<12;++y) v[y][x]=99;
        Lista a(q.size());
        for(int y=10;y>=0;--y) for(int x=7;x>=0;--x) {
            if(x>=4 && y==10)continue;
            int z=p[y].find('0'+x)==string::npos?
                1+min(v[y][x+1],v[y+1][x]):0;
            assert(z<(int)q.size());
            ++a[z];
            if(v[y][x+1]==99 || v[y+1][x]==99) assert(z<=1);
            if(x==0) assert(z>=(y?1:2));
            v[y][x]=z;
        }
        assert(a==q);
    };
    pieza({"","37","4","57","3","7","3","7","3","57","13"},{14,28,21,14,7});
    pieza({"","147","25","37","15","37","15","37","14","57","13"},{21,42,21});
    cout<<"Dos piezas mixtas, 168 celdas"<<endl;
}
// Extremos del §6.
void extremos(){
    int revisados=0;
    for(int W=78;W<400;W+=2) for(int s=8;s<W;++s) for(int k=5;k<=s+1;++k) {
        int f=k<=9?13:9;
        int D=min({2*k-8,(W-1-f)/3,W-s-1,max((s-f)/2,s-k)});
        if(D<2) continue;
        int A=max(W*s/2,s*(W-s)+(k-2)*(2*s-k+1)/2);
        int P=3*W+8*(k+13),V=max(W,9*D+48);
        assert(A>=k/2+V+min(3*P,P+s*(s-1)));
        ++revisados;
    }
    cout<<"Comparaciones de (4) "<<revisados<<endl;
}
// Cortes impares del §7.
using I=vector<int>;
long long profiles=0,ensayos=0;
const int Nmax=76;
int ceil8(int x){return (x+7)/8;}

void probar(I&p,int sum,int W) {
    int k=p.size(),delta=k%2,h=k/2,v=p[0],K=W-v,R=W-sum-delta;
    if(k<5 || R<0)return;
    int N=delta;
    for(int i=0;i<k;++i)N+=i%2?-p[i]:p[i];
    int zmax=min({2*k-8,N-2*delta,(K-(k<=9?13:9))/2});
    zmax=min(zmax,min(2*k-8,(K-(k<=9?13:9))/2)-(v-1+2*delta-N));
    if(zmax<2)return;
    ++profiles;
    I P;
    auto path=[&](int v,int w){while(v>=w)P.push_back(v--);};
    if(delta)path(p.back(),0);
    for(int i=2*h-2;i>=0;i-=2)path(p[i],p[i+1]+1);
    assert((int)P.size()==N);
    for(int i=1;i<2*h;i+=2){int w=p[i];P.push_back(w);path(w,1);path(w-1,1);}
    assert((int)P.size()==W-R);
    I a,b;
    int pre=0,last=W;
    for(int i=0;i<W-R;++i){
        int H=W-i-P[i];
        assert(H<=last && H>=R);
        last=H;pre+=H;
        (i%2?b:a).push_back(H);
    }
    int n=a.size();
    for(int i=0;i<n;++i)assert(a[i]-b[i]<=1 && (b[i]%2)==(2*i<N));
    assert(b[N/2-1]>=9 && b[N/2]>=8 && b[N/2+1]>=6);
    for(int D=2;D<=zmax;D+=2)for(int beta=delta;2*beta<=N-D;++beta){
        if((D-2*beta)%4)continue;
        ++ensayos;
        int Y=D-2*beta,g=Y>0?ceil8(Y):0;
        int J=h+N-D-2*beta,B=N-D;
        int mix=(Y>0 && Y%8 && B<=4);
        int np=N/2-4*g+2*mix;
        assert(np>=beta);
        I cap=b, e(n);
        int left=beta;
        for(int i=0;i<n;++i) {
            if((mix && i>=N/2-2 && i<N/2+2) || i<4*(g-mix)) {
                e[i]=(mix && i>=N/2-2)? (2*i<N?11:10):9;
                cap[i]-=e[i];assert(cap[i]>=0);
            }else if(2*i<N && left>0) {
                assert(a[i+1]==b[i+1]);
                --left;cap[i]-=3;
            }
        }
        assert(left==0);
        int q=4*(g-mix);
        if(q>0 && e[q]==0)assert(q+1<n && cap[q]>=4 && (cap[q+1]>=2 || e[q+1]>1));
        int T=cap[n-1]/4; assert(e[n-1]==0 && b[n-1]==R);
        I right(W),cur(W);
        for(int y=0;y+4<=cap[n-1];y+=4)right[y]=1;
        for(int i=n-2;i>=0;--i) {
            fill(cur.begin(),cur.end(),0);
            for(int y=e[i];y+4<=cap[i]+e[i];y+=4){
                bool ok=y>=a[i+1];
                if(e[i]==e[i+1])ok|=y+2<=cap[i+1]+e[i+1];
                else if(y+1<e[i+1] && y==0)ok=true;
                else if(y>=e[i+1]) {
                    int j=(y-e[i+1])%4;
                    ok|=j<=2 && right[y-j];
                }
                if(ok){cur[y]=1;++T;}
            }
            swap(cur,right);
        }
        int area=72*g+12*mix;
        int bound=max(0,(pre+2*R-J-8*beta-area)/12);
        if(g)assert(pre-J-8*beta>=72*g+92);
        assert(T>=bound);
    }
}
void visit(I&p,int sum,int left) {
    if(p.size()>=5) for(int W=sum+sum%2;W<=Nmax;W+=2)probar(p,sum,W);
    for(int x=left;x>0;x-=2){
        if(sum+x>Nmax)continue;
        p.push_back(x);visit(p,sum+x,x);p.pop_back();
    }
}

int main() {
    for(int s=8;s<=23;++s) {
        Lista c{0};
        recorrer(s,s,s-4,c);
    }
    cout<<"Valores de alfa "<<pruebas<<", órdenes ensayados "<<casos<<endl;
    mixtas();
    extremos();
    I p;
    visit(p,0,Nmax-1);
    cout<<"Listas de impares y anchos "<<profiles<<", ensayos con D y beta "<<ensayos<<endl;
    cout<<"Sin discrepancias."<<endl;
}
