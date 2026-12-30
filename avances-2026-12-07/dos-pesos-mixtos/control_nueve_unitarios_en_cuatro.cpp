// NUEVE_UNITARIOS_EN_CUATRO. Adaptado de PREFIJOS_IMPARES y SUFIJOS_IMPARES.
// C++17 con aserciones activas.
#ifdef NDEBUG
#error Ejecutar sin -DNDEBUG
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <functional>
#include <fstream>
#include <bitset>
#include <string>
#include <numeric>
#include <vector>
using namespace std;
using Lista=vector<int>;

long long casos=0, pruebas=0;
int triangular(int x) {return x*(x+1)/2;}


using Bloques=vector<Lista>;
Bloques descomponer(const Lista& c,int delta){
    int k=0;
    Bloques b;
    for(int x:c) {
        k+=x%2;
        if(x==1)continue;
        b.emplace_back();
        for(int j=x;j>x%2;--j)b.back().push_back(j);
    }
    if(k){
        if(delta%2)b.push_back({1,0});
        for(int i=0;i<k/2-delta%2;i++)b.push_back({1,1});
    }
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
    b.push_back(0);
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
            P.push_back(any_of(c.begin(),c.end(),[](int x){return x%2;})?1:0);
            bool good=true;
            for(int i=1;i<W;i++)if(P[i-1]>P[i]+1)good=false;
            if(!good)continue;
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
            if(W%2==0)continue;
            if(delta%2)h=k?k/2-1:1;
            int A=r*s+D;
            if(A>=12*W+6*s+13*h) continue;
            c[0]=r;
            if(c.size()>=3&&c[0]+c[1]+c[2]+6>W)continue;
            comprobar(c,W,delta,A,h);
        }
    }
    for(int v=min(delta,maximo);v>0;--v) {
        c.push_back(v);
        recorrer(s,delta-v,v,c);
        c.pop_back();
    }
}


int g(int i,int w) {
    int c=max(0,w-6);
    return i/2+2*(w==3 || w==5)+(c%2)*(c-1);
}
void inc(){
    ifstream f("racionales_nueve_unitarios_en_cuatro.txt"); assert(f);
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
        if(k==1&&t==4)assert(U+J+(V-2*m)*max(0,(9-z)/2)>(p-4)*m);
        ++filas;
    };
    cert(9,8,0,-14);cert(9,9,0,0);cert(9,8,10,-2);
    for(int t=2;t<=7;t++)cert(9,t,1,t==4?-6:-2);
    for(int t=2;t<=7;t++)cert(9,t,2,t==4?-10:-6);
    string sobra;
    assert(!(f>>sobra));
    cout<<"Certificados "<<filas<<", comparaciones de PIQ (3) "<<comp<<endl;
}

const Lista extras[3]={{7,7,3,3},{11,11,11,11,11,7},{11,11,11,11,11,5,1,1}};
void piezas(){
    ifstream f("marcas_nueve_unitarios_en_cuatro.txt");
    int piezas=0,celdas=0;
    auto verificar=[&](Lista H,int S,int A,bool libre,bool margen){
        ++piezas;
        int s,a;
        string marks;
        f>>s>>a>>marks;
        assert(f && s==S && a==A);
        int w=2*H.size(), i=0;
        int age[22][14];
        for(auto& row:age) for(auto& z:row) z=99;
        for(int x=0;x<w;x++)for(int y=0;y<H[x/2];y++){
            assert(i<(int)marks.size() && (marks[i]=='1'||marks[i]=='0'));
            age[x][y]=marks[i++]=='1'?0:-1;
        }
        assert(i==(int)marks.size());
        celdas+=i;
        Lista hist(5);
        for(int x=w-1;x>=0;x--)for(int y=H[x/2]-1;y>=0;y--){
            int &z=age[x][y];
            if(z<0)z=1+min(age[x+1][y],age[x][y+1]);
            assert(z<=4);++hist[z];
            if(x==0){
                assert(z>=1);
                if(margen && y%4==(H[0]+1)%4)assert(z>=2);
            }
            if(age[x+1][y]==99 || age[x][y+1]==99)
                assert(z<=1+(!libre && y==2 && x==w-1));
        }
        int g=(i-s-12*a)/4;
        assert(g>=0&&12*a+4*g+s==i);
        assert((hist==Lista{2*a+g+s,4*a+2*g,3*a+g,2*a,a}));
    };
    for(int a=0;a<=3;a++)verificar(Lista(4,5),4,a,true,a==3);
    for(int a=0;a<=4;a++)verificar(Lista(5,5),2,a,true,a==4);
    verificar(Lista(4,9),0,3,false,false);
    for(int i=0;i<3;i++)verificar(extras[i],4,i==0?3:10,true,true);
    string sobra;assert(!(f>>sobra));
    cout<<"Piezas "<<piezas<<", celdas "<<celdas<<endl;
}

