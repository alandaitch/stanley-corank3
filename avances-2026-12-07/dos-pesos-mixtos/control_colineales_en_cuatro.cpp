// COLINEALES_EN_CUATRO. Adaptado de NO_COLINEALES_EN_CUATRO.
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

const Lista M2={7,7,3,3},B2={9,7,5,3,1,1},vacia={};
struct Opcion { int y,m,b,a; Lista H; };
const vector<Opcion> extras={
    {4,2,0,4,{9,7,5,5}}, {4,0,2,4,{11,9,7,3,1,1}},
    {4,3,0,5,{9,9,7,5,3}},{8,2,0,8,{11,11,11,7,5,5}},
    {12,0,2,4,{9,9,7,5,1,1}}
};
void piezas(){
    ifstream f("marcas_colineales_en_cuatro.txt");
    int piezas=0,celdas=0;
    auto verificar=[&](Lista H,int Y,int B,int A,bool margen){
        ++piezas;
        int s=0,b,a,y;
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
        int g=(i-s-12*a-8*b-2*Y)/4;
        assert(g>=0&&12*a+4*g+8*b+s+2*Y==i);
        assert((hist==Lista{2*a+g+s+2*b+Y,4*a+2*g+3*b+Y,3*a+g+2*b,2*a+b,a}));
    };
    for(int a=0;a<=3;a++)verificar(M2,2,0,a,a==3);
    for(int a=0;a<=3;a++)verificar(B2,0,2,a,a==3);
    for(auto& x:extras)verificar(x.H,x.m,x.b,x.a,true);
    string sobra;assert(!(f>>sobra));
    cout<<"Piezas "<<piezas<<", celdas "<<celdas<<endl;
}
namespace sufijo{
int w,k,dlt,h,E,lam,c;
long long listas=0,ensayos=0,controles=0,alternas[5]{};
Lista parts;
int H[705],b[355],a[355],e[355],n[355],r[355],P[705];

int cota(){
    return !c?0:max(0,3*c+14-2*k);
}
int umbral(){
    int L0=min(2*(w+1),max(0,3*(w-c)-w+24));
    return h+max(15*w-6*c+576,21*w-12*c+168)+2*L0;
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
        if(Y && k<7)break;
        int g=(Y+7)/8,mu=2*g-Y/4;
        for(int be=(dlt||!g);2*be<=w-3;be++){
            int dlo=g?Y+2*be:2,dhi=g?dlo:2*be;
            if(dlo>w-1-max(B0,2*be))break;
            int J=max({0,w-1-dhi-2*be,B0-2*be,3*(w-1)-6*(k-1)+10*dlt-4*be}),Ju=w-1-dlo-2*be;
            if(g && Ju+4*be<8)continue;
            while(J<=Ju){
                bool ok=false;
                for(int u:{3,5}){
                    int d=2*(u-1),N=6*(k-1-dlt)-(w-1-J-4*be);
                    if(N%d||N<6*d)continue;
                    int y=N/d,R=k+J/2+be-dlt-1;
                    if(y>(R/u)*((R-R/u)/(u-1)))continue;
                    if(c&&R<u*((c+4)/2))continue;
                    ok=true;
                }
                if(ok)break;
                J+=2;
            }
            if(J>Ju)continue;
            ++ensayos;
            if(A>=guard+9*Y+2*be)continue;
            int bm=mu && J>=4?2:0,bb=mu && !bm?2:0;
            int q=Y/2+bm+2*bb;
            int cost=9*Y;
            assert(be>=bb);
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
                int hmin=A+2*pre*dlt-h-J-8*beta0;
                if(!alterna)assert(!g||hmin>=costo+(mu?0:24));
                if(!alterna && g&&!mu)assert(b[q]>=7&&b[q+1]>=5&&T>=2);
                if(capacity+11>=A+loss-h-J-8*beta0-4*lam)return -1;
                return alterna?0:capacity/12+1;
            };
            int falta=prueba(q,cost,bm?M2:(bb?B2:vacia),be-bb,false);
            if(falta<0)continue;
            bool bien=false;
            for(int idx=0;idx<int(extras.size());idx++){
                auto& x=extras[idx];
                if((x.y!=Y&&!(Y==12&&idx==0))||be<x.b||J<2*x.m)continue;
                int q2=Y/2+x.m+2*x.b;
                assert(q2==int(x.H.size())+4*(Y==12));
                int al=x.a+6*(Y==12);
                if(al>falta)continue;
                if(prueba(q2,12*al,x.H,be-x.b,true)!=-1)continue;
                ++alternas[idx];bien=true;break;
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
    for(w=7;w<=151;w+=2)for(k=1;k<=w+1;k++){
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
    cout<<"Alternativas";for(auto x:alternas)cout<<" "<<x;cout<<endl;

}
}
int main(){
    piezas();sufijo::comprobar_todos();
}
