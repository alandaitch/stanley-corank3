// Recorrido independiente, C++17.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;

constexpr int cap=72, impossible=-100000;
int choose2(int n){return n*(n-1)/2;}
int pos(int n){return max(0,n);}
using counts=array<int,8>;

struct Units {
    map<int,vector<counts>> groups;
    Units(int u) {
        // Número de rectas con 3..7 unitarios. Las parejas restantes
        // determinan directamente la multiplicidad del tipo 2.
        for(int a=0;a<=9;++a) for(int b=0;b<=4;++b)
        for(int c=0;c<=1;++c) for(int d=0;d<=1;++d) for(int e=0;e<=1;++e){
            counts q={0,0,choose2(u)-3*a-6*b-10*c-15*d-21*e,a,b,c,d,e};
            if(q[2]<0)continue;
            int big=0,prev=0,num=0,R=0;
            for(int i=2;i<=7;++i){
                if(q[i]){prev=q[i]>1?i:big; big=i;}
                num+=q[i];
                R+=(i/2)*q[i];
            }
            if(big>=u || prev+big>u+1 || num<u)continue;
            groups[R].push_back(q);
        }
    }
};

struct Cuts {
    // Listas descendentes por paridad y sumas de prefijos.
    int n=0, c[cap]={}, sum[cap+1]={};
    void add(int k){c[n]=k;sum[n+1]=sum[n]+k;++n;}
    int first(int higher)const {
        int j=0;
        while(j<n && c[j]>higher)++j;
        return j;
    }
    int top(int start,int many)const {
        return sum[min(n,start+many)]-sum[start];
    }
    // Suma de los mayores m elementos desde start que quedan
    // después de borrar un intervalo [p,p+k).
    int omit(int start,int many,int p,int k)const {
        if(p>=start+many)return top(start,many);
        return sum[p]-sum[start]+top(p+k,many-(p-start));
    }
};

struct Study {
    int u,d,W,pairs;
    const Units& units;
    Cuts blocks[2];
    vector<int> seq;
    uint64_t total=0, byR=0, positive=0, residual=0;
    Study(int u,int d,const Units& units):u(u),d(d),W(u+2*d-4),pairs(choose2(u)),units(units){}
    int maxmass(int i)const {return W+u-12-i;}
    int score(int parity,const counts& q,const int* offset)const{
        const auto& list=blocks[parity];
        const int m=q[2+parity],lo=offset[2+parity];
        int h=parity?(q[7]?7:q[5]?5:0):(q[6]?6:0);
        int k=q[4]*(1-parity);
        // Si hay una recta especial de 5, 6 o 7 unitarios, todas
        // las demás de esa paridad exceden a lo sumo 3 unitarios.
        if(h){
            assert(!k);
            int j=offset[h];
            if(j==list.n || list.c[j]<h-4)return impossible;
            int best=(h/2)*list.c[j]+list.omit(lo,m,j,1);
            return best-parity*pos(m-list.n+lo+1);
        }
        if(k){
            int p=offset[4];
            k=min(k,list.n-p);
            return 2*list.top(p,k)+list.omit(lo,m,p,k);
        }
        return list.top(lo,m)-parity*pos(m-list.n+lo);
    }