namespace sufijo{
int w,k,dlt,h,V,E,lam,c,base,lo;
long long perfiles=0,pares=0,controles=0,uso[3]{};
Lista cortes;

int cota(){
    int b=base;
    if(c>=10)b=max(b,3*c+2-2*k);
    if(c&&k<=8)b=max(b,c+6);
    return b;
}
int umbral(){
    int L=min(2*(w+1),max(0,3*(w-c)-w+24));
    return h+21*w-12*c+2*L-4;
}
void extremos(){
    for(int t=2;t<=7;t++){
        int z=9-t, U=max({(36+t-1)/t,t/2+t*((z+1)/2),t/2+t*z-triangular(z-1)})-4;
        assert(U>=8 && (t!=4||U>=10));
    }
    for(int t=0;t<=6;t+=2){
        int z=9-t;
        int C=t/2+max(t*((z+1)/2),t*z-triangular(z-1))-4;
        assert(C+z*(16-t)-3*triangular(z-1)>=32);
        if(z>=5)assert((z-4)*8+t*(z+2)-6*z+2-16>=-4*z);
    }
    int normales=0, excepciones=0;
    for(w=77;w<=199;w+=2)for(k=0;k<=w+1;k++){
        dlt=(k+1)%2;
        h=k?k/2-dlt:1;
        base=(k==1||k==2)?10:8;
        int v=k?k-dlt:1;
        V=w-v;
        for(c=0;c<=V;c+=2){
            int A=(w*w-c*V-v)/2;
            if(c)A=max(A,c*(w-c)+triangular(v-1));
            if(w<=109 && cota()<=w-3){
                assert(A>=umbral()+max(w,9*(w+3-cota())));
                ++normales;
            }
            if(k>=11 && w-c>15){
                assert(A>=umbral()+max(w,144));
                ++excepciones;
            }
        }
    }
    cout<<"Extremos "<<normales<<" y "<<excepciones<<endl;
}

int a[104],b[104];
void comprobar(){
    ++perfiles;
    int m=w/2, pos=0;
    int P[205],H[205];
    for(int x:cortes)for(int q=x;q;q--)P[pos++]=q;
    int v=k?k-dlt:0;
    if(k && !E && !dlt){P[pos++]=1;P[pos++]=1;v-=2;}
    for(int j=0;j<lam;j++){P[pos++]=0;P[pos++]=-1;}
    while(v-->0)P[pos++]=1;
    if(!k)P[pos++]=0;
    assert(pos==w);
    int A=0, saltos=0;
    for(int i=0;i<w;i++)A+=H[i]=w-i-P[i];
    H[w]=0;
    for(int i=0;i<=m;i++){
        a[i]=H[2*i]; b[i]=H[2*i+1];
        assert(b[i]%2==(i<m));
        assert(b[i]<=a[i] && a[i]<=b[i]+1);
        if(i)assert(a[i]<=b[i-1]);
        saltos+=a[i]-b[i];
    }
    assert(saltos==h && b[m]==0);
    int B=cota(), guard=umbral();
    bool amplio=k>=11;
    if(A>=guard+max({w,9*(w+3-B),amplio?144:0}))return;
    int minimo=amplio?8:B;
    int pre=k?w-1+2*dlt:0;
    for(int g=0;8*g<=w+3-minimo;g++)for(int mu=0;mu<=int(g>0);mu++){
        bool corta=(g==1 && !mu), libre=corta||mu;
        int q=4*g+corta, C=72*g-36*mu-24*corta;
        for(int be=(dlt||!g);2*be<=w-3-base;be++){
            int dl=g?8*g-4*mu+2*be:2,dh=g?dl:2*be;
            if(k<=2){dh=min(dh,k?4:2);if(dl>dh)break;}
            int BB=amplio&&dl<=12?8:B;
            if(dl>w-1-max(BB,base+2*be))break;
            ++pares;
            if(g)assert(b[q-1]>=9-4*libre);
            if(g&&!libre)assert(b[q]>=7&&b[q+1]>=5);
            if(g>mu&&!corta)assert(b[q-4*mu-1]>=9);
            int eta=0;
            while(eta<be&&b[q+be-eta-1]<3)eta++;
            if(eta)assert(g==0&&4*eta<=2*be-dh&&eta<=be-eta&&b[eta-1]>=6);
            if(A>=guard+72*g+2*be)continue;
            ++controles;
            int J=max({base,w-1-dh-2*be,BB-2*be}), Ju=w-1-dl-2*be;
            int amin=max(lam+1,(int)cortes.size()+k-1-lam-dlt);
            if(g)assert(A+2*pre*dlt-h-Ju-8*be>=C+(libre?0:(amin>=C/12?8:24)));

            auto capacidad=[&](int extra,int carga){
                int e[104],tope[104];
                int q0=extra<0?q:(int)extras[extra].size();
                assert(q0<=m);
                for(int i=0;i<=m;i++){
                    e[i]=i>=q0?0:(extra>=0?extras[extra][i]:(corta||i>=q-4*mu?5:9));
                    int r=(i>=q0&&i<q0+be-eta)+(i>=q0&&i<q0+eta);
                    tope[i]=b[i]-3*r;
                    assert(tope[i]>=e[i]);
                }
                int T=0;
                unsigned long long mask=0;
                for(int i=m-1;i>=-1;i--){
                    int f=i<0?(g?(e[0]+1)%4:0):e[i];
                    int top=i<0?pre:tope[i];
                    unsigned long long now=0;
                    for(int y=f;y+4<=top;y+=4){
                        int d=y-e[i+1];
                        bool ok=y>=a[i+1] || (d>=0&&d%4==0&&y+2<=tope[i+1])
                            || (i<0&&y<e[0])
                            || (d>=0&&(d%4==1||d%4==2)&&(mask&(1ull<<(d/4))));
                        if(ok){
                            now|=1ull<<((y-f)/4);
                            if(i>=0)T++;
                        }
                    }
                    mask=now;
                }
                int L=max(0,2*pre-12*(int)bitset<64>(mask).count());
                if(extra<0 && g&&!libre&&amin<C/12)assert(T>=2);
                return pair<int,bool>{T,12*T+carga+11>=A+L-h-J-8*be-4*lam};
            };
            auto resultado=capacidad(-1,C);
            if(!resultado.second){
                int y=8*g-4*mu;
                assert(y==4||y==8||y==12);
                int indice=y/4-1, copia=indice?10:3;
                assert(resultado.first+C/12+1>=copia);
                assert(capacidad(indice,12*copia).second);
                ++uso[indice];
            }
        }
    }
}
void recorrer(int v,int l){
    if(!v){
        c=E?cortes[0]:0;
        comprobar();
        return;
    }
    for(int j=min(l,v);j>=2;j-=2){
        if(w>=77&&cortes.empty()&&w-j>15)break;
        cortes.push_back(j);
        recorrer(v-j,j);
        cortes.pop_back();
    }
}
void comprobar_todos(){
    extremos();
    for(w=11;w<=199;w+=2)for(k=0;k<=w+1;k++){
        if(w>=77 && (k<11||k>16))continue;
        dlt=(k+1)%2;
        h=k?k/2-dlt:1;
        base=(k==1||k==2)?10:8;
        V=w-(k?k-dlt:1);
        for(lam=0;2*lam<=V;lam++){
            E=V-2*lam;
            if((k<2||w>=77)&&!E)continue;
            recorrer(E,E);
        }
    }
    cout<<"Sufijos "<<perfiles<<", ensayos "<<pares<<", posiciones "<<controles<<endl;
    cout<<"Segundas opciones "<<uso[0]<<" "<<uso[1]<<" "<<uso[2]<<endl;
}
}
int main(){
    for(int s=8;s<=23;s++){Lista c{0};recorrer(s,s,s-4,c);}
    cout<<"Rama D no positiva "<<pruebas<<" valores de alfa en "<<casos<<" órdenes"<<endl;
    inc();
    piezas();
    sufijo::comprobar_todos();
    cout<<"Sin discrepancias."<<endl;
}
