// Extensión independiente de CFCT1 para PIQ1, C++17 con aserciones.
#ifdef NDEBUG
#error Se requieren aserciones
#endif
#include <iostream>
#include <cassert>
#include <algorithm>
#include <numeric>
#include <vector>
#include <array>
using namespace std;
using V=vector<int>;
long long perfiles,alfa,particiones,excepciones;

int dos(int n){return n*(n-1)/2;}
void perfil(const V& otros,int s,int W,int r,int delta,int k,int h,int A){
    int rem=delta%2;
    V par,impar,P;
    (r%2?impar:par).push_back(r);
    for(int z:otros)(z%2?impar:par).push_back(z);
    auto via=[&](int v,int w){for(int t=v;t>=w;t--)P.push_back(t);};
    auto paquetes=[&](){for(int i=0;i<delta/2;i++)via(0,-1);};
    auto pares=[&](){for(int z:par)via(z,1);};
    auto impares=[&](){for(int z:impar)via(z,2);};
    if(W%2==0){
        if(r%2==0)pares();
        for(int j=0;j+1<k;j+=2){
            int v=impar[j],w=impar[j+1];
            via(v,w+1); P.insert(P.end(),2,w);
            via(w-1,1); via(w-1,1);
        }
        if(rem)via(impar.back(),0);
        if(r%2)pares();
        paquetes();
    }else{
        if(r%2)impares();
        pares();
        if(!rem && !par.empty())paquetes();
        if(r%2==0)impares();
        if(rem && k){
            via(1,0);paquetes();P.insert(P.end(),k-1,1);
        }else if(!k){
            paquetes();P.push_back(0);
        }else if(par.empty()){
            P.insert(P.end(),2,1);paquetes();P.insert(P.end(),k-2,1);
        }else P.insert(P.end(),k,1);
    }
    assert(P.size()==W && P.front()==r && P.back()<=1);
    array<int,112> H{};
    int desniveles=0,L=0,o=0,area=0;
    for(int i=0;i<W;i++){
        H[i]=W-i-P[i];
        assert(H[i]>=0 && H[i]<=s && (!i||H[i]<=H[i-1]));
        area+=H[i];
    }
    assert(area==A);
    int n=(W+1)/2;
    for(int i=0;i<n;i++){
        int a=H[2*i],b=H[2*i+1];
        assert(a-b<=1);
        desniveles+=a-b;
        L+=a-b+2*(b%2);
        o+=b%2;
    }
    assert(desniveles==h);
    if(W%2==0){
        if(!k)assert(!o);
        else assert(2*o<=impar[0]-1+2*rem);
    }else {
        int e=W-1;
        for(int c:impar)e-=c-1;
        assert(2*o<=e);
    }
    if((W-r)%2==0)assert(2*o<=W-r+1);
    for(int t:otros)if((W-t)%2==0)assert(2*o<=W-t+1);
    perfiles++;
    int piso=h+(W%2?8*(W<=24):6*(W<=18));
    int am=min((A-piso)/12,dos(s)/4);
    assert(piso<=A);
    array<int,56> m{};
    int y=0,i=0;
    for(int a=0;a<=am;a++){
        if(a){
            while(true){
                if(i==n||H[2*i+1]<y+4){y+=4;i=0;}
                assert(y+4<=s);
                if(H[2*i+1]<y+4){i=n;continue;}
                if(H[2*i+3]>=y+2||H[2*i+2]<=y)break;
                i++;
            }
            assert(m[i]<=y+4);
            m[i]=y+4;
            if(H[2*i+2]>y)m[i+1]=y+2;
            i++;
        }
        int Z=0,X=0;
        for(int j=0;j<n;j++){
            int b=H[2*j+1],u=b-m[j];
            assert(u>=0 && m[j]%2==0);
            int t=u/3;
            if(H[2*j+2]!=H[2*j+3] && u%3==0){
                int fila=H[2*j+3];
                if(fila>=m[j] && fila<b && (fila-m[j])%3==0){t--;excepciones++;}
            }
            Z+=t;
            X+=(t+b%2)/2;
        }
        int jp=piso;
        int bm=min((A-jp-12*a)/8,(dos(s)-4*a)/2);
        if(W%2==0&&W>=20&&W<=24&&bm<8){
            jp=h+6;
            if(A<jp+12*a)continue;
            bm=min((A-jp-12*a)/8,(dos(s)-4*a)/2);
        }
        int xm=min(bm/2,max((L-jp)/4,0));
        alfa++;
        assert(Z>=bm && X>=xm);
    }
}
void visitar(int s,V& g,int suma,int k0,int reduccion){
    if(suma){
        particiones++;
        int delta=s-suma;
        for(int r=g[0];r+s<=11;r++){
            int W=s+r,k=k0+(r%2),h=k/2;
            if(W!=9 && W!=11)continue;
            if(W%2&&delta%2)h=k?h-1:1;
            int A=dos(W+1)-dos(r+1)-reduccion+delta/2;
            if(A>=12*W+6*s+13*h){
                continue;
            }
            perfil(g,s,W,r,delta,k,h,A);
        }
    }
    int t=min(s-suma,g.empty()?s-4:g.back());
    for(int z=1;z<=t;z++){
        g.push_back(z);
        visitar(s,g,suma+z,k0+z%2,reduccion+dos(z+1));
        g.pop_back();
    }
}

