// NO_COLINEALES_EN_CUATRO. Adaptado de SIETE_UNITARIOS_EN_CUATRO.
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


int triangular(int x) {return x*(x+1)/2;}
const Lista bajas={7,5,1},altas={9,9,7,5,1};
const Lista corta={9,7,5,3,1},larga={9,9,9,7,5,3,1};
struct Opcion{int Y,B,A;Lista H;};
const vector<Opcion> extras={
    {4,0,3,{9,7,3}},{4,0,4,{9,9,7}},{4,0,4,{11,7,7}},{4,0,3,{7,7,5}},
    {8,0,3,{7,5,5,1,1}},{8,0,4,{9,7,3,3,3}},{12,0,6,{11,11,9,3,1,1,1}},
    {16,0,10,{11,11,11,11,7,3,3,3,1}},{20,0,5,{9,9,9,1,1,1,1}},
    {24,0,10,{9,9,9,9,9,7,3,3,3}},{28,0,9,{9,9,9,9,9,5,5}},
    {4,1,5,{11,9,7,5,3}}
};
void piezas(){
    ifstream f("marcas_no_colineales_en_cuatro.txt");
    int piezas=0,celdas=0;
    auto verificar=[&](Lista H,int Y,int B,int A,bool margen){
        ++piezas;
        int s=2,b,a,y;
        string marks;
        f>>y>>b>>a>>marks;
        assert(f && y==Y && b==B && a==A);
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
                assert(z<=1);
        }
        int g=(i-s-12*a-8*b)/4;
        assert(g>=0&&12*a+4*g+8*b+s==i);
        assert((hist==Lista{2*a+g+s+2*b,4*a+2*g+3*b,3*a+g+2*b,2*a+b,a}));
    };
    for(int a=0;a<=4;a++)verificar(corta,8,0,a,a==4);
    for(int a=0;a<=7;a++)verificar(larga,12,0,a,a==7);
    for(auto& x:extras)verificar(x.H,x.Y,x.B,x.A,true);
    string sobra;assert(!(f>>sobra));
    cout<<"Piezas "<<piezas<<", celdas "<<celdas<<endl;
}
namespace sufijo{
int w,k,dlt,h,E,lam,c;
long long listas=0,ensayos=0,controles=0,alternas[12]{};
Lista parts;
int H[705],b[355],a[355],e[355],n[355],r[355],P[705];

int cota(){
    return !c?0:max(0,c+6-(k<=2?0:2*k));
}
int umbral(){
    int L0=min(2*(w+1),max(0,3*(w-c)-w+24));
    return h+15*w-6*c+2*L0+306;
}
bool compatible(int D,int j,int be){
 for(int U:{2,4,6,8}){
   int u=U==2?3:5;
   int M=(j-U)/2+(!k);
   if(M<0)continue;
   int m=M+be-dlt;
   int d0=(w+6-u+2*(k>0)*dlt)/2;

   int x2=M+2*(be-dlt)+3*k-d0;
   if(x2<0)continue;
   if(U==2) {
    if(x2%2)continue;
    int x=x2/2, R=k+m;
    if(x>R/3*((R-R/3)/2)||d0-x>3*((c+4)/2))continue;
    if(!k&&d0<6)continue;
   }
   if(U==6&&m+k<1)continue;
   if(k==3 && parts.size()>=2 && parts[1]>=6){
     int d2=(parts[1]+4)/2;
     if(k+m+6<3*(d2+(u==3)) && (u==5||k+m<(c+4)/2+d2))continue;
   }
   if(!c){return true;}
   for(int a=0;a<u;a+=2){
    if(a==4&&U!=4)continue;
    int z=u-a,d=(c+6-a)/2;
    int C=a/2+max(a*((z+1)/2),a*z-z*(z-1)/2)-u/2;
    if(d>k+m||z*d>k+m+min(z*(z-1),2*(U-C)))continue;
    if(z==1&&d>m&&k-d+m<2*a+(a==2&&d-m>=3))continue;
    if(z>=3&&x2<(z-1)*d-min(z*(z-1),2*(U-C)))continue;
    return true;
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
    if(A>=guard+max(w,9*(w-1-B0)))return;
    for(int Y=0;Y<=w-1;Y+=4){
        if(Y && k<3)break;
        int g=(Y+7)/8,mu=2*g-Y/4;
        int q=g?Y/2+1:0;
        for(int be=(dlt||!g);2*be<=w-3;be++){
            int dlo=g?Y+2*be:2,dhi=g?dlo:2*be;
            if(dlo>w-1-max(B0,2*be))break;
            int J=max({0,w-1-dhi-2*be,B0-2*be}),Ju=w-1-dlo-2*be;
            ++ensayos;
            if(A>=guard+max(0,9*Y-12)+2*be)continue;
            while(J<=Ju&&!compatible(w-1-2*be-J,J,be))J+=2;
            if(J>Ju)continue;
            bool sat=g && J==2 && be==0;
            assert(!sat||Y>=8);
            int cost=g?9*Y-12-12*sat:0;
            if(g)assert(A+(dlt&&k?2*pre:0)-h-Ju-8*be>=cost);
            int beta0=be;
            auto prueba=[&](int q,int costo,const Lista& cierre,int be,bool alterna){
                ++controles;
                int eta=0;
                if(q+be>m){assert(alterna);return 0;}
                while(eta<be&&b[q+be-eta-1]<3)eta++;
                if(eta)assert(!g&&4*eta<=4*be-w+1+J&&b[q+eta-1]>=6&&eta<=be-eta);
                int ini=q-int(cierre.size());
                for(int i=0;i<=m;i++){
                    e[i]=i>=q?0:(i<ini?9:cierre[i-ini]);
                    r[i]=(i>=q&&i<q+be-eta)+(i>=q&&i<q+eta);
                    n[i]=b[i]-e[i]-3*r[i];if(n[i]<0){assert(alterna);return 0;}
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
                if(capacity+11>=A+loss-h-J-8*beta0-4*lam)return -1;
                if(alterna)return 0;
                return capacity/12+1;
            };
            const Lista& cierre=sat?(mu?larga:corta):(mu?bajas:altas);
            int falta=prueba(q,cost,cierre,be,false);
            if(falta==-1)continue;
            bool bien=false;
            for(int idx=0;idx<(int)extras.size();idx++){
                auto& x=extras[idx];
                if(Y!=x.Y||be<x.B)continue;
                int q2=q+2*x.B, inicial=q2-int(x.H.size());
                assert(inicial>=0 && inicial%4==0);
                int al=x.A+6*(inicial/4);
                if(al>falta)continue;
                if(prueba(q2,12*al,x.H,be-x.B,true)!=-1)continue;
                assert(w>=11);++alternas[idx];bien=true;break;
            }
            assert(bien);
        }
    }
}
void dfs(int v,int l){
    if(!v){check();return;}
    for(int j=min(l,v);j>=2;j-=2){
        if(parts.size()==1&&k<=1&&c+j>(k?w-7:w-4))continue;
        parts.push_back(j);dfs(v-j,j);parts.pop_back();
    }
}
void comprobar_todos(){
    int cotas=0;
    for(int u:{3,5})for(int a=0;a<u-1;a+=2)
    for(int k=0;k<=8;k++)for(int c=2;c<=8;c+=2)
    for(int m=0;m<=7;m++)for(int U=u-1;U<=(u==3?2:8);U+=2){
        int z=u-a,d=(c+6-a)/2;
        int C=a/2+max(a*((z+1)/2),a*z-z*(z-1)/2)-u/2;
        if(z*d>k+m+min(z*(z-1),2*(U-C)))continue;
        int margen=U+2*m+2*(k&&!(k%2))-c;
        assert(margen>=(k<=2?6:2)||(margen==0 && u==3&&c==2&&k==7&&m==0));
        ++cotas;
    }
    cout<<"Cotas de incidencia "<<cotas<<endl;
    for(w=7;w<=699;w+=2)for(k=0;k<=w+1;k++){
        dlt=(k+1)%2;
        h=k?k/2-dlt:1;
        int v=k?k-dlt:1,V=w-v;
        for(c=0;c<=V;c+=2){
            if(!c&&k<2)continue;
            if(cota()>w-3)continue;
            int A=max((w*w-c*V-v)/2,c*(w-c)+triangular(v-1));
            if(A>=umbral()+max(w,9*(w-1-cota())))continue;
            for(lam=0;2*lam<=V-c;lam++){
                E=V-2*lam;
                if(!c&&E)continue;
                if(c)parts.push_back(c);
                dfs(E-c,c);
                if(c)parts.pop_back();
            }
        }
    }
    cout<<"Sufijos "<<listas<<", ensayos "<<ensayos<<", posiciones "<<controles<<endl;
    cout<<"Segundas opciones";
    for(long long r:alternas)cout<<" "<<r;
    cout<<endl;
}
}
int main(){
    piezas();sufijo::comprobar_todos();
}
