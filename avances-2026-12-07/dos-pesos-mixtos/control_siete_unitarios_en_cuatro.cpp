// SIETE_UNITARIOS_EN_CUATRO. Adaptado de NUEVE_UNITARIOS_EN_CUATRO.
// C++17 con aserciones activas.
#ifdef NDEBUG
#error Ejecutar sin -DNDEBUG
#endif
#include <array>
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
    int u=7,comp=0;
    auto cert=[&](int t,int m,int A,int B,int C,int D,int F,int G,int H,int I,int J){
        int z=u-t;
        assert(min({F,H,I,J})>=0);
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
        assert(B*t+D*z-2*F+I>=2*m && G*z+H*(z%2)>=2*m*(z%2));
    };
    cert(6,5,5,2,0,-2,0,10,0,0,6);
    cert(7,2,0,2,0,0,5,0,0,0,1);
    cert(7,1,0,1,0,0,0,0,0,0,3);
    cout<<"Comparaciones de PIQ (3) "<<comp<<endl;
    int r=0;
    for(int a=0;a<=4;a+=2){
        int z=7-a;
        int C=a/2+max(a*((z+1)/2),a*z-triangular(z-1))-3;
        assert(C+z*(16-a)-3*triangular(z-1)>=32);
        for(int c=2;c<=8;c+=2)for(int k=0;k<=8;k++)
        for(int m=0;m<=7;m++)for(int U=4;U<=18;U+=2) {
            int d=(c+6-a)/2;
            if(z*d>k+m+min(z*(z-1),2*(U-C)))continue;
            assert(U+2*m+2*(k && k%2==0)>=c+6);
            ++r;
        }
    }
    cout<<"Incidencias de corte par pequeño "<<r<<endl;
}

