// Revisión de la cadena de bolsas. Codex, 19 de diciembre de 2026.
// Ningún humano revisó este texto. Control independiente de abajo hacia arriba.
// clang++ -std=c++17 -O3 rev_dos_caras.cpp -o revisar && ./revisar
#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
#include <array>
using namespace std;
using Bits=unsigned;
struct Fila{
    int n;
    array<int,7> valor;
    int ultimo;
};
bool cubre[128][128][7];
int n, todo;
vector<int> sistemas,pares,lineas;
using Dos=pair<int,int>;
vector<Dos> pedidos;
int total[8],malos[8],cambio[8],casos[8];
int cuenta(int s) {return __builtin_popcount(s);}
int punto(int s) {return __builtin_ctz(s);}
int bit(int i){return 1<<i;}
// ¿Se puede llegar desde la fila de i a la de j?
bool enlaza(const Fila& vieja,int i,const Fila& nueva) {
    for(int k=0;k+1<vieja.n;k++){
        bool sirve=false;
        for(int r=0;r<nueva.n;r++)
            if(cubre[vieja.valor[k]][nueva.valor[r]][i]) {sirve=true;break;}
        if(!sirve) return false;
    }
    return true;
}
struct Control {
    array<array<vector<Fila>,7>,128> lista;
    void generar(int s,int i){
        int pool=s^bit(i);
        vector<int> piezas;
        for(int l:lineas)if((l&s)==l&&(l&bit(i))){
            piezas.push_back(l^bit(i));
            pool^=piezas.back();
        }
        for(int a=pool;a;a&=a-1)piezas.push_back(a&-a);
        sort(piezas.begin(),piezas.end());
        do{
            Fila f{};
            f.ultimo=piezas.back();
            int y=0;
            for(int b:piezas)f.valor[f.n++]=(y|=b);
            assert(y==(s^bit(i)));
            lista[s][i].push_back(f);
        }while(next_permutation(piezas.begin(),piezas.end()));
    }
    // Se quita primero el último centro y se sigue hacia el par inicial.
    bool puede(int s,int inicio,int fin,const Fila* posterior=nullptr){
        if(s==inicio)return true;
        int opciones=posterior?s^inicio:fin;
        for(int r=opciones;r;r&=r-1){
            int i=punto(r);
            auto& filas=lista[s][i];
            if(filas.empty()) generar(s,i);
            for(const auto& f:filas){
                if(posterior?!enlaza(f,i,*posterior):!(f.ultimo&fin))continue;
                if(puede(s^bit(i),inicio,fin,&f))return true;
            }
        }
        return false;
    }
};
void explorar(int minimo){
    int k=lineas.size();
    casos[k]++;
    {
        Control c;
        for(auto [p,q]:pedidos){
            total[k]++;
            if(c.puede(todo,p,q))continue;
            cambio[k]++;
            if(!c.puede(todo,q,p))malos[k]++;
        }
    }
    if(k==6)return;
    for(int l=minimo;l<=todo;l++){
        if(cuenta(l)!=3)continue;
        bool ok=true;
        for(int h:lineas)if(cuenta(l&h)>=2){ok=false;break;}
        if(!ok)continue;
        lineas.push_back(l);
        explorar(l+1);
        lineas.pop_back();
    }
}
int main(){
    for(n=4;n<=7;n++){
        todo=bit(n)-1;
        for(int x=0;x<=todo;x++)for(int y=0;y<=todo;y++)for(int i=0;i<n;i++){
            bool vale=true;
            for(int j=0;j<n;j++)
                if(cuenta(x>>j)>cuenta(y>>j)||cuenta(y>>j)>cuenta((x|bit(i))>>j))vale=false;
            cubre[x][y][i]=vale;
        }
        pedidos.clear();
        for(int p=1;p<=todo;p++)for(int q=1;q<=todo;q++)
            if(cuenta(p)==2&&cuenta(q)==2&&!(p&q)&&punto(p)<punto(q))
                pedidos.emplace_back(p,q);
        int a=0,b=0,c=0,d=0;
        for(int k=0;k<=6;k++)casos[k]=total[k]=cambio[k]=malos[k]=0;
        explorar(1);
        cout<<"n ternas sistemas pruebas inversiones fallos\n";
        for(int k=0;k<=6;k++)if(casos[k]){
            cout<<n<<" "<<k<<" "<<casos[k]<<" "<<total[k]<<" "<<cambio[k]<<" "<<malos[k]<<"\n";
            a+=casos[k];b+=total[k];c+=cambio[k];d+=malos[k];
        }
        cout<<n<<" total "<<a<<" "<<b<<" "<<c<<" "<<d<<endl;
        assert(!d);
    }
    return 0;
}
