// Verificación independiente de PDIA1, parte finita. C++17, sin NDEBUG.
#ifdef NDEBUG
#error Se requieren aserciones
#endif
#include <algorithm>
#include <cassert>
#include <array>
#include <iostream>
#include <fstream>
#include <vector>
#include <functional>
#include <set>
#include <numeric>
#include <map>
using namespace std;
using V=vector<int>;
long long part,perfiles,ensayos,exactos,tuplas,tests,sols,celdas,opciones,tableros;
set<V> tabla;
int dos(int a){return a>1 ? a*(a-1)/2:0;}
int area(const V& g){
    int p=0,a=0;
    for(auto z:g){a+=p*z;p+=z;}
    return a;
}

void marcas(const char* archivo){
    ifstream f(archivo);
    int a,b,j,m,k;
    while (f>>a>>b>>j>>m>>k){
        V g(k);
        for(auto& h:g) f>>h;
        int G=accumulate(g.begin(),g.end(),0),A=area(g);
        int S=j-2*m,gam=(A-j-12*a-8*b)/4;
        assert(S>=0 && gam>=0 && j+12*a+8*b+4*gam==A);
        V obj={S+m+b+gam+a+b+a, m+b+2*(gam+a)+2*b+2*a,
               gam+a+2*b+2*a,b+2*a,a};
        string clave;
        f>>clave;
        assert(int(clave.size())==A && g[0]==*max_element(g.begin(),g.end()));
        vector<pair<int,int>> marca;
        int t=0,x=0,y=G,fmax=min(m,G/3);
        for(auto z:g){
            y-=z;
            for(int l=0;l<z;l++,x++){
                for(int u=0;u<y;u++,t++){
                    if(clave[t]=='1'){
                        assert(x || u>=3*fmax || u%3);
                        marca.emplace_back(x,u);
                    }else assert(clave[t]=='0');
                }
            }
        }
        x=0;y=G;
        for(auto z:g){
            y-=z;
            for(int l=0;l<z;l++,x++){
                for(int u=0;u<y;u++){
                    int edad=2*G+1;
                    for(auto [p,q]:marca) if(p>=x && q>=u) edad=min(edad,p+q-x-u);
                    assert(edad<=4 && --obj[edad]>=0);
                }
            }
        }
        for(auto v:obj) assert(v==0);
        sort(g.rbegin(),g.rend());
        g.insert(g.end(),{a,b,j,m});
        assert(tabla.insert(g).second);
        celdas+=A;
    }
    assert(f.eof());
}

struct limites{
    int T=0,Z=0,X=0,O=0;
    bool vale(int a,int b,int x,int o)const{
        return T>=a&&Z>=b&&X>=x&&O>=o;
    }
};

