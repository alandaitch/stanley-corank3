// Control independiente de PIMC1. C++17.
#ifdef NDEBUG
#error Se requieren aserciones.
#endif
#include <iostream>
#include <cassert>
#include <algorithm>
#include <numeric>
#include <vector>
#include <string>
using namespace std;
using V=vector<int>;
long long alfas, segundas, trios, impares, casos, mixtas;

void pieza(bool mixta,bool tipo){
    string marcas[2][2][11]={
        {{"","7","5","136","47","","7","","1357"},{"","147","25","36","147","","1357","","1357"}},
        {{"","37","4","57","3","7","3","7","3","57","13"},
         {"","147","25","37","15","37","15","37","14","57","13"}}};
    int q[5]={},H[8];
    for(int x=0;x<8;x++)H[x]=mixta?11-x/4:9;
    for(int x=0;x<8;x++)for(int y=0;y<H[x];y++){
        int d=99;
        for(int z=y;z<H[x];z++)for(char p:marcas[mixta][tipo][z]){
            int i=p-'0';
            assert(i>0 && H[i]>z);
            if(i>=x)d=min(d,z-y+i-x);
        }
        assert(d<=4);
        if(y+1==H[x])assert(d<=1);
        if(x==7||y>=H[x+1])assert(d<=1+(!mixta && y==2));
        if(x==0 && y==0)assert(d>=2);
        q[d]++;
    }
    for(int t=0;t<=4;t++){
        int n=0;
        for(int a=0;a<2;a++)for(int b=0;b<4;b++)if(a+b==t)
            n+=(6+mixta)*(tipo?3*(b<2):1+(b<2));
        assert(n==q[t]);
    }
}

int par(int n){return n*(n-1)/2;}
bool suficiente(int W,const vector<V>& bloques,int h,int a,int A,int s,int No){
    int delta=0,H[28]={},area=0,n=0,o=0;
    for(const auto& P:bloques)for(int k:P){
        H[n]=W-n-k;
        assert(H[n]>=0 && (!n || H[n]<=H[n-1]));
        if(n%2){
            assert(H[n-1]-H[n]<=1);
            delta+=H[n-1]-H[n];
            o+=2*(H[n]%2);
        }
        area+=H[n++];
    }
    assert(area==A && n==W && delta==h && o==No);
    int m[28]={},j=0;
    for(int y=0;y<W && j<a;y+=4)for(int i=0;i<n&&j<a;i+=2){
        if(H[i+1]<y+4 || (H[i+3]<y+2 && H[i+2]>y))continue;
        m[i]=y+4;
        if(H[i+2]>y)m[i+2]=y+2;
        j++;
    }
    if(j<a)return false;
    int Z=0,X=0;
    for(int i=0;i<n;i+=2){
        int r=H[i+1]-m[i],t=r/3;
        assert(r>=0);
        if(!(r%3) && H[i+2]!=H[i+3]){
            for(int h=m[i]; h<H[i+1]; h+=3)if(H[i+3]==h)t--;
        }
        Z+=t;
        X+=(t+(r%2))/2;
    }
    int bm=min((A-h-12*a)/8,(par(s)-4*a)/2);
    return Z>=bm && X>=min(bm/2,No/4);
}

void chico(int W,const V& cortes,int extra){
    if(cortes.size()>=2){
        int s=W-cortes[0];
        if(s>=8 && cortes[1]<=s-4){
            int l=extra/2,j=extra%2,A=par(W+1)+l,o=0;
            V imp;
            vector<V> bloques;
            auto agrega=[&](int a,int b,V& bloque){for(int x=a;x>=b;x--)bloque.push_back(x);};
            for(int t:cortes){
                A-=par(t+1);
                if(t%2)imp.push_back(t);
                else {bloques.emplace_back();agrega(t,1,bloques.back());}
            }
            int h=imp.size()/2;
            if(A<12*W+6*s+13*h){
                for(int i=0;i<2*h;i+=2){
                    int v=imp[i],w=imp[i+1];
                    o+=v-w;
                    V b;
                    agrega(v,w+1,b);
                    b.push_back(w);b.push_back(w);
                    agrega(w-1,1,b);agrega(w-1,1,b);
                    bloques.push_back(b);
                }
                if(j){
                    o+=imp.back()+1;
                    bloques.emplace_back();agrega(imp.back(),0,bloques.back());
                }
                bloques.insert(bloques.end(),l,V{0,-1});
                sort(bloques.begin(),bloques.end());
                for(int a=max(l+1,int(cortes.size())-1-l-j);a<=min((A-h)/12,par(s)/4);a++){
                    auto orden=bloques;
                    alfas++;
                    bool ok=false,t=false;
                    do {
                        if(suficiente(W,orden,h,a,A,s,o)){ok=true;break;}
                        t=true;
                    }while(next_permutation(orden.begin(),orden.end()));
                    assert(ok);
                    segundas+=t;
                }
            }
        }
    }
    int maximo=cortes.empty()?extra:min(cortes.back(),extra);
    for(int z=1;z<=maximo;z++){
        V v=cortes;v.push_back(z);chico(W,v,extra-z);
    }
}

