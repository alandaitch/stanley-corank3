// Enumera los histogramas que satisfacen simultáneamente todas las proyecciones.
// Los límites para el conteo total y R1 se propagan desde cada grado ya fijado.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
using namespace std;
using I = long long;
using bits = unsigned __int128;
int topbit(bits s){
    assert(s);
    unsigned long long a=s>>64U,b=s;
    return a?127-__builtin_clzll(a):63-__builtin_clzll(b);
}
int bottom(bits s){
    assert(s);unsigned long long a=s,b=s>>64U;
    return a?__builtin_ctzll(a):64+__builtin_ctzll(b);
}
struct Range{
    int lo,hi;
    bool includes(int v)const{return lo<=v && v<=hi;}
    Range narrow(int a,int b)const{return {max(a,lo),min(b,hi)};}
    bool empty()const{return lo>hi;}
};
struct Domain{
    int J,k,K,e,col,stride;I histogramas=0,ensayos=0,fallos=0;
    array<array<Range,6>,20> limits;
    array<int,20> count{};
    bool witness(){
        array<int,20> R{};
        for(int u=J;u>=1;u--)R[u]=2*R[u+1]-R[u+2]+count[u+2];
        int n=k+K-1,h=J;
        assert(n<128);
        bits rows=(bits(1)<<n)-1;
        while(h){
            if(!R[h]){h--;continue;}
            bits left=rows;
            for(int j=0;j<h;j++){if(!left)return false;left^=bits(1)<<topbit(left);}
            if(!left)return false;
            const int base=min(k,topbit(left)+1);
            int q=0;
            while(q<h && min(k,base+h-q-1)<=R[q+1])q++;
            // Todos los regulares reciben la oferta. Para cada reserva se conserva
            // la menor capacidad suficiente. Se comprueban también los enlaces.
            int prev=k;bits audit=rows;audit^=bits(1)<<topbit(audit);
            int vals[20]{};
            for(int u=1;u<=h;u++){
                int v=(u<=q)?min(k,base+h-u):R[u];
                if(v<1 || v>min(k,topbit(audit)+1) || (u>1 && v>=prev && !(prev==k && v==k)))return false;
                vals[u]=v;prev=v;audit^=bits(1)<<topbit(audit);
            }
            if(q)for(int i=0;i<=q;i++)rows^=bits(1)<<topbit(rows);
            for(int i=q+1;i<=h;i++)for(int t=0;t<1+(i==1);t++){
                bits eligible=(~bits(0)<<(vals[i]-1))&rows;
                if(!eligible)return false;
                rows^=bits(1)<<bottom(eligible);
            }
            for(int u=1;u<=q;u++)R[u]-=vals[u];
            h=q;
        }
        return true;
    }
    void visit(int m,int area,int higher,int linear,Range total,Range moment){
        const auto& b=limits[m];if(!b[3].includes(area))return;
        total=total.narrow(b[1].lo+higher,b[1].hi+higher);
        moment=moment.narrow(b[2].lo+linear,b[2].hi+linear);
        const Range lowcnt=total.narrow(higher+(area+m*(m-1)/2-2)/(m*(m-1)/2-1),higher+area/2);
        const Range lowlin=moment.narrow(linear+(2*area+m)/(m+1),linear+area/2);
        if(lowcnt.empty() || lowlin.empty())return;
        const int cost=m*(m-1)/2-1;
        int highmoment=linear-(m-3)*higher;
        Range num=b[0].narrow((m==J+2),area/cost);
        num=num.narrow(b[4].lo-higher,b[4].hi-higher);
        num=num.narrow(b[5].lo-highmoment,b[5].hi-highmoment);
        if(m==3){
            if(area%2 || !num.includes(area/2))return;
            const int v=area/2;
            if(!lowcnt.includes(v+higher)||!lowlin.includes(v+linear))return;
            count[m]=v;
            if(histogramas++%stride==0){ensayos++;if(!witness())fallos++;}
            return;
        }
        for(int v=num.lo;v<=num.hi;v++){
            count[m]=v;
            visit(m-1,area-v*cost,higher+v,linear+v*(m-2),lowcnt,lowlin);
        }
    }
};
int main(int argc,char**argv){
    assert(argc==3);ifstream f(argv[1]);assert(f);
    string row;I total=0,tested=0,failed=0;int boxes=0;
    while(getline(f,row)){
        istringstream s(row);Domain d;if(!(s>>d.J>>d.k>>d.K>>d.e>>d.col))continue;
        for(int i=3;i<d.J+3;i++)for(auto &v:d.limits[i])s>>v.lo>>v.hi;
        assert(s);d.stride=stoi(argv[2]);assert(d.stride>0);
        d.visit(d.J+2,d.k*d.K+d.k*(d.k-1)/2-d.e+1-d.col,0,0,{0,1000000},{0,1000000});
        boxes++;total+=d.histogramas;tested+=d.ensayos;failed+=d.fallos;
        cout<<d.k<<" "<<d.e<<" histogramas "<<d.histogramas<<" ensayos "<<d.ensayos<<" fallos "<<d.fallos<<"\n"<<flush;
    }
    cout<<"cajas "<<boxes<<" histogramas "<<total<<" verificados "<<tested<<" fallos "<<failed<<"\n";
}
