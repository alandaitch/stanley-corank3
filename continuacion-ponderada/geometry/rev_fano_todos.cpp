#include <array>
#include <vector>
#include <numeric>
#include <iostream>
#include <algorithm>
using namespace std;
int main(){
    constexpr int N=15; constexpr int D=128;
    int ps[7]={1,2,4,8,16,32,64},cut[8],u[N],v[N],r=0,allowed[N]{};
    for(int i=1;i<=6;i++)for(int j=i+1;j<=6;j++){u[r]=i;v[r]=j;r++;}
    for(int a=0;a<N;a++)for(int b=0;b<N;b++)if(u[b]>=u[a]&&v[b]<=v[a])allowed[a]|=1<<b;
    vector<int> sel;
    for(int mask=0;mask<(1<<N);mask++)if(__builtin_popcount(mask)==8)sel.push_back(mask);
    array<int,D> goal{};goal[0]=1;goal[127]=-8;
    for(int a=0;a<7;a++){
        goal[127-(1<<a)]+=2;
        goal[127-(1<<a)-(1<<((a+1)%7))-(1<<((a+3)%7))]--;
    }
    long long vol=0;
    for(int i=0;i<D;i++)vol-=1LL*goal[i]*i*(i-1)*(i-2)/6;
    long long all=0,passed=0,yes=0;
    vector<unsigned char> maxy(1<<N);
    do{
        if(ps[0]>ps[6])continue;
        cut[0]=0;partial_sum(ps,ps+7,cut+1);
        int span[N],area[N];
        for(int a=0;a<N;a++){span[a]=cut[v[a]]-cut[u[a]];area[a]=ps[u[a]-1]*ps[v[a]];}
        for(int m=1;m<(1<<N);m++)maxy[m]=max<int>(span[__builtin_ctz(m)],maxy[m&(m-1)]);
        for(int mask:sel){
            all++;int total=0;
            for(int a=0;a<N;a++)total+=area[a]*maxy[mask&allowed[a]];
            if(total!=vol)continue;
            passed++;
            array<int,D> cf{};
            for(int a=0;a<N;a++){
                int h=maxy[mask&allowed[a]];
                if(!h)continue;
                for(int b=0;b<2;b++)for(int c=0;c<2;c++){
                    int dx=cut[u[a]-1+b],dz=127-cut[v[a]+1-c];
                    int sign=(b==c?1:-1);cf[dx+dz]+=sign;cf[dx+dz+h]-=sign;
                }
            }
            if(cf==goal)yes++;
        }
    }while(next_permutation(ps,ps+7));
    cout<<"subconjuntos "<<all<<" volumen_objetivo "<<vol<<" coincidencias_volumen "<<passed<<" h_exacto "<<yes<<endl;
    return yes!=0;
}
