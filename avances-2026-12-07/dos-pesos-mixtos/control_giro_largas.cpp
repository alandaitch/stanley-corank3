// Inserción final por espesores y prefijos. Codex, 19 de diciembre de 2026.
// Ningún humano revisó este archivo. Compilar con -O3 y C++17.
#include <iostream>
#include <algorithm>
#include <string>
#include <vector>
#include <sstream>
#include <array>
#include <cassert>
using namespace std;
int bit(int i){return 1<<i;}
int val(int a){return __builtin_ctz(a);}
int card(int a){return __builtin_popcount(a);}
int ult(int a){return 31-__builtin_clz(a);}
bool gale[256][256],serv[8][256][256];
void iniciar(int i=0,int j=0){
    for(int a=0;a<256;a++)for(int b=0;b<256;b++){
        bool con=true;
        gale[a][b]=true;
        for(int k=0;k<8;k++){
            int d=card(a>>k)-card(b>>k);
            if(d>0)gale[a][b]=false;
            if(d>card(i>>k)-card(j>>k))con=false;
        }
        // Además de la dominancia, si masa(i)<=masa(j) sirve A+j<=B+i por colas.
        if(con)gale[a][b]=true;
    }
    for(int g=0;g<8;g++)for(int a=0;a<256;a++)for(int b=0;b<256;b++)
        serv[g][a][b]=gale[a][b]&&gale[b][a|bit(g)];
}
struct Fila {
    int g,k=0,p[8];
    int unionF;
    bool sirve(int i,int a)const{
        for(int l=0;l<k;l++)if(serv[i][a][p[l]])return true;
        return false;
    }
};
struct Busqueda{
    int n,completo;
    int pareja[9][9]={};
    Fila filas[10];
    long long vida;
    bool giro;
    vector<int> uniones;
    void add(int l){
        for(int i=l;i;i&=i-1)for(int j=l;j;j&=j-1)if(i!=j){
            int& b=pareja[val(i)][val(j)];
            assert(!b);
            b=l;
        }
    }
    bool resolver(int tam,bool rot,long long tope=-1){
        n=tam;completo=bit(n-1)-1;
        vida=tope;giro=rot;
        if(!rot)return paso(completo|bit(n-1),completo);
        uniones.clear();
        uniones.push_back(0);
        for(int r=completo;r;){
            int d=pieza(n-1,val(r),r);
            r^=d;
            int k=uniones.size();
            for(int j=0;j<k;j++)uniones.push_back(uniones[j]|d);
        }
        sort(uniones.begin(),uniones.end(),[](int a,int b){
            return card(a)>card(b)||(card(a)==card(b)&&a>b);
        });
        return paso(completo,completo);
    }
    int pieza(int i,int j,int rest) const{return bit(j)|(pareja[i][j]&rest);}
    bool armar(int nuevo,int rest,Fila& fila,Fila* siguiente,int techo){
        if(vida==0)return false;
        if(vida>0)--vida;
        for(int u=rest;u;u^=bit(ult(u))){
            int j=ult(u);
            int b=pieza(fila.g,j,rest);
            if(j!=ult(b))continue;
            int pref=rest^b;
            if(!pref){
                fila.unionF=techo;
                if(paso(nuevo,techo))return true;
            }else if(!siguiente||siguiente->sirve(fila.g,pref)){
                // El primer bloque retirado es el último de la palabra.
                if(giro&&fila.k==0){
                    int mejores[256],k=0;
                    for(int r:uniones){
                        if((r&techo)!=r||!gale[pref][r]||!gale[r][nuevo])continue;
                        bool contenido=false;
                        for(int a=0;a<k;a++)if(!(r&~mejores[a])){contenido=true;break;}
                        // Para las filas restantes solo importa la cota por inclusión.
                        if(contenido)continue;
                        mejores[k++]=r;
                        fila.p[fila.k++]=pref;
                        if(armar(nuevo,pref,fila,siguiente,r))return true;
                        fila.k--;
                    }
                }else{
                    fila.p[fila.k++]=pref;
                    if(armar(nuevo,pref,fila,siguiente,techo))return true;
                    fila.k--;
                }
            }
        }
        return false;
    }
    bool paso(int s,int techo){
        if(card(s)<=2)return true;
        int l=card(s);
        Fila& f=filas[l];
        bool primera=l==n-int(giro);
        Fila* siguiente=primera?nullptr:&filas[l+1];
        for(int v=l==n?bit(n-1):s;v;v^=bit(ult(v))){
            int i=ult(v);
            int t=s^bit(i);
            f.g=i;f.k=0;
            if(armar(t,t,f,siguiente,techo))return true;
        }
        return false;
    }
};

