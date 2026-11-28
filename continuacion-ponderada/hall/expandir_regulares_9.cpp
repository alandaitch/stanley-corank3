// Reconstruye los certificados explícitos desde sus índices permutacionales.
#define main buscar_regulares
#include "nueve_tres_regular.cpp"
#undef main
#include <iostream>
#include <sstream>
#include <string>
const int fact[10]={1,1,2,6,24,120,720,5040,40320,362880};
V desplegar(V dom,int k){
    V out;sort(dom.begin(),dom.end());
    while(!dom.empty()){
        int d=fact[dom.size()-1],i=k/d;k%=d;assert(i<(int)dom.size());
        out.push_back(dom[i]);dom.erase(dom.begin()+i);
    }return out;
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    for(int a=0;a<512;a++)for(int b=0;b<512;b++){
        bool ok=true;for(int i=0;i<9;i++)if(pc(a>>i)>pc(b>>i))ok=false;
        mayores[a][b]=ok;
    }
    int id=0;for(int t=0;t<512;t++)if(pc(t)<=4)for(int a=t;;a=(a-1)&t){
        idxact[t][a]=id;
        for(int z=511^t;;z=(z-1)&(511^t)){act[id].set(a|z);if(!z)break;}
        id++;if(!a)break;
    }
    string line;long long count=0,piles=0;
    while(getline(cin,line)){
        istringstream cinline(line);string sep;V ls(9);for(int &g:ls)cinline>>g;cinline>>sep;assert(sep==":");
        int m=0;maskp.fill(0);
        for(int x=0;x<9;x++)for(int y=x+1;y<9;y++){
            int pair=(1<<x)|(1<<y);if(none_of(ls.begin(),ls.end(),[&](int l){return (pair&l)==pair;})){
                assert(m<9);ar[m]={x,y};maskp[x]|=1<<m;maskp[y]|=1<<m;m++;
            }
        }
        assert(m==9);Bits falta;falta.set();uint64_t code;
        while(cinline>>code){
            V dc(9);iota(dc.begin(),dc.end(),0);V cs=desplegar(dc,code%fact[9]);code/=fact[9];int S=0;
            vector<Paso> camino;
            for(int q:cs){
                int libres=S;V gr;
                for(int l:ls)if((l>>q&1)&&(l&S)){gr.push_back(l&S);libres^=l&S;}
                while(libres){int bit=libres&-libres;gr.push_back(bit);libres^=bit;}
                int r=fact[gr.size()];V word=desplegar(gr,code%r);code/=r;int z=0;
                for(int &g:word){z|=g;g=z;}camino.push_back({q,word});S|=1<<q;
            }
            assert(!code);Bits cubre=cobertura(camino,falta);assert(cubre.any());falta&=~cubre;
            printf("cert");for(int l:ls)printf(" %d",l);printf(" :");
            for(int j=0;j<8;j++){unsigned long long z=0;for(int i=0;i<64;i++)if(cubre[j*64+i])z|=1ULL<<i;printf(" %016llx",z);}
            for(auto &p:camino){printf(" / %d",p.q);for(int v:p.pref)printf(" %d",v);}puts("");piles++;
        }
        assert(falta.none());count++;
    }
    fprintf(stderr,"Sistemas %lld pilas %lld\n",count,piles);
}