    struct Shape {
        int W,T,B,L,E,F0,t,l,sigma,q,A,ones,nu;
        const vector<int>& seq;
        int D,g,F;
        bool blocks() const {
            if(D<=q)return A>=sigma || F>=W+T-2;
            int p=(D-q+2)/3;
            if(nu>=p && F>=W+T-2)return true;
            int b=q+3*p-D;
            if(16*p+b>q || F<F0+2*b)return false;
            int available=0;
            for(int a=6;a+2<=T;a+=6)
                available+=pos(max(B,T-1-a)-2)/6;
            return available>=p;
        }
        bool lower() const {
            if(D>=q || A>=sigma)return false;
            for(auto dims:array<array<int,3>,4>{{{6,12,1},{8,8,1},{8,14,3},{8,20,5}}}){
                int x=dims[0],y=dims[1],p=dims[2];
                int b=q-D-3*p;
                if(b<0 || 8*p>g || F<F0+2*b || b+x*y/4+(x+y)/2>q)continue;
                if((T>=x+2 && B>=y+2) || T>x+y)return true;
            }
            return false;
        }
        bool triangles() const {
            if(D<=q || W%2==0 || t<=l+1 || A<sigma || (A-sigma)%4)return false;
            int k=(A-sigma)/4,s=(t-l-1)/2;
            for(int count=(D-q+3)/4;count<=3;++count){
                int b=4*count-D+q;
                for(int i=0;i<=count;++i) {
                    int z=5*count+i;
                    if(z>s || z+1>ones-s)continue;
                    int extra=k-2*count+i;
                    if(0<=extra && extra<=s-z && b+10*count+5*i<=q)return true;
                }
            }
            return false;
        }
        // Reconstruir exactamente el tablero del orden de la nota.
        vector<int> heights()const {
            vector<int> even,odd,order;
            for(auto it=seq.rbegin();it!=seq.rend();++it)
                (*it%2?odd:even).push_back(*it);
            if(B%2)order=even;
            if(W%2){
                odd.insert(odd.begin(),l,0);
                int half=odd.size()/2;
                for(int i=0;i<=half;++i){
                    order.push_back(odd[i+half]);
                    if(i<half)order.push_back(odd[i]);
                }
            }else{
                int pairs=min(l,t);
                order.insert(order.end(),l-pairs,0);
                for(int i=0;i<t;++i){
                    if(i>=t-pairs)order.push_back(0);
                    order.push_back(odd[i]);
                }
            }
            if(!(B%2))order.insert(order.end(),even.begin(),even.end());
            vector<int> Y;
            for(int m:order)Y.insert(Y.end(),max(1,m),W-int(Y.size())-m);
            assert(int(Y.size())==W && order.back()==B);
            Y.push_back(0);
            return Y;
        }
        bool colors()const {
            int p=max(0,(D-q+2)/3);
            if(p>nu)return false;
            auto Y=heights();
            int w=T/2;
            vector<int> target(w),base(w,0);
            for(int x=0;x<w;x++)target[x]=Y[2*x+1]/2;
            int old=0;
            if(p){
                // p zonas conservan sus dos bordes de protección de NU.
                for(int x=0;x<=3*p;++x) {
                    base[x]=4-int(x>=3*p-1)-int(x>=3*p);
                    old+=base[x];
                    assert(base[x]<=target[x]);
                }
            }
            assert(old<=D-3*p);
            for(int how=0;how<4;how++){
                auto taken=base;
                for(int m=old; m<D-3*p; ++m){
                    pair<int,int> best{3*W,-1};
                    for(int x=0;x<w;++x){
                        int y=taken[x];
                        if(y==target[x] || (x>0 && taken[x-1]==y))continue;
                        int value=how==0?x+y:how==1?x:how==2?y:-max(x,y);
                        best=min(best,make_pair(value,x));
                    }
                    assert(best.second>=0);
                    ++taken[best.second];
                }
                int marks[3]={},size=0;
                // C es un filtro. Las dos sucesoras, cuando están en E,
                // también están en C. Cada sucesora ausente exige añadir
                // una marca para el color que le hubiera correspondido.
                for(int x=0;x<T;x++){
                    int start=(x/2<w?2*taken[x/2]:0);
                    for(int y=start;y<Y[x];y++){
                        ++size;
                        int r=(x+2*y)%3;
                        ++marks[r];
                        if(y>=Y[x+1])++marks[(r+1)%3];
                        if(y+1==Y[x])++marks[(r+2)%3];
                    }
                }
                assert(size==E-4*(D-3*p));
                if(3*min({marks[0],marks[1],marks[2]})-size<=F)return true;
            }
            return false;
        }
        vector<int> result()const {
            auto Y=heights();
            vector<int> h(W+2);
            for(int x=0;x<W;++x)
                for(int y=0;y<Y[x];++y)++h[x+y];
            for(int i=1;i<W;++i) h[i]+=h[i-1];
            assert(h[W-1]==E);
            h[W]=E-D;
            h[W+1]=h[W]-2*D-g;
            assert(3*h[W+1]-h[W]==F);
            return h;
        }
    };
    uint64_t after1=0,after2=0,after3=0,after4=0;
    set<vector<int>> final;
    void visit(int l,int area){
        ++total;
        const int t=blocks[1].n, O=blocks[1].sum[t], B=seq[0], T=W-B;
        const int e=(t+l)/2, V=min(l,e)+O-blocks[1].sum[t-pos(e-l)];
        const int L=(W%2)?blocks[0].sum[blocks[0].n]+2*V+e+l-4*min(l,e):O+(3*l-t)/2;
        int offset[8]={};
        for(int i=2;i<=7;++i)offset[i]=blocks[i%2].first(maxmass(i));
        for(const auto& group:units.groups){
            int R=group.first,best=impossible/2;
            for(const auto& type:group.second)
                best=max(best,score(0,type,offset)+score(1,type,offset));
            if(best==impossible/2)continue;
            ++byR;
            int A=t-l+2*R-u;
            int low=l+pos(u*d-(O+3*t)/2+pairs-3*R-best);
            int top=min(l+u*d+pairs/3,(2*area-A-8)/4);
            if((2*area-A)%4)continue;
            low+=((2*area-A)/4-low)&1;
            if(low>top)continue;
            positive+=(top-low)/2+1;
            // Primera eliminación analítica por AS y NU.
            int high=top;
            if(A>=abs(t-l-W%2)) high=min(high,(2*L-8-A)/4);
            else high=min(high,max((2*L-8-A)/4,W+T-3-A));
            if(low>high)continue;
            residual+=(high-low)/2+1;
            int sigma=abs(t-l-W%2),F0=(2*L+3*sigma)/4,q=(area-L)/4;
            int P=(T>=17)?2:((T>=11 || (T>=8&&B>=8))?1:0);
            int ones=count(seq.begin(),seq.end(),1);
            for(int g=low;g<=high;g+=2){
                int D=(2*area-A-4*g)/8;
                Shape test{W,T,B,L,area,F0,t,l,sigma,q,A,ones,P,seq,D,g,A+g};
                if(test.blocks())continue;
                ++after1;
                if(test.lower())continue;
                ++after2;
                if(test.triangles())continue;
                ++after3;
                if(test.colors())continue;
                ++after4;
                final.insert(test.result());
            }
        }
    }
    void enumerate(int left,int maxcut,int area){
        if(!seq.empty())visit(left,area);
        for(int k=1;k<=min(left,maxcut);++k) {
            if(k+max(6,12-u+k%2)>W)continue;
            seq.push_back(k); blocks[k%2].add(k);
            enumerate(left-k,k,area-choose2(k+1));
            --blocks[k%2].n; seq.pop_back();
        }
    }
    void run(){
        enumerate(W,W,choose2(W+1));
        printf("%d %d %llu %llu %llu %llu %llu %llu %llu %llu %zu\n",u,d,total,byR,positive,residual,after1,after2,after3,after4,final.size());
        fflush(stdout);
        for(const auto& h:final){
            printf("H");
            for(auto x:h)printf(" %d",x);
            printf("\n");
        }
    }
};

int main(int argc,char**argv){
    int upper=argc>1?atoi(argv[1]):31;
    for(int u=5;u<=8;++u){
        Units units(u);
        for(int d=3;d<=upper;++d)Study(u,d,units).run();
    }
}