long long resultados[10][4];
vector<int> opciones,lista;
void imprimir(int letras){
    for(;letras;letras&=letras-1)cout<<val(letras);
}
void mostrar(Busqueda& q,int n){
    cout<<(q.giro?" giro":" directo");
    for(int l=n-int(q.giro);l>=3;l--){
        Fila& f=q.filas[l];
        cout<<" "<<f.g<<":";
        for(int j=f.k-1;j>=0;j--){
            imprimir(f.p[j]);
            if(j)cout<<".";
        }
        if(q.giro&&f.k){cout<<"/";imprimir(f.unionF);}
    }
    cout<<endl;
}
bool condicion(Busqueda& q,int n,int i,int j){
    iniciar(i,j);
    if(!(q.resolver(n,false)||q.resolver(n,true)))return false;
    imprimir(i);cout<<"<=";imprimir(j);
    mostrar(q,n);
    return true;
}
int caso(Busqueda& q,int n){
    // El orden de los dos métodos solo distribuye la carga. No se descarta
    // ningún caso pendiente por un límite de búsqueda.
    if(q.resolver(n,false,500))return 0;
    if(q.resolver(n,true,5000))return 1;
    if(q.resolver(n,false))return 0;
    if(q.resolver(n,true))return 1;
    cout<<"partición "<<n;
    for(int a:lista){cout<<" ";imprimir(a);}
    cout<<endl;
    if(n!=9||!condicion(q,n,8,3)||!condicion(q,n,3,8))return 3;
    iniciar();
    return 2;
}
void recorrer(Busqueda& q,int n,int ini){
    if(!lista.empty()){
        int h=caso(q,n);
        if(h==3){cerr<<"Sin solución"<<endl;exit(1);}
        resultados[n][h]++;
    }
    for(int k=ini;k<(int)opciones.size();k++){
        int l=opciones[k];
        // Las rectas de más de tres puntos van primero. Si no las hay,
        // el caso ya está en GIRO_NUEVE.
        if(lista.empty()&&card(l)==3)break;
        bool libre=true;
        for(int otra:lista)if(card(l&otra)>1){libre=false;break;}
        if(!libre)continue;
        q.add(l);lista.push_back(l);
        recorrer(q,n,k+1);
        lista.pop_back();
        for(int i=l;i;i&=i-1)for(int j=l;j;j&=j-1)
            q.pareja[val(i)][val(j)]=0;
    }
}
int main(){
    iniciar();
    cout<<"Codex, 19 de diciembre de 2026. Ningún humano revisó este archivo.\n";
    for(int n=5;n<=9;n++){
        Busqueda q{};
        opciones.clear();
        for(int k=n-1;k>=3;k--)for(int d=1;d<bit(n);d++)
            if(card(d)==k)opciones.push_back(d);
        recorrer(q,n,0);
        auto t=resultados[n];
        cout<<n<<" puntos, total "<<t[0]+t[1]+t[2]<<", directos elegidos "<<t[0]
            <<", giros elegidos "<<t[1]<<", particiones "<<t[2]<<endl;
    }
}