void amplios(){
    for(int W=78;W<=398;W+=2)for(int s=8;s<W;s++)for(int k=5;k<=s+1;k++){
        int f=k<10?13:9;
        int d=min({2*k-8,(W-1-f)/3,W-s-1,max((s-f)/2,s-k)});
        if(d<2)continue;
        trios++;
        int a=max(W*s/2,s*(W-s)+(k-2)*(2*s-k+1)/2);
        int p=3*W+8*(k+13);
        int objetivo=k/2+max(W,9*d+48)+min(3*p,p+s*(s-1));
        assert(a>=objetivo);
    }
}

void prefijo(int W,const V& imp,int R){
    int v=imp[0],k=imp.size(),h=k/2,K=W-v,z=k%2;
    impares++;
    int H[76],n=0;
    auto camino=[&](int inicio,int fin){
        while(inicio>=fin){
            assert(n<W);
            H[n]=W-n-inicio;
            n++;inicio--;
        }
    };
    if(z)camino(imp.back(),0);
    for(int i=h-1;i>=0;i--)camino(imp[2*i],imp[2*i+1]+1);
    int N=n;
    for(int i=0;i<h;i++){
        int w=imp[2*i+1];
        for(int j:{1,2})camino(w,w);
        for(int j:{1,2})camino(w-1,1);
    }
    assert(n==W-R);
    int A=0,d0=0;
    for(int i=0;i<n;i+=2){
        assert(H[i+1]>=0 && H[i+1]<=H[i] && H[i]<=H[i+1]+1);
        assert(!i || H[i]<=H[i-1]);
        d0+=H[i]-H[i+1];
        assert(H[i+1]%2==(i<N));
        if(i<N)assert(H[i]==H[i+1]);
        A+=H[i]+H[i+1];
    }
    assert(d0==h);
    for(int d=2;d<=N-2*z;d+=2){
        int D0=d+v-1+2*z-N;
        if(D0>2*k-8 || K<2*D0+(k>=10?9:13))continue;
        assert(H[N-1]>=(d<4?9:11));
        assert(H[N+1]>=(d<4?8:10));
        assert(H[N+3]>=(d<4?6:10));
        for(int beta=z;beta*2<=N-d;beta++){
            int Y=d-2*beta;
            if(Y%4)continue;
            casos++;
            int J=h+N-d-2*beta, g=max(0,(Y+7)/8);
            bool mu=Y>0 && Y%8==4 && J+2*beta-h<=4;
            mixtas+=mu;
            int U=72*g+12*mu,c=8*(g-mu),L=N-8*g+4*mu;
            assert(L>=2*beta && (!beta||L>2*beta));
            assert(L<=J-h+4*beta);
            if(g)assert(A-J-8*beta>=72*g+92);
            int e[76]={},t[76]={};
            for(int i=0;i<n;i+=2){
                e[i]=i<c?9:(mu && N-4<=i && i<N+4 ? (i<N?11:10):0);
                t[i]=H[i+1]-3*(i>=c && i<c+2*beta);
                assert(t[i]>=e[i]);
            }
            int T=0;
            int ok[76][76]={};
            for(int i=n-2;i>=0;i-=2){
                for(int y=e[i];y+4<=t[i];y+=4){
                    bool z=i+2==n || y>=H[i+2];
                    if(!z && e[i]==e[i+2])z=y+2<=t[i+2];
                    if(!z && e[i]!=e[i+2]){
                        z=(y==0 && e[i+2]>=2);
                        if(y>=e[i+2]){
                            for(int j=0;j<=min(y,2);j++)if(ok[i+2][y-j])z=true;
                        }
                    }
                    if(z){ok[i][y]=1;T++;}
                }
            }
            if(c && e[c]==0)assert(ok[c][0]);
            assert(T>=(A+2*R-J-8*beta-U)/12);
        }
    }
}
void mediano(int W,const V& cortes,int falta){
    if(cortes.size()>=5)prefijo(W,cortes,falta-falta%2);
    int maximo=cortes.empty()?falta:min(cortes.back(),falta);
    for(int j=1;j<=maximo;j+=2){
        V lista=cortes;lista.push_back(j);
        mediano(W,lista,falta-j);
    }
}
int main(){
    for(bool m:{true,false})for(bool t:{true,false})pieza(m,t);
    cout<<"Cuatro piezas verificadas"<<endl;
    for(int W=2;W<=24;W+=2)chico(W,{},W);
    cout<<"Alfa "<<alfas<<" con cambio de permutación "<<segundas<<endl;
    amplios();
    cout<<"Tríos "<<trios<<endl;
    for(int W=2;W<=76;W+=2)mediano(W,{},W);
    cout<<"Particiones impares "<<impares<<" casos "<<casos<<" con mixta "<<mixtas<<endl;
}
