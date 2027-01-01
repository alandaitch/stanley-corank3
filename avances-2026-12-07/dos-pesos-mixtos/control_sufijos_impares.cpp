// SUFIJOS_IMPARES. Verificación entera basada en PAREJAS_IMPARES, con C++17.
#ifdef NDEBUG
#error Ejecutar sin -DNDEBUG
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <fstream>
#include <string>
#include <bitset>
#include <vector>
using namespace std;
int triangular(int x){return x*(x+1)/2;}

int g(int i,int w) {
    int c=max(0,w-6);
    return i/2+2*(w==3 || w==5)+(c%2)*(c-1);
}
void inc(){
    ifstream f("racionales_sufijos_impares.txt"); assert(f);
    int filas=0,comp=0;
    auto cert=[&](int u,int t,int k,int lim) {
        int a,b,c;
        long long m,A,B,C,D,F,G,H,I,J;
        f>>a>>b>>c>>m>>A>>B>>C>>D>>F>>G>>H>>I>>J;
        assert(f && u==a && t==b && k==c);
        assert(m>0 && F>=0 && H>=0 && I>=0 && J>=0 && (k>0 || J==0));
        int z=u-t;
        for(int a=0;a<=2;++a) for(int i=0;i<=z;++i) {
            int l=i+(a==1),e=l%2;
            if(l>t) continue;
            long long prev=0;
            for(int j=0;j<=8;++j) if(i+j+(a>0)>=2) {
                int w=a+i+2*j,c=max(0,w-6);
                long long v=m*g(l,w)-(a==1)*(A*i+B*j)-C*triangular(i-1)
                    -D*i*j+F*c-(a==2)*(G*i+H*e)-I*j*e+J*(c%2);
                assert(v>=0);
                if(j==8) assert(v>=prev);
                ++comp;
                prev=v;
            }
        }
        long long U=A*t*z+C*triangular(z-1)-F*z-J*(k-(t%2 && t>=7));
        long long V=B*t+D*z-2*F+I;
        assert(V>=2*m && G*z+H*(z%2)>=2*m*(z%2));
        int p=z%2?u-7+z/2:z+z/2;
        assert(U+(V-2*m)*max(0,(9-z)/2)>(p+lim)*m);
        ++filas;
    };
    for(int u:{11,13}) for(int t=u-1;t<=u;t++) cert(u,t,0,0);
    for(int k:{1,2}) for(int t=2;t<=9;t++) cert(11,t,k,k==1?-2:-6);
    for(int t=2;t<=11;t++) cert(13,t,2,-2);
    string s;
    assert(!(f>>s));
    cout<<"Certificados "<<filas<<", comparaciones de PIQ (3) "<<comp<<endl;
}

int Wlim=75;
int w,k,dlt,h,E,lam,c;
long long listas=0,casos=0,pruebas=0;
vector<int> pares;

int cota(){
    int B=12;
    if(c>=18)B=max(B,3*c+2-2*k);
    if(c && k<=8)B=max(B,c+10);
    if(c && k>=9 && k<=11)B=max(B,c+8);
    return B;
}

void extremos(){
    for(int u:{11,13}){
        for(int t=2;t<=u-2;t++){
            int z=u-t;
            int L=max({(triangular(u-1)+t-1)/t,t/2+t*((z+1)/2),t/2+t*z-triangular(z-1)});
            assert(L-u/2>=(u==11?12:16));
            if(t>=6)assert(L-u/2>=16);
        }
        for(int t=0;t<=u-3;t+=2){
            int z=u-t;
            int C=t/2+max(t*((z+1)/2),t*z-triangular(z-1))-u/2+z*(6-t)-3*triangular(z-1);
            assert(18*(z-3)+C>=2);
            if(z>=5)assert(12*(z-4)+t*(z+2)-6*z+2-22 > -2*z);
        }
    }
    long long conteo=0;
    for(w=77;w<=109;w+=2) for(k=3;k<=w+1;k++){
        dlt=(k+1)%2;
        h=k/2-dlt;
        for(c=0;c<=w-k+dlt;c+=2){
            int B=cota();
            if(B>w-3)continue;
            int A=(w*w-c*(w-k+dlt)-(k-dlt))/2;
            assert(A>=h+25*w-12*c-14+max(w,9*(w+3-B)));
            ++conteo;
        }
    }
    cout<<"Comparaciones de áreas para sufijos de 77 a 109: "<<conteo<<endl;
}