long long c0[3], c1[3],posterior;
void ensaya(const V& a, int r,int s,int W,int k,int delta,int A,int h,int g){
    ++c0[g];
    int j0=(g==2 ? 28:20);
    int N=W-1-2*(delta%2);
    if(r%2)N-=r-1;
    for(int x:a)if(x%2)N-=x-1;
    if(N<j0+(g==2?12:4))return;
    int maxbeta=(g?min(9-4*g,(N-j0-8*g+4)/4):(N-j0-2)/2);
    V camino;
    auto agrega=[&](int c){for(int t=c;t>c%2;t--)camino.push_back(t);};
    auto paquetes=[&](){for(int i=0;i<delta/2;i++){camino.push_back(0);camino.push_back(-1);}};
    bool solo=true;
    for(int x:a)if(x%2==0)solo=false;
    if(r%2==0)solo=false;
    agrega(r);
    for(int x:a)if(x%2==r%2)agrega(x);
    if(r%2==0 && delta%2==0)paquetes();
    for(int x:a)if(x%2!=r%2)agrega(x);
    if(delta%2){
        camino.push_back(1);camino.push_back(0);paquetes();
    }else if(r%2){
        if(solo)camino.insert(camino.end(),2,1);
        paquetes();
    }
    assert(camino.size()<=W);
    camino.resize(W,1);
    int b[52]={},n=(W+1)/2,tmp=0,h0=0,o=0;
    for(int i=0;i<n;i++){
        int x=W-2*i-camino[2*i],y=(2*i+1>=W?0:W-2*i-1-camino[2*i+1]);
        assert(0<=y && y<=x && x-y<=1 && (!i||x<=b[i-1]));
        b[i]=y;
        tmp+=x+y;h0+=x-y;o+=2*(y%2);
    }
    assert(A==tmp && h0==h && o==N);
    int opciones[52],m=0;
    if(g==0){opciones[m++]=n;}
    else {
        int corte=4*g;
        for(int i=n-1;i>=0;i--){
            if(b[i]>=9 && b[i]%2)corte--;
            else corte=4*g;
            if(corte<=0){
                if(i+4*g+1>=n || b[i+4*g]<7 || b[i+4*g+1]<5)continue;
                opciones[m++]=i;
            }
        }
    }
    assert(m);
    for(int beta=(g?0:1);beta<=maxbeta;beta++){
        ++c1[g];
        int ped=min((A-72*g-h-j0-8*beta)/12, (dos(s)-2*beta)/4-12*(g==2));
        int j=m-1;
        for(;j>=0;j--){
            int start=opciones[j],fin=start+4*g,faltan=beta,capacidad=0,prev=0;
            for(int i=0;i<n;i++){
                bool usado=(i>=start && i<fin);
                int z=b[i]-9*usado;
                if(!usado && faltan && z>=3 && z%2){z-=3;faltan--;}
                if(i && i!=start && i!=fin)capacidad+=min(prev,z+2)/4;
                if(g && i==fin)assert(z>=4);
                if(g && i==fin+1)assert(z>=2);
                prev=z;
            }
            assert(!faltan);
            if(capacidad>=ped)break;
        }
        assert(j>=0);
        if(j!=m-1)posterior++;
    }
}
void nuevo(int s,V& p,int suma,int impar,int red){
    if(suma && impar>=6){
        int delta=s-suma;
        for(int W=(s+1)|1; W<=99; W+=2){
            int r=W-s;
            if(r<p[0] || W<25)continue;
            int k=impar+r%2;
            if(k<7)continue;
            int h=k/2-delta%2;
            int A=dos(W+1)-dos(r+1)+delta/2-red;
            for(int g=0;g<=2;g++){
                if(g==2 && (k<23||W<41))continue;
                if(g==1 && k<9)continue;
                if(A-72*g-h>=10*W+(g?18:6)*s+12-2*(g==2?28:20))continue;
                ensaya(p,r,s,W,k,delta,A,h,g);
            }
        }
    }
    int maximo=min(s-suma,p.empty()?s-4:p.back());
    for(int j=1;j<=maximo;j++){
        p.push_back(j);
        nuevo(s,p,suma+j,impar+j%2,red+dos(j+1));
        p.pop_back();
    }
}
int main(){
    V p;
    for(int s=8;s<=10;s++)visitar(s,p,0,0,0);
    cout<<"CFCT perfiles "<<perfiles<<" valores alfa "<<alfa<<endl;
    for(int s=8;s<=61;s++)nuevo(s,p,0,0,0);
    for(int g=0;g<=2;g++)cout<<"Grupo "<<g<<" perfiles "<<c0[g]<<" valores beta "<<c1[g]<<endl;
    cout<<"Ubicación posterior "<<posterior<<endl;
}
