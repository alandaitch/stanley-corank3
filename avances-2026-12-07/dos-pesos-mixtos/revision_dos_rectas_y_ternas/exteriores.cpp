// Construcción directa de tablas para dos rectas grandes y ternas.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
using V = array<int,24>;
int n;
long long casos=0,especial=0,unidas=0,alargada=0;
int tr(int x){return x*(x-1)/2;}

void comprobar(int K,int M,int a,int b,int p0,int p1,int t0,int t1){
    int p[2]={p0,p1}, t[2]={t0,t1}, col[2]={0,0};
    int esc=p[1]<n-1;
    bool hay=t[esc] && p[esc]<n-1;
    if(hay && p[esc]==1 && a!=esc && b==esc){swap(a,b);swap(K,M);}
    V A{},fin{},izq{},der{};
    for(int r=0;r<n;r++){
        izq[r]=max(0,r-n+K);
        der[r]=max(0,r-n+M);
        fin[r]=r;
    }
    int demanda[2][24]={};
    for(int e=0;e<2;e++){demanda[e][1]+=p[e];demanda[e][2]+=t[e];}
    for(int j=1;j<K;j++) demanda[a][j]++;
    for(int j=1;j<M;j++) demanda[b][j]++;
    if(hay && p[esc]==1){
        if(a==esc){++alargada;izq[n-K]++;izq[n-K+1]++;}
        else{
            ++unidas;
            int pos=n-(K+M-2);
            for(int j=1;j<=max(K,M);j++){
                if(j<K) izq[pos++]=j;
                if(j<M) izq[pos++]=j;
            }
            assert(pos==n);
            der=V{};
            der[n-2]=1;der[n-1]=2;
            b=esc;
        }
        t[esc]=0;
        if(a!=esc)p[esc]=0;
    }
    auto poner=[&](int e,const V& v){
        bool uno=false;
        for(int r=0;r<n;r++){
            int x=v[r];
            assert(x>=0 && (!r?x==0:true));
            if(x) {demanda[e][x]--; assert(demanda[e][x]>=0);}
            uno|=x==1;
            A[r]+=x;
            assert(A[r]<=fin[r]&&(!r||A[r]==A[r-1]||A[r]==A[r-1]+1));
        }
        assert(uno);++col[e];
    };
    poner(a,izq);
    for(int r=0;r<n;r++){fin[r]-=der[r];assert(A[r]<=fin[r]);}
    if(hay && p[esc]>=2){
        int x=t[esc],f=min(n-K,n-1-x);
        if(x==n-2){f=2;especial++;}
        V v{};
        v[f-1]=1;--p[esc];
        for(int j=f;j<f+x;j++) v[j]=2;
        if(f+x<n){v[f+x]=1;--p[esc];}
        t[esc]=0;
        poner(esc,v);
    }
    auto capa=[&](int h,int& saldo,int& otros,int e){
        V v{};
        for(int i=0;i<n;i++)v[i]=min(h-1,fin[i]-A[i]);
        int usados=0;
        // Una sola pasada retrocede y reinicia cuando hay una precedencia.
        for(;;){
            if(usados==saldo) break;
            int i=n-1;
            while(i>0){
                int x=A[i]+v[i];
                if(v[i]==h-1 && x<fin[i] && x==A[i-1]+v[i-1]
                    && (i==n-1||x<A[i+1]+v[i+1]))break;
                --i;
            }
            if(!i)break;
            ++v[i]; ++usados;
        }
        assert(usados>0);
        saldo-=usados;
        if(h==2) otros-=count(v.begin(),v.begin()+n,1);
        assert(otros>=0);
        poner(e,v);
    };
    for(int e=0;e<2;e++)while(t[e])capa(2,t[e],p[e],e);
    for(int e=0;e<2;e++)while(p[e])capa(1,p[e],t[e],e);
    assert(A==fin);
    for(int r=0;r<n;r++)fin[r]=r;
    poner(b,der);
    assert(A==fin);
    for(int e=0;e<2;e++){
        assert(col[e]<=n-1);
        for(int j=1;j<n;j++)assert(demanda[e][j]==0);
    }
    ++casos;
}

int main(){
    for(n=19;n<=20;++n){
        for(int K=4;K<n;++K)for(int M=3;M<=min(K,n+1-K);++M){
            int u=n+1-K-M;
            int sobra=tr(n)-tr(K)-tr(M);
            int tmax=min(sobra/3,tr(n-K)-tr(M-1));
            for(int t=0;t<=tmax;t++){
                if(t && (!u || (u==1&&t>M)))continue;
                int pares=sobra-3*t;
                assert(!t || 2+pares+t>=2*n-1);
                for(int t1=0;t1<=t;t1++)for(int b1=0;b1<=pares;b1++)
                for(int a=0;a<2;a++)for(int b=0;b<2;b++)
                    comprobar(K,M,a,b,pares-b1+t-t1,b1+t1,t-t1,t1);
            }
        }
        cout<<n<<" acumulados "<<casos<<" excepcion "<<especial
            <<" unidas "<<unidas<<" alargada "<<alargada<<endl;
    }
}