void comprobar(){
    ++listas;
    int m=w/2, pos=0;
    int P[80],H[81],a[41],b[41],e[41],n[41];
    for(int x:pares)for(int q=x;q;q--)P[pos++]=q;
    int v=k-dlt;
    if(!E && !dlt){P[pos++]=1;P[pos++]=1;v-=2;}
    for(int j=0;j<lam;j++){P[pos++]=0;P[pos++]=-1;}
    while(v-->0)P[pos++]=1;
    assert(pos==w);
    int A=0, saltos=0;
    for(int i=0;i<w;i++)A+=H[i]=w-i-P[i];
    H[w]=0;
    for(int i=0;i<=m;i++){
        a[i]=H[2*i]; b[i]=H[2*i+1];
        assert((b[i]%2)==(i<m));
        assert(b[i]<=a[i] && a[i]<=b[i]+1);
        if(i)assert(a[i]<=b[i-1]);
        saltos+=a[i]-b[i];
    }
    assert(saltos==h && b[m]==0);
    int B=cota();
    int f=h+25*w-12*c-14;
    if(A>=f+max(w,9*(w+3-B)))return;
    for(int g=0;8*g<=w+3-B;g++){
        int q=4*g;
        for(int be=(dlt||!g);2*be<=w-15;be++){
            int dlo=(g?8*g-4+2*be:2);
            if(dlo>w-1-max(B,12+2*be))break;
            if(g&&((w==17&&k<16)||(w==19&&k<6)))continue;
            ++casos;
            if(g)assert(b[q-1]>=9 && b[q]>=7 && b[q+1]>=5);
            if(be)assert(b[q+be-1]>=3);
            if(A>=f+72*g+2*be)continue;
            ++pruebas;
            int J=max({12,w-1-8*g-4*be,B-2*be}), Ju=w-1-8*g+4-4*be;
            int amin=max(lam+1,(int)pares.size()+k-1-lam-dlt);
            int pre=(dlt?w+1:w-1);
            if(g)assert(A+2*pre*dlt-h-Ju-8*be >=72*g+(amin>=6*g?8:60));
            for(int i=0;i<=m;i++){
                e[i]=i<q?9:0;
                n[i]=b[i]-e[i]-3*(i>=q&&i<q+be);
                assert(n[i]>=0);
            }

            // El índice -1 modela la última pareja del prefijo.
            unsigned mask=0;
            int T=0;
            for(int i=m-1;i>=-1;i--){
                int tope=i<0?pre:n[i]+e[i];
                int base=i<0?(g?2:0):e[i];
                unsigned now=0;
                for(int y=base;y+4<=tope;y+=4){
                    bool cabe=(y>=a[i+1] ||
                      (base==e[i+1] && y+2<=e[i+1]+n[i+1]) ||
                      (i<0 && g && (y==2||y==6)) ||
                      (base!=e[i+1] && y>=e[i+1] &&
                       (y-e[i+1])%4==1 && (mask & (1u<<((y-e[i+1])/4)))));
                    if(cabe){
                        now|=1u<<((y-base)/4);
                        if(i>=0)T++;
                    }
                }
                mask=now;
            }
            int L=max(0,2*pre-12*(int)bitset<32>(mask).count());
            assert(12*T+72*g+11>=A+L-h-J-8*be);
            if(g&&amin<6*g)assert(T>=5);
        }
    }
}

void recorrer(int v,int l){
    if(!v){
        c=E?pares[0]:0;
        comprobar();
        return;
    }
    for(int j=min(l,v);j>=2;j-=2){
        pares.push_back(j);
        recorrer(v-j,j);
        pares.pop_back();
    }
}

int main(){
    inc();
    extremos();
    for(w=15;w<=Wlim;w+=2)for(k=3;k<=w+1;k++){
        dlt=(k+1)%2;
        h=k/2-dlt;
        int V=w-k+dlt;
        for(lam=0;2*lam<=V;lam++){
            E=V-2*lam;
            recorrer(E,min(E,max(16,2*((3*w-3)/10))));
        }
    }
    cout<<"Sufijos "<<listas<<", casos de g y beta "<<casos<<", controles de posiciones "<<pruebas<<endl;
    cout<<"Sin discrepancias."<<endl;
}
