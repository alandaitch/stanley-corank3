// Revisión independiente. c++ -std=c++17 -O3 prueba.cpp -o prueba
#ifdef NDEBUG
#error Activar las aserciones
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>

using namespace std;
using LL = long long;
using Hist = array<int,4>;
using Key = vector<int>;
using Rays = array<int,40>;
static map<Key,int> need;
static int c2(int n) { return n*(n-1)/2; }
static int ceilq(int a,int b){return (a+b-1)/b;}

struct Limits {
    int n, aJ, aB, aK;
    bool valid(Limits w) const {
        return n>=w.n && aJ>=w.aJ && aB>=w.aB && aK>=w.aK;
    }
};

static Limits layout(const Rays &order,int count,int G) {
    // De derecha a izquierda. Para cada rayo contamos cuántas de sus columnas
    // tienen índice par desde uno. Todas ellas tienen la misma altura.
    int b=0, next=0, q=0, Z=0,X=0,O=0;
    for(int i=count-1;i>=0;--i){
        int w=order[i], mult=(G-b)/2-(G-b-w)/2;
        if(mult){
            int t=b/3, edge=min(t,(next+2)/3);
            q+=mult*(b/2);
            Z+=((b+edge)/4)+(mult-1)*((b+t)/4);
            X+=((edge+b%2)/2)+(mult-1)*((t+b%2)/2);
            if(b%2) O+=(edge>0)+(mult-1)*(t>0);
            next=b;
        }
        b+=w;
    }
    assert(b==G);
    return {Z,4*(q+X),4*q+2*O,4*q};
}

// Cada s tiene una tabla para los parámetros (G,k).
static int lowB[845][40],lowK[845][40];
static Limits massBound(int G,int s,int k,int A) {
    int U0=max(3,c2(k)), J0=ceilq(U0,5);
    if(!lowB[G][k]){
        int B=G+max(0,(k-2)/2), K=B;
        for(int z=max(2,k-1);z<=8;z++){
            int y=max(0,ceilq(s-z,2));
            for(int d=y;2*d+z<G;d++){
                int m=G-z-2*d;
                if(z==2 && ((m==1&&k!=3)||(m==2&&k!=2))) continue;
                int uL=max({m*z+z-1,ceilq((m+z)*z,2),c2(k)});
                int uH=m*z+c2(z), v=z*d+max(0,m+1-z)*y;
                int bp=max({ceilq(uL+v,3),ceilq(v,2),v-uH});
                B=min(B,bp);
                K=min(K,max(bp,2*v-3*uH));
            }
        }
        int common=max({ceilq(U0,3),ceilq(G,3),ceilq((k-1)*G,6)});
        lowB[G][k]=max(B,common);
        lowK[G][k]=max(K,common);
    }
    return {(A-J0)/8,A-J0,A-lowB[G][k],A-lowK[G][k]};
}

struct Count {
    LL parts=0,first=0,split=0,types=0,profile=0,trial=0,residual=0,fail=0;
    Count &operator+=(const Count &o){
        parts+=o.parts;first+=o.first;split+=o.split;types+=o.types;
        profile+=o.profile;trial+=o.trial;residual+=o.residual;fail+=o.fail;
        return *this;
    }
    void print(int s)const{
        cout<<s<<' '<<parts<<' '<<first<<' '<<split<<' '<<types<<' '
            <<profile<<' '<<trial<<' '<<residual<<' '<<fail<<'\n'<<flush;
    }
};

struct Cases {
    Rays g,u,d;
    int s,G,A,k,r,head;
    Count cnt;
    Limits caps[8];
    int seen;

    bool covers(Limits L)const{
        for(int i=0;i<seen;i++) if(caps[i].valid(L)) return true;
        return false;
    }
    bool orders(int h,Limits L){
        seen=0;
        Rays w,od,ev;
        int f=0,a=0,b=0;
        head=g[h];
        w[0]=head;
        bool lock=(G==s*s+2||G==s*s+3) && head!=g[r-1];
        int end=r-int(lock);
        if(lock) w[end]=g[r-1];
        for(int i=0;i<end;i++) if(i!=h){
            if(g[i]%2) od[a++]=g[i];
            else ev[b++]=g[i];
            w[++f]=g[i];
        }
        auto test=[&](){
            auto z=layout(w,r,G);
            caps[seen++]=z;
            return z.valid(L);
        };
        if(test()) return true;
        reverse(w.begin()+1,w.begin()+end);
        if(test()) return true;
        int lo=0,hi=a;
        Rays odd;
        for(int j=0;j<a;j++)
            odd[j]=(k%2 && (head+j)%2)?od[lo++]:od[--hi];
        for(int rev=0;rev<2;rev++){
            for(int pattern=0;pattern<3;pattern++){
                if(pattern==2 && a<2) continue;
                int pos=pattern==0?0:pattern==1?a:1;
                copy_n(odd.begin(),pos,w.begin()+1);
                copy_n(ev.begin(),b,w.begin()+1+pos);
                copy(odd.begin()+pos,odd.begin()+a,w.begin()+1+pos+b);
                if(test()) return true;
            }
            reverse(ev.begin(),ev.begin()+b);
        }
        return false;
    }