struct ensayo{
    int L=0,n;
    V H;
    vector<pair<int,int>> pos;
    V c;
    ensayo(const V &g,bool modificada,bool menos){
        int G=accumulate(g.begin(),g.end(),0);
        V p, imp,par;
        auto camino=[&](int v,int w){while(v>=w) p.push_back(v--);};
        for(int z:g)(z%2?imp:par).push_back(z);
        if(G%2){
            camino(g[0],1+g[0]%2);
            for(int i=1;i<g.size();i++) if(g[i]%2==0) camino(g[i],1);
            for(int i=1;i<g.size();i++) if(g[i]%2==1) camino(g[i],2);
            p.insert(p.end(),imp.size(),1);
        }else{
            if(g[0]%2==0)for(int v:par)camino(v,1);
            if(modificada){camino(g[0],g[0]-1);camino(g[0],g[0]-1);imp[0]-=2;imp[1]-=2;}
            for(int i=0;i<imp.size();i+=2){
                int u=imp[i],v=imp[i+1];
                camino(u,v+1);
                p.push_back(v); p.push_back(v);
                camino(v-1,1);camino(v-1,1);
            }
            if(g[0]%2==1)for(int v:par)camino(v,1);
        }
        assert(p.size()==G);
        int d=0;
        H.assign(G+4,0);
        for(int i=0;i<G;i++) H[i]=G-i-p[i];
        assert(H[0]==G-g[0] && is_sorted(H.rbegin(),H.rend()));
        n=(G+1)/2;
        c.assign(n+1,0);
        for(int i=0;i<n;i++){
            int a=H[2*i],b=H[2*i+1];
            assert(0<=a-b&&a-b<=1);
            d+=a-b; L+=a-b+2*(b%2);
            c[i]=menos&&b%2?max(b-3,0):b;
        }
        assert(d==int(imp.size())/2 && is_sorted(c.rbegin(),c.rend()));
        for(int y=0;y+4<=c[0];y+=4)
            for(int i=0;i<n&&y+4<=c[i];i++)
                if(c[i+1]>=y+2||H[2*i+2]<=y)pos.emplace_back(y,i);
    }
    limites calcula(int a) const {
        limites z;
        z.T=pos.size();
        if(z.T<a) return z;
        V m(n+1);
        for(int j=0;j<a;j++){
            auto [y,i]=pos[j];
            m[i]=y+4;
            if(H[2*i+2]>y) m[i+1]=y+2;
        }
        assert(accumulate(m.begin(),m.end(),0)<=4*a+H[0]);
        for(int i=0;i<n;i++){
            assert(m[i]<=c[i]);
            int b=H[2*i+1],nq=b-m[i],t=nq/3,j=H[2*i+3]-m[i];
            if(H[2*i+2]>H[2*i+3] && nq%3==0 && j>=0&&j<nq&&j%3==0) t--;
            z.Z+=t;
            z.X+=(t+b%2)/2;
            z.O+=(t>0 && b%2);
        }
        return z;
    }
};
set<array<int,8>> clasificar(const V& g){
    set<array<int,8>> opciones;
    V u(g.size()),d(g.size());
    function<void(int)> generar=[&](int i){
        if(i<g.size()){
            for(int w=0;2*w<=g[i];w++){
                u[i]=g[i]-2*w;d[i]=w;
                if(i && g[i]==g[i-1] && d[i]<d[i-1])continue;
                generar(i+1);
            }
            return;
        }
        int U=accumulate(u.begin(),u.end(),0),D=accumulate(d.begin(),d.end(),0);
        if(U<2)return;
        int l=0,j=0,UU=area(u),DD=area(d),UD=(area(g)-UU-4*DD)/2;
        int x=UU,y=DD,z=UD;
        for(int i=0;i<g.size();i++){
            l+=(u[i]>0);j+=(d[i]>0);
            x=min(x,UU-u[i]*(U-u[i]));
            y=min(y,DD-d[i]*(D-d[i]));
            z=min(z,UD-u[i]*(D-d[i])-d[i]*(U-u[i]));
        }
        opciones.insert({l,j,UU,DD,UD,x,y,z});
    };
    generar(0);
    return opciones;
}

struct estado{
    int S=0,rayu=0,rayd=0,U=0,D=0,V=0,x=0,y=0,z=0;
    void agregar(int u,int d,int q){
        if(!q) return;
        S+=q*(u/2);
        rayu=max(rayu,u);rayd=max(rayd,d);
        U+=q*dos(u);D+=q*dos(d);V+=q*u*d;
        x+=q*dos(u-1);y+=q*dos(d-1);z+=q*max(u*d-max(u,d),0);
    }
};

