// Tres dobles, mayor secundaria de masa seis. Clasifica las líneas por composición real.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <vector>
using namespace std;
using Hist=array<int,4>;
using Key=array<int,8>;
int c2(int x){return x*(x-1)/2;}

// Determina el resultado D'' directamente con un multiset ordenado de filas.
bool finance(int k,int K,const Hist& H) {
    vector<int> R(4),free;
    for(int x=1;x<k;x++)free.push_back(x);
    for(int x=0;x<K;x++)free.push_back(k);
    for(int j=0;j<4;j++)for(int d=j;d<4;d++)R[j]+=(d-j+1)*H[d];
    while(!R.empty()) {
        if(!R.back()){R.pop_back();continue;}
        const int p=R.size(),n=free.size();
        if(n<=p)return false;
        int q=0,base=free[n-p-1];
        vector<int> payment(R);
        for(int j=0;j<p;j++){
            int ask=min(k,base+p-1-j);
            if(R[j]<ask)break;
            payment[j]=ask;q++;
        }
        for(int j=0;j<p;j++){
            if(!payment[j] || free[n-2-j]<payment[j])return false;
            if(j && payment[j]>=payment[j-1] && !(payment[j]==k && payment[j-1]==k))return false;
        }
        if(q)free.resize(n-1-q);
        for(int j=q;j<p;j++){
            for(int t=0;t<=int(j==0);t++){
                auto cell=lower_bound(free.begin(),free.end(),payment[j]);
                if(cell==free.end())return false;
                free.erase(cell);
            }
        }
        R.resize(q);
        for(int j=0;j<q;j++)R[j]-=payment[j];
    }
    return true;
}

map<int,vector<Hist>> pure(int e,int H) {
    map<int,vector<Hist>> options;
    for(int L6=0;L6<=e;L6++)for(int L5=0;L5+L6<=e;L5++)
    for(int L4=0;L4+L5+L6<=e;L4++)for(int L3=0;L3+L4+L5+L6<=e;L3++){
        int L2=e-L3-L4-L5-L6;
        if((L6?6:L5?5:L4?4:L3?3:2)!=H)continue;
        options[L2+3*L3+6*L4+10*L5+15*L6].push_back({L3,L4,L5,L6});
    }
    return options;
}

bool simple(int N,int e,int H,int a,int G,const Hist& h) {
    int total=2*e, fromPure=0;
    for(int i=0;i<4;i++)total+=(i+1)*h[i];
    if(total-e<(N-G)*(G-3+a))return false;
    int minHit=max(0,G>=1? (N-G-3*(3-a)+H-2)/(H-1):0);
    if(G*minHit>e)return false;
    for(int joint=0;joint<=1;joint++){
        if(G+H-joint>N)continue;
        int lhs=(G-joint)*(H-joint)-(3-a)*min(G-joint,H-joint);
        if(lhs+1>e)continue;
        vector<int> degrees;
        for(int v=0;v<N;v++){
            bool insideA=v<G,insideH=joint && v==0;
            if(v>=G && v<G+H-joint)insideH=true;
            int markedConnections=insideA?(N-1-(G-1)-3*(3-a)):(N-1-9);
            if(insideH)markedConnections-=H-1;
            int pure=(insideH?1:0)+max(0,(markedConnections+H-2)/(H-1));
            if(!insideA)pure=max(pure,G+a-3);
            if(!insideH)pure=max(pure,H-3);
            degrees.push_back(pure);
        }
        int rest=total;
        for(int x:degrees)rest-=x;
        if(rest<0)continue;
        while(rest-->0)(*min_element(degrees.begin(),degrees.end()))++;
        int meet=0;
        for(int v:degrees)meet+=c2(v);
        if(meet<=c2(e))return true;
    }
    return false;
}

int main(int argc,char**argv) {
    assert(argc>=2);ifstream f(argv[1]);assert(f);
    set<Key> bad,checked;
    int accepted=0,clusters=0;
    string line;
    while(getline(f,line)){
        istringstream ss(line);char tag;int J,k,K,e,H;
        if(!(ss>>tag>>J>>k>>K>>e>>H)||tag!='r'||J!=4||K<=7||e<=1||H>6)continue;
        int N=k+K-6;auto table=pure(e,H);
        for(int a=1;a<=2;a++)for(int col=0;col<=1;col++){
            if(a==2 && col)continue;
            int main_units=K-2*a;
            if(main_units>N)continue;
            // Para cada recta entre dos dobles, elegir cuántas unidades contiene.
            int type2=col?0:3-(a==2);
            for(int twos=0;twos<=type2;twos++)for(int ones=0;ones+twos<=type2;ones++){
                int doublecovered=2*twos+ones;
                int total=3*N-a*main_units-2*doublecovered;
                if(total<0)continue;
                // Una línea con tres dobles es necesariamente la recta de masa seis.
                for(int A4=0;4*A4<=total;A4++)for(int A3=0;4*A4+3*A3<=total;A3++)
                for(int A2=0;4*A4+3*A3+2*A2<=total;A2++){
                    int A1=total-4*A4-3*A3-2*A2;
                    int missing=c2(N)-c2(main_units)-twos-6*A4-3*A3-A2;
                    auto pool=table.find(missing);
                    if(pool==table.end())continue;
                    for(auto state:pool->second){
                        if(argc>=3 && !simple(N,e,H,a,main_units,state))continue;
                        clusters++;
                        state[0]+=A1;
                        state[1]+=A2+type2-ones-twos;
                        state[2]+=A3+ones;state[3]+=A4+twos+col;
                        if(!state[3])continue;
                        Key key={k,K,e,col,state[0],state[1],state[2],state[3]};
                        if(!checked.insert(key).second)continue;
                        if(finance(k,K,state))accepted++;
                        else bad.insert(key);
                    }
                }
            }
        }
    }
    for(auto x:bad){cout<<"f 4";for(int z:x)cout<<" "<<z;cout<<"\n";}
    cerr<<"Configuraciones "<<clusters<<", histogramas distintos "<<checked.size()
        <<", cubiertos por D "<<accepted<<", pendientes "<<bad.size()<<"\n";
}
