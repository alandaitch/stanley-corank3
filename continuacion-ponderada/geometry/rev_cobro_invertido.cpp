// Reconstrucción cronológica con filas explícitas. Sólo la rutina comparada viene de raíz.
#define main app_main
#include "../raiz/cobro_desde_arriba.cpp"
#undef main
#include <random>
using namespace std;
bool adelante(vector<int> R){
    vector<int> filas;
    for(int altura=1;altura<k;altura++)filas.push_back(altura);
    filas.insert(filas.end(),K,k);
    while(R.size()>1){
        while(R.size()>1 && R.back()==0)R.pop_back();
        int h=R.size()-1;if(!h)break;
        if(int(filas.size())<h+1)return false;
        int base=filas[filas.size()-1-h],q=0,last=k;
        vector<int> vals(h+1);
        for(int u=1;u<=h;u++){
            int oferta=min(k,base+h-u);
            if(q==u-1 && R[u]>=oferta){q++;vals[u]=oferta;}else vals[u]=R[u];
            if(vals[u]<1 || (u>1 && vals[u]>=last && !(last==k && vals[u]==k)))return false;
            last=vals[u];
        }
        if(q)filas.resize(filas.size()-q-1);
        for(int u=q+1;u<=h;u++){
            for(int rep=0;rep<1+(u==1);rep++){
                auto it=lower_bound(filas.begin(),filas.end(),vals[u]);
                if(it==filas.end())return false;
                filas.erase(it);
            }
        }
        for(int u=1;u<=q;u++)R[u]-=vals[u];
        R.resize(q+1);
    }
    return true;
}
int main(){
    mt19937 rng(19770711);long long pass=0,fail=0,inm=0;
    for(int trial=0;trial<1500000;trial++){
        J=1+rng()%13;k=1+rng()%85;K=1+rng()%35;
        vector<int> R(J+1);
        for(int t=1;t<=J;t++){
            int amount=(rng()%(1+(trial%17))) * (rng()%3==0);
            for(int i=1;i<=t;i++)R[i]+=(1+t-i)*amount;
        }
        if(trial%20==0){R[1]+=rng()%50;inm++;}
        bool ok=adelante(R);
        State s;s.board=(Word(1)<<(k+K-1))-1;
        for(int u=J;u>0;u--)s.descend(u,R[u]);
        if(s.ok!=ok){
            cout<<"Contraejemplo "<<J<<" "<<k<<" "<<K<<" "<<ok<<" "<<s.ok<<" R";
            for(int x:R)cout<<" "<<x;cout<<endl;return 1;
        }
        if(ok)pass++;else fail++;
    }
    cout<<"chronologia con filas efectivas: positivos "<<pass<<" negativos "<<fail<<" perturbaciones "<<inm<<endl;
}