    void splitPoints(int j,int su=0,int sd=0,int nr=0,int U=0,int V=0,int D=0){
        if(nr+r-j<3) return;
        if(j<r){
            for(int i=(j>0&&g[j]==g[j-1]?d[j-1]:0);2*i<=g[j];i++){
                int a=g[j]-2*i;
                d[j]=i;
                u[j]=a;
                splitPoints(j+1,su+a,sd+i,nr+(a>0),U+a*su,V+a*sd+i*su,D+i*sd);
            }
            return;
        }
        cnt.types++;
        assert(A==U+2*V+4*D);
        int maxd=0,next=0;
        for(int i=0;i<r;i++){
            if(d[i]>=maxd){next=maxd;maxd=d[i];}
            else next=max(next,d[i]);
        }
        int P0=0,mu=U,mf=U+V+D,muv=U+V,mvd=V+D;
        for(int i=0;i<r;i++){
            int a=su-u[i],b=sd-d[i];
            int mx=d[i]==maxd?next:maxd;
            P0+=u[i]*min(b/2,b-mx);
            int x=U-a*u[i],y=V-b*u[i]-a*d[i],z=D-b*d[i];
            mu=min(mu,x);mf=min(mf,x+y+z);
            muv=min(muv,x+y);mvd=min(mvd,y+z);
        }
        P0=min(P0,D);
        int nmax=min({P0+U/3,(3*U+7*V+16*P0)/30,(U+5*V)/10,mf,P0+mu});
        int J=max({ceilq(U,5),2*V-4*P0-3*U,U+2*V-4*mf});
        int B=max({ceilq(U+V,3),V-U,2*V-2*P0-3*U,U+2*V-4*mf});
        int K=max(B,2*V-3*U);
        if(covers({nmax,A-J,A-B,A-K})) return;
        cnt.profile++;
        // Mínimos sobre todos los rayos del primer miembro de cada presupuesto.
        for(int E=0;10*E<=U&&6*E<=mu&&(r>=5||!E);E++)
        for(int H=0;10*E+3*H<=U&&3*H<=V&&6*E+H<=mu&&(r>=4||!H);H++)
        for(int Q=0;10*E+3*H+6*Q<=U&&6*E+H+3*Q<=mu&&(r>=4||!Q);Q++)
        for(int R=0;10*E+3*H+6*Q+R<=U&&3*H+2*R<=V&&6*E+3*H+3*Q+R<=muv;R++)
        for(int P=0;P<=P0&&P<=mvd&&6*E+3*H+3*Q+R+P<=mf&&3*H+2*R+2*P<=V;P++){
            cnt.trial++;
            int C=D+R+Q+P+2*H+2*E,n=P+H+E;
            if(covers({n,4*C,4*C-2*n,4*C-4*n})) continue;
            cnt.residual++;
            for(int T=0;10*E+3*H+6*Q+R+3*T<=U;T++){
                int M=V-2*P-2*R-3*H+T;
                int S=U-4*Q-2*T-2*H-8*E;
                assert(4*C+2*M+S==A && M>=0 && S>=k/2);
                Key key={C+M+S,2*C+M-n,C,n,head};
                key.insert(key.end(),g.begin(),g.begin()+r);
                need[key]++;
                cnt.fail++;
            }
        }
    }

    void enumerate(int left,int minimum,int t,int area,int odd){
        if(!left){
            if(t<2) return;
            r=t+1;
            int end=s<=29?s*s+3:39;
            for(int mx=minimum;mx+s<=end;mx++){
                cnt.parts++;
                g[t]=mx;
                A=area+s*mx;
                k=odd+mx%2;
                G=s+mx;
                auto L=massBound(G,s,k,A);
                for(int i=0;i<r;i++) if(!i||g[i]!=g[i-1]){
                    cnt.first++;
                    if(!orders(i,L)){
                        cnt.split++;
                        splitPoints(0);
                    }
                }
            }
            return;
        }
        for(int z=minimum;z<=left;z++){
            g[t]=z;
            enumerate(left-z,z,t+1,area+z*(s-left),odd+z%2);
        }
    }
};

