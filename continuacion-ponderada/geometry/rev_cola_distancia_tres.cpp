// Busca directamente las 120 permutaciones puntuales y sus dos paredes independientes.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Row=array<int,3>;
bool le[128][128];
int main(){
    for(int a=0;a<128;a++)for(int b=0;b<128;b++){
        le[a][b]=true;
        for(int k=0;k<7;k++)if(__builtin_popcount((unsigned)(a>>k))>__builtin_popcount((unsigned)(b>>k)))le[a][b]=false;
    }
    for(int l=0;l<=3;l++){
        int nfail=0;array<int,5> w={1,2,4,8,16};
        do{
            vector<int> V(1,32);V.insert(V.end(),w.begin(),w.begin()+l);V.push_back(0);
            V.insert(V.end(),w.begin()+l,w.begin()+3);V.push_back(64);V.insert(V.end(),w.begin()+3,w.end());
            vector<Row> family[2];
            for(int c=0;c<2;c++){
                vector<int> ordinary;int forced=0;
                for(int i=c;i<8;i+=2){
                    auto x=V[i],y=V[(i+1)%8];
                    if(!x||!y)forced=x|y;else ordinary.push_back(x|y);
                }
                sort(ordinary.begin(),ordinary.end());
                do{family[c].push_back({forced,forced|ordinary[0],forced|ordinary[0]|ordinary[1]});}
                while(next_permutation(ordinary.begin(),ordinary.end()));
            }
            bool success=false;array<int,5> o={1,2,4,8,16};
            do{
                int P[6]{};for(int i=0;i<5;i++)P[i+1]=P[i]|o[i];
                int possible[2]{};
                for(int c=0;c<2;c++)for(const auto& row:family[c])for(int g=0;g<2;g++){
                    bool valid=true;
                    for(int j=0;j<3;j++)valid&=le[P[2*j+1]][row[j]]&&le[row[j]][P[2*j]|(32<<g)];
                    if(valid)possible[c]|=1<<g;
                }
                if(((possible[0]&1)&&(possible[1]&2))||((possible[0]&2)&&(possible[1]&1))){success=true;break;}
            }while(next_permutation(o.begin(),o.end()));
            if(!success){nfail++;assert((l==1||l==2)&&min(w[3],w[4])>max({w[0],w[1],w[2]}));}
        }while(next_permutation(w.begin(),w.end()));
        cout<<"Lado izquierdo "<<l<<": fallas "<<nfail<<" sobre 120.\n";
    }
}