bool factible(int nr,int a,int b,int gam,int M,int S,const set<array<int,8>>& op){
    V cuantos={0,0,0,M,gam,b,a};
    auto posible=[&](const estado &t,bool final){
        if(t.S>S)return false;
        for(const auto &r:op){
            if(r[0]<t.rayu||r[1]<t.rayd||r[5]<t.x||r[6]<t.y||r[7]<t.z)continue;
            if(final ? r[2]==t.U&&r[3]==t.D&&r[4]==t.V : r[2]>=t.U&&r[3]>=t.D&&r[4]>=t.V)
                return true;
        }
        return false;
    };
    function<bool(int,int,int,estado)> gen=[&](int w,int d,int q,estado t){
        if(!posible(t,false))return false;
        if(w==2){
            tests++;
            t.agregar(2,0,S-t.S);
            return posible(t,true);
        }
        int u=w-2*d;
        if(u+d<=nr){
            for(int k=d?0:q;k<=q;k++){
                estado r=t;
                r.agregar(u,d,k);
                if(k==q){
                    if(gen(w-1,(w-1)/2,cuantos[w-1],r))return true;
                }else if(gen(w,d-1,q-k,r))return true;
            }
        }else if(!q && gen(w-1,(w-1)/2,cuantos[w-1],t))return true;
        return false;
    };
    return gen(6,3,a,{});
}
void barrer(V g,int A,int D,int G,int h,int k){
    perfiles++;
    int E=0;for(int v:g)if(v%2==0)E+=v;
    int eta=k==3&&E>0?1:(k==5?2:0);
    int Q=G%2?(E/2+eta+1)/2:0;
    bool var=G%2==0&&g[0]%2&&g[0]>=3&&g[1]==g[0];
    tableros+=1+var;
    ensayo p(g,false,false);
    ensayo q(g,var,G%2);
    bool creado=false;
    set<array<int,8>> op;
    int inf=max(h,(k*(k-1)+9)/10);
    for(int a=0;a<=min(D/4,(A-h)/12);a++){
        ensayos++;
        opciones+=1+var;
        limites u=p.calcula(a),v=q.calcula(a);
        int bm=min((A-h-12*a)/8,(D-4*a)/2);
        int xu=min((p.L-h)/4,G%2?bm:bm/2);
        int xv=min((q.L-h)/4,G%2?bm:bm/2);
        bool pu=u.vale(a,bm,xu,min(Q,xu)),pv=v.vale(a,bm,xv,min(Q,xv));
        if(G%2 ? pu||pv : pu&&pv)continue;
        for(int b=0;b<=bm;b++){
            for(int j=A-12*a-8*b;j>=inf;j-=4){
                int gam=(A-12*a-8*b-j)/4;
                bool segunda=var && j+2*b>=q.L;
                int L=segunda?q.L:p.L;
                if(j+4*b<L||j+2*b<L-2*Q)continue;
                int x=max((L-j)/4,0);
                if((!segunda&&u.vale(a,b,x,2*x-b)) || ((G%2||segunda)&&v.vale(a,b,x,2*x-b)))continue;
                exactos++;
                if(!creado){op=clasificar(g);creado=true;}
                for(int m=0;m<=j/2;m++){
                    tuplas++;
                    if(!factible(g.size(),a,b,gam,m,j-2*m,op))continue;
                    V r=g;
                    r.insert(r.end(),{a,b,j,m});
                    if(!tabla.erase(r)){
                        cerr<<"Falta:";
                        for(int w:r)cerr<<' '<<w;
                        cerr<<endl;
                        assert(false);
                    }
                    sols++;
                }
            }
        }
    }
}

void particiones(int s,int resto,V g){
    if(resto){
        for(int i=1;i<=min(resto,g.empty()?s-1:g.back());i++){
            g.push_back(i);
            particiones(s,resto-i,g);
            g.pop_back();
        }
        return;
    }
    part++;
    int D=area(g),k0=0;
    for(auto v:g)k0+=v%2;
    for(int r=g[0];r<s*s+s+40;r++){
        int k=k0+r%2,h=k/2,G=r+s,A=r*s+D;
        if(G>=13&&A>=15*G+6*s+h){
            if(s>15)break;
            continue;
        }
        V b=g;
        b.insert(b.begin(),r);
        barrer(b,A,D,G,h,k);
    }
}

void tabla_pequena(){
    int K[]={0,0,1,3,2,6,3}, B[]={0,0,1,2,2,4,3};
    int limK[]={0,0,0,6,8}, limB[]={-2,-4,0,6,8};
    for(int u=3;u<=11;u+=2){
        int p=1000,q=1000;
        for(int l=0;l<=u/2;l++)for(int t=2;t<=min(6,u-l);t++){
            int x=min({l,t,u-t}), ext=u-t;
            int incidencias=ext*t-x+t;
            for(int i=0;i<t;i++)incidencias+=(ext-(i<x)+t-2)/(t-1);
            int falta=incidencias-t-3*u+2*l+3;
            p=min(p,falta+2*K[t]);
            q=min(q,falta+2*B[t]);
            if(falta+2*B[t]<0)assert(l==0&&t==u);
        }
        assert(p==limK[(u-3)/2]&&q==limB[(u-3)/2]);
    }
}

int main(int argc,char**argv){
    assert(argc==2);
    tabla_pequena();
    marcas(argv[1]);
    cout<<"Marcaciones "<<tabla.size()<<" celdas "<<celdas<<endl;
    for(int s=2;s<=42;s++)particiones(s,s,{});
    cout<<"Particiones "<<part<<" perfiles "<<perfiles<<" valores de alfa "<<ensayos<<endl;
    cout<<"Tableros con variantes "<<tableros<<" valores de alfa con variantes "<<opciones<<endl;
    cout<<"Fallos de (9) exacto "<<exactos<<" incluidas opciones de M "<<tuplas<<endl;
    cout<<"Listas de tipos completas examinadas "<<tests<<" supervivientes "<<sols<<endl;
    assert(tabla.empty()&&sols==40);
    cout<<"Sin diferencias."<<endl;
}