static void check(const string &filename) {
    ifstream file(filename);
    assert(file);
    LL count=0,cells=0,marks=0;
    string line;
    while(getline(file,line)){
        if(line.empty()||line[0]=='#') continue;
        replace(line.begin(),line.end(),',',' ');
        istringstream in(line);
        Key h(4);
        for(auto &x:h) assert(in>>x);
        char c;
        assert(in>>c && c=='|');
        vector<int> order;
        int v;
        while(in>>v){assert(v>0);order.push_back(v);}
        in.clear();
        assert(in>>c && c=='|' && order.size()>=3);
        int G=accumulate(order.begin(),order.end(),0);
        int top=*max_element(order.begin(),order.end()),s=G-top;
        if((G==s*s+2||G==s*s+3)&&order[0]!=top) assert(order.back()==top);
        vector<vector<int>> ages;
        int height=G;
        for(int g:order){
            height-=g;
            for(int i=0;i<g;i++) ages.emplace_back(height,-1);
        }
        int x,y;
        while(in>>x){
            assert(in>>y);
            assert(x>=0 && x<G && y>=0 && y<(int)ages[x].size() && ages[x][y]<0);
            ages[x][y]=0;
            marks++;
        }
        assert(in.eof());
        // Relajación desde todas las marcas por las dos direcciones de sombra.
        for(int z=1;z<=3;z++){
            for(int i=0;i<G;i++) for(int j=0;j<(int)ages[i].size();j++)
                if(ages[i][j]==z-1){
                    if(i>0&&ages[i-1][j]<0) ages[i-1][j]=z;
                    if(j>0&&ages[i][j-1]<0) ages[i][j-1]=z;
                }
        }
        Hist hist={};
        for(const auto &row:ages) for(int a:row){
            assert(0<=a&&a<=3);
            hist[a]++;
            cells++;
        }
        assert(equal(hist.begin(),hist.end(),h.begin()));
        h.push_back(order[0]);
        sort(order.begin(),order.end());
        h.insert(h.end(),order.begin(),order.end());
        assert(need.erase(h)==1);
        count++;
    }
    cout<<"Certificados "<<count<<" celdas "<<cells<<" marcas "<<marks<<'\n';
    assert(need.empty() && count==133);
}

static void margins() {
    LL pairs=0,trips=0,larger=0,special=0;
    for(int b=1;b<=844;b++) for(int a=0;a<=b;a++) {
        int t=min(b/3,ceilq(a,3)), delta=b-a;
        assert(3*(b-3*((b+t)/4))<=6+delta);
        assert(b-6*((t+b%2)/2)<=4+delta);
        pairs++;
    }
    // Comprobar el reparto por convolución de todas las opciones de l,r.
    for(int x=0;x<=30;x++) for(int y=0;y<=x;y++) for(int z=0;z<=y;z++) {
        int bs[4]={x,y,z,0},X=0,O=0,Z=0;
        vector<int> old={0};
        for(int i=0;i<3;i++){
            int b=bs[i],t=min(b/3,ceilq(bs[i+1],3));
            X+=(t+b%2)/2;
            O+=t>0 && b%2;
            Z+=(b+t)/4;
            vector<int> dp(Z+1,-1);
            for(int l=0;l<=t;l++) for(int r=0;3*l+4*r<=b;r++)
            for(int j=0;j<(int)old.size();j++){
                int gain=(b-3*l-4*r)/2-b/2+2*(l+r);
                dp[l+r+j]=max(dp[l+r+j],old[j]+gain);
            }
            old=dp;
        }
        for(int n=0;n<=Z;n++){
            assert(old[n]==min({n,X,(n+O)/2}));
            trips++;
        }
    }
    for(int z=2;z<=6;z++) for(int G=40;G<=844;G++)
    for(int m=1;m+z<=G;m++){
        if((G-m-z)%2||(z==2&&m==1)) continue;
        int d=(G-m-z)/2, y=ceilq(30-z,2);
        if(d<y) continue;
        int U=max(m*z+z-1,ceilq(z*(m+z),2)),V=z*d+max(0,m+1-z)*y;
        int B=max({ceilq(U+V,3),V-m*z-c2(z),ceilq(V,2)});
        assert(B>=G+(z-2)/2);
        larger++;
    }
    for(int d=19;d<=420;d++)
    for(int e=0;e<=5;e++) for(int i=0;e+2*i<=5;i++)
    for(int j=i;2*j<=d-i-e;j++){
        if(i+j+e<14) continue;
        int bound=2*d+e-3;
        if(e+2*i<=4) bound=max(bound,4*d+2*e-2*(2*i+j+3*e)-9);
        if(bound%2==0) bound++;
        assert(bound>=2*d+3-2*i);
        special++;
    }
    cout<<"Márgenes "<<pairs<<" ganancias "<<trips<<" casos z pequeño "
        <<larger<<" excepcionales "<<special<<'\n';
}

int main(int argc,char**argv) {
    assert(argc>=2);
    margins();
    int stop=argc>2?stoi(argv[2]):38;
    Count total;
    cout<<"s particiones primeras pasan1 repartos pasan2 perfiles residuales certificados_con_repeticion\n";
    for(int s=2;s<=stop;s++){
        for(auto &row:lowB) fill_n(row,40,0);
        Cases cur{};
        cur.s=s;
        cur.enumerate(s,1,0,0,0);
        cur.cnt.print(s);
        total+=cur.cnt;
    }
    total.print(0);
    cout<<"Claves distintas "<<need.size()<<'\n'<<flush;
    if(stop==38) check(argv[1]);
}