const Lista bajas={7,5,1},altas={9,9,7,5,1};
const Lista extras[3]={{7,7,3,3},{13,11,9,7,3},{13,13,13,11,5,3,3}};
void piezas(){
    ifstream f("marcas_siete_unitarios_en_cuatro.txt");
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
    for(int a=0;a<=2;a++)verificar(bajas,2,a,true,a==2);
    for(int a=0;a<=5;a++)verificar(altas,2,a,true,a==5);
    verificar(extras[0],4,3,true,true);
    verificar(extras[1],2,7,true,true);
    verificar(extras[2],2,10,true,true);
    string sobra;assert(!(f>>sobra));
    cout<<"Piezas "<<piezas<<", celdas "<<celdas<<endl;
}
namespace sufijo{
int w,k,dlt,h,E,lam,c;
long long listas=0,ensayos=0,controles=0,alternas[3]{};
Lista parts;
int H[705],b[355],a[355],e[355],n[355],r[355],P[705];
int cota(){
    int B0=0;
    if(c>=10)B0=max(B0,3*c+2-2*k);
    if(c&&k<=8)B0=max(B0,c+6);
    return B0;
}
int umbral(){
    int L0=min(2*(w+1),max(0,3*(w-c)-w+24));
    return h+15*w-6*c+2*L0+306;
}
void extremos(){
    int comunes=0,especiales=0;
    for(w=73;w<=699;w+=2)for(k=0;k<=w+1;k++){
        dlt=(k+1)%2;
        h=k?k/2-dlt:1;
        int v=k?k-dlt:1;
        for(c=0;c<=w-v;c+=2){
            int A=max((w*w-c*(w-v)-v)/2,c*(w-c)+triangular(v-1));
            if(w<=119 && cota()<=w-3) {
                assert(A>=umbral()+max(w,9*(w+3-cota())));
                ++comunes;
            }
            if(k>=7 && w-c>33){
                assert(A>=umbral()+max(w,11*k));
                ++especiales;
            }
        }
    }
    cout<<"Cotas de área "<<comunes<<" y "<<especiales<<endl;
}
bool compatible(int D,int j,int be){
 for(int U=0;U<=18;U+=2){
  if(U==2||U==0&&(k<9||2*D>k-1||D>2*be||j+4*be<7*(w-1)-6*(k-1)+18*dlt))continue;
  int M=(j-U)/2+(!k);
  if(M<0)continue;
  int m=M+be-dlt;
  for(int t:{3,4,6,7}){
   if(t==7&&U!=0||t==6&&(U!=6||5*D>6*k-30)||t==4&&U<8||t==3&&(U<4||2*(m+k)<18-U))continue;
   if(!c)return true;
   for(int a=0;a<=min(6,t);a+=2){
    if(t==7&&a||t==3&&U==4&&a||t==6&&a==4)continue;
    int z=7-a,d=(c+6-a)/2;
    int C=a/2+max(a*((z+1)/2),a*z-z*(z-1)/2)-3;
    if(d<=k+m&&z*d<=k+m+min(z*(z-1),2*(U-C)))return true;
   }
  }
 }
 return false;
}
void check(){
    ++listas;
    int m=w/2,pos=0,term=k?k-dlt:0;
    for(int x:parts)for(int q=x;q;q--)P[pos++]=q;
    if(k && !E && !dlt){P[pos++]=1;P[pos++]=1;term-=2;}
    for(int q=0;q<lam;q++){P[pos++]=0;P[pos++]=-1;}
    while(term-->0)P[pos++]=1;
    if(!k)P[pos++]=0;
    assert(pos==w);
    int A=0;
    for(int i=0;i<w;i++)A+=H[i]=w-i-P[i];
    H[w]=0;
    for(int i=0;i<=m;i++){
        a[i]=H[2*i];b[i]=H[2*i+1];
        assert((b[i]%2)==(i<m));
    }
    const int B0=cota(), guard=umbral(),pre=k?w-1+2*dlt:0;
    if(A>=guard+max({w,9*(w+3-B0),k>=7?11*k:0}))return;
    for(int Y=0;Y<=w-1;Y+=4){
        if(!k && Y)break;
        int g=(Y+7)/8,mu=2*g-Y/4;
        int q=g?Y/2+1:0,cost=g?9*Y-12:0;
        for(int be=(dlt||!g);2*be<=w-3;be++){
            int dlo=g?Y+2*be:2,dhi=g?dlo:2*be;
            int BB=5*dlo<=6*k-30-20*dlt?0:B0;
            if(dlo>w-1-max(BB,2*be))break;
            int J=max({0,w-1-dhi-2*be,BB-2*be}),Ju=w-1-dlo-2*be;
            ++ensayos;
            if(A>=guard+cost+2*be)continue;
            while(J<=Ju&&!compatible(w-1-2*be-J,J,be))J+=2;
            if(J>Ju)continue;
            if(g)assert(A+(dlt&&k?2*pre:0)-h-Ju-8*be>=cost);
            auto prueba=[&](int q,int costo,const Lista& cierre,bool alterna){
                ++controles;
                int eta=0;
                assert(q+be<=m);
                while(eta<be&&b[q+be-eta-1]<3)eta++;
                if(eta)assert(!g&&4*eta<=4*be-w+1+J&&b[q+eta-1]>=6&&eta<=be-eta);
                int ini=q-int(cierre.size());
                for(int i=0;i<=m;i++){
                    e[i]=i>=q?0:(i<ini?9:cierre[i-ini]);
                    r[i]=(i>=q&&i<q+be-eta)+(i>=q&&i<q+eta);
                    n[i]=b[i]-e[i]-3*r[i];assert(n[i]>=0);
                }
                int T=0;
                bitset<180> mask;
                for(int i=m-1;i>=-1;i--){
                    int foot=i<0?(g?(e[0]+1)%4:0):e[i];
                    int top=i<0?pre:n[i]+foot;
                    bitset<180> now;
                    for(int y=foot;y+4<=top;y+=4){
                        int j=y-e[i+1];
                        if(y>=a[i+1] || (j>=0&&j%4==0&&j+2<=n[i+1]) ||
                          (i<0&&g&&y<e[0]) ||
                          (j>=0&&(j%4==1||j%4==2)&&mask[j/4])){
                            now[(y-foot)/4]=true;
                            if(i>=0)T++;
                        }
                    }
                    mask=now;
                }
                int loss=max(0,2*pre-12*(int)mask.count());
                int capacity=12*T+costo;
                if(capacity+11>=A+loss-h-J-8*be-4*lam)return -1;
                assert(!alterna);
                return capacity/12+1;
            };
            const Lista& cierre=mu?bajas:altas;
            int falta=prueba(q,cost,cierre,false);
            if(falta==-1)continue;
            assert(Y && Y<=12);
            int i=Y/4-1,al=(i==0?3:(i==1?7:10));
            assert(al<=falta);
            assert(prueba((int)extras[i].size(),12*al,extras[i],true)==-1);
            ++alternas[i];
        }
    }
}
void dfs(int v,int l){
    if(!v){c=E?parts[0]:0;check();return;}
    int minimo=w>=73&&parts.empty()?w-33:2;
    for(int j=min(l,v);j>=minimo;j-=2){
        parts.push_back(j);dfs(v-j,j);parts.pop_back();
    }
}
void comprobar_todos(){
    extremos();
    for(w=7;w<=699;w+=2)for(k=0;k<=w+1;k++){
        if(w>=73 && (k<7||k>34))continue;
        dlt=(k+1)%2;
        h=k?k/2-dlt:1;
        int V=w-(k?k-dlt:1);
        for(lam=0;2*lam<=V;lam++){
            E=V-2*lam;
            if(!E&&(k<2||w>=73))continue;
            dfs(E,E);
        }
    }
    cout<<"Sufijos "<<listas<<", ensayos "<<ensayos<<", posiciones "<<controles<<endl;
    cout<<"Segundas opciones "<<alternas[0]<<" "<<alternas[1]<<" "<<alternas[2]<<endl;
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
