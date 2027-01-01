// Revisión de CARAS_FANO.md. Codex, 19 de diciembre de 2026.
// Ningún humano revisó este texto. Usa la rutina de filas del revisor.
// clang++ -std=c++17 -O3 rev_caras_fano.cpp -o revisar_fano && ./revisar_fano
#define main control_general
#include "rev_dos_caras.cpp"
#undef main
#include <bitset>
using Lista = bitset<120>;
bool gale[128][128];
Lista vale[128][128][128];
int fano[4];
struct Revisor:Control{
    // El último centro no se limita. Se recorre en sentido inverso.
    bool metodo1(int ini,int segundo){
        for(int r=todo^ini;r;r&=r-1){
            int i=punto(r);
            if(lista[todo][i].empty())generar(todo,i);
            for(auto& f:lista[todo][i]){
                Lista l;l.set();
                for(int j=0;j+1<f.n;j++){
                    int a=f.valor[j];
                    l&=vale[segundo][a][a|bit(i)];
                }
                if(l.any()&&puede(todo^bit(i),ini,0,&f))return true;
            }
        }
        return false;
    }
    bool libre(int s,int iz,int de,Lista l,Lista r,const Fila* sig=nullptr){
        if(cuenta(s)==2)return true;
        for(int a=s;a;a&=a-1){
            int i=punto(a);
            if(lista[s][i].empty())generar(s,i);
            int prev=s^bit(i);
            for(auto& f:lista[s][i]){
                if(sig&&!enlaza(f,i,*sig))continue;
                Lista L=l,R=r;
                if(f.n>=2){
                    L&=vale[iz][f.valor[f.n-2]][prev];
                    R&=vale[de][prev^f.valor[0]][prev];
                }
                if(L.any()&&R.any()&&libre(prev,iz,de,L,R,&f))return true;
            }
        }
        return false;
    }
};
void todos(int desde){
    if(lineas.size()==7){
        Revisor ctrl;
        fano[0]++;
        Lista unos;unos.set();
        for(auto [p,q]:pedidos){
            if(ctrl.metodo1(p,q))fano[1]++;
            else if(ctrl.metodo1(q,p))fano[2]++;
            else {bool logrado=ctrl.libre(todo,p,q,unos,unos);assert(logrado);fano[3]++;}
        }
        return;
    }
    for(int t=desde;t<=todo;t++)if(cuenta(t)==3){
        bool ok=true;
        for(int a:lineas)if(cuenta(t&a)>1)ok=false;
        if(ok){
            lineas.push_back(t);
            todos(t+1);
            lineas.pop_back();
        }
    }
}
int main(){
    n=7;todo=127;
    for(int i=0;i<128;i++)for(int j=0;j<128;j++){
        bool b=true;
        for(int k=0;k<n;k++)if(cuenta(i>>k)>cuenta(j>>k))b=false;
        gale[i][j]=b;
    }
    for(int i=0;i<128;i++)for(int j=0;j<128;j++)for(int k=0;k<n;k++)
        cubre[i][j][k]=gale[i][j]&&gale[j][i|bit(k)];
    for(int p=0;p<=todo;p++)if(cuenta(p)==2){
        for(int q=0;q<=todo;q++)if(cuenta(q)==2&&!(p&q)&&punto(p)<punto(q))
            pedidos.emplace_back(p,q);
        vector<int> v;
        for(int i=0;i<n;i++)if(!(p&bit(i)))v.push_back(i);
        int pos=0;
        do{
            int u=0;
            for(int j:v){
                u|=bit(j);
                for(int a=1;a<=todo;a++)if(gale[a][u])
                    for(int b=1;b<=todo;b++)if(gale[u][b])
                        vale[p][a][b].set(pos);
            }
            pos++;
        }while(next_permutation(v.begin(),v.end()));
        assert(pos==120);
    }
    todos(1);
    cout<<"sistemas metodo_1a metodo_1b metodo_2\n";
    for(int j=0;j<4;j++)cout<<(j?" ":"")<<fano[j];
    cout<<endl;
    assert(fano[0]==30&&fano[1]+fano[2]+fano[3]==3150);
}
