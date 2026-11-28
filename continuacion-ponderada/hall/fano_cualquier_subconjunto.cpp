#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

// Cada orden produce quince cajas. Se calculan todos sus volúmenes por inclusión-exclusión.
// Después se comprueba el numerador completo en los candidatos del volumen requerido.
using Triple=std::array<int,3>;
using Pesos=std::array<int,7>;
constexpr int N=15,ALL=(1<<N);
const std::array<Triple,7> lineas={{{0,1,3},{1,2,4},{2,3,5},{3,4,6},{4,5,0},{5,6,1},{6,0,2}}};

std::vector<int> objetivo_numerador(const Pesos& w) {
    int n=std::accumulate(w.begin(),w.end(),0);
    std::vector<int> q(n+1);q[0]=1;
    for(auto l:lineas)q[n-w[l[0]]-w[l[1]]-w[l[2]]]--;
    for(int a:w)q[n-a]+=2;
    q[n]-=8;
    return q;
}

int volumen_objetivo(const std::vector<int>& q) {
    // H(1) es el coeficiente de (1-y)^3 en q(y).
    int result=0;
    for(int j=3;j<(int)q.size();j++)result-=q[j]*j*(j-1)*(j-2)/6;
    return result;
}

int main(int argc,char** argv) {
    Pesos w={1,2,4,8,16,32,64};
    if(argc==8)for(int i=0;i<7;i++)w[i]=std::stoi(argv[i+1]);
    auto goal=objetivo_numerador(w);int volume=volumen_objetivo(goal);
    std::sort(w.begin(),w.end());
    int n=goal.size()-1;
    std::vector<Triple> inf(ALL);
    std::vector<int> vol(ALL),sign(ALL);
    std::vector<int> masks;
    for(int i=1;i<ALL;i++){
        sign[i]=__builtin_popcount(i)%2?1:-1;
        if(__builtin_popcount(i)==8)masks.push_back(i);
    }
    std::int64_t orders=0,subsets=0,volmatches=0,matches=0;
    do{
        Pesos rev=w;std::reverse(rev.begin(),rev.end());
        if(w>rev)continue;
        orders++;
        std::array<int,7> p;std::partial_sum(w.begin(),w.end(),p.begin());
        std::array<Triple,N> boxes;int t=0;
        for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)
            boxes[t++]={p[i],p[j]-p[i],n-p[j]};
        inf[0]={n,n,n};vol[0]=0;
        for(int s=1;s<ALL;s++){
            int b=__builtin_ctz(s);auto prev=inf[s&(s-1)];
            auto& I=inf[s];
            for(int k=0;k<3;k++)I[k]=std::min(prev[k],boxes[b][k]);
            vol[s]=sign[s]*I[0]*I[1]*I[2];
        }
        for(int b=0;b<N;b++){
            int h=1<<b;
            for(int a=0;a<ALL;a+=2*h)
                for(int j=0;j<h;j++)vol[a+h+j]+=vol[a+j];
        }
        for(int mask:masks){
            subsets++;
            if(vol[mask]!=volume)continue;
            volmatches++;
            std::vector<int> q(n+1);
            for(int s=mask;s;s=(s-1)&mask){
                auto a=inf[s];int d=sign[s];
                q[0]+=d;
                q[a[0]]-=d;q[a[1]]-=d;q[a[2]]-=d;
                q[a[0]+a[1]]+=d;q[a[0]+a[2]]+=d;q[a[1]+a[2]]+=d;
                q[a[0]+a[1]+a[2]]-=d;
            }
            if(q==goal){
                if(!matches){
                    std::cout<<"primer orden";for(auto a:w)std::cout<<" "<<a;
                    std::cout<<" máscara "<<mask<<"\n";
                }
                matches++;
            }
        }
    }while(std::next_permutation(w.begin(),w.end()));
    std::cout<<"peso total "<<n<<" volumen "<<volume<<" órdenes salvo reflexión "<<orders
             <<" subconjuntos "<<subsets<<" volumen correcto "<<volmatches
             <<" h correcto "<<matches<<"\n";
}
