// Verificación independiente para la clase (12,3). C++17.
#ifdef NDEBUG
#error Las comprobaciones deben estar activas
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <vector>
#include <set>
using namespace std;
using Bits=uint64_t;
using U=unsigned;
using L=long long;
constexpr U b(int i){return 1u<<i;}
int n(U x){return __builtin_popcount(x);}
U bajo(U x){return x&-x;}
int letra(U x){return __builtin_ctz(x);}
constexpr U T(int i){return b(i)-1;}
constexpr U grandes=b(6)|b(7)|b(8);
struct Orden{
    U f[11]={};
    int k=0;
    void agregar(U u){f[k++]=u;}
    void imprimir()const{
        for(int i=0;i<k;i++){
            if(n(f[i])==1)printf(" %d",letra(f[i]));
            else printf(" [%d %d]",letra(f[i]),letra(f[i]^bajo(f[i])));
        }
    }
};
bool menor(U x,U y){
    while(x&&y){
        if(bajo(x)>bajo(y))return false;
        x^=bajo(x);y^=bajo(y);
    }
    return x==y;
}
struct Cortes{
    U f[11]={};
    explicit Cortes(const Orden &a){
        U r=0;
        for(int i=0;i<a.k;i++){r|=a.f[i];f[n(r)]=r;}
    }
    bool sirve(U p,int m)const{
        int j=n(p);
        return p==0 || (f[j]&&menor(p,f[j])) || (f[j+1]&&menor(f[j+1],p|b(m)));
    }
    bool avanzar(U r,U s,int m)const{
        int i=n(r);
        if(f[i]&&!menor(f[i],r) && (n(s)>i+1 || !menor(s,f[i]|b(m))))return false;
        return n(s)==i+1 || !f[i+1] || menor(s,f[i+1]|b(m));
    }
};
// Antes de enumerar se comprueban todas las comparaciones de Gale
// posibles mediante cuentas por umbrales. El buscador compara por rango.
void comprobar(){
    L total=0;
    for(U x=0;x<1024;x++)for(U y=0;y<1024;y++)if(n(x)==n(y)){
        bool ok=true;
        for(int t=0;t<10;t++)if(n(x>>t)>n(y>>t))ok=false;
        assert(menor(x,y)==ok);total++;
    }
    printf("comparaciones=%lld\n",total);
}
// Comprobación directa por cuentas sobre umbrales.
bool literal(const Orden &a,const Orden &d,int m){
    U x=0;
    for(int i=0;i<a.k;i++){
        x|=a.f[i];
        U y=0;bool ok=false;
        for(int j=0;j<d.k;j++){
            y|=d.f[j];
            int l=n(y)-n(x);
            if(l<0||l>1)continue;
            bool vale=true;
            for(int t=0;t<=m;t++)
                if(l ? n(y>>t)>n((x|b(m))>>t) : n(x>>t)>n(y>>t))vale=false;
            if(vale){ok=true;break;}
        }
        if(!ok)return false;
    }
    return true;
}
// Comprueba (a) y (b) en ambos sentidos.
bool abierta(const Orden &c){
    for(int r=0;r<=1;r++){
        bool grande=false,maxima=false,antes=false;
        for(int j=0;j<c.k;j++){
            U u=c.f[r?c.k-1-j:j];
            if((u&grandes)&&maxima&&antes)return true;
            if((u&grandes))grande=true;
            if(u==b(9)){maxima=true;antes=grande;}
            if(maxima&&grande&&n(u)==2&&j+1<c.k)return true;
        }
    }
    return false;
}
constexpr int columnas=79; // 5040 órdenes
// Para cada P se marca el conjunto de órdenes C que lo sirven.
// Una disposición de nueve letras tiene al menos cuatro cortes propios.
struct Tabla{
    Bits admite[512][columnas];
    Orden lista[5040];
    int k;
    void limpiar(){k=0;for(auto &r:admite)fill(r,r+columnas,0);}
    void agregar(const Orden &a){
        Cortes s(a);
        for(U p=0;p<512;p++)if(s.sirve(p,9))admite[p][k/64]|=Bits(1)<<(k%64);
        lista[k++]=a;
    }
    int alguna(const Orden &a)const{
        const Bits *f[9];
        U p=0;
        for(int i=0;i<a.k-1;i++){p|=a.f[i];f[i]=admite[p];}
        for(int j=0;j<(k+63)/64;j++){
            Bits r=f[0][j]&f[1][j]&f[2][j]&f[3][j];
            for(int i=4;i<a.k-1&&r;i++)r&=f[i][j];
            if(r)return 64*j+__builtin_ctzll(r);
        }
        return -1;
    }
} buenas,malas;

struct Cuenta{
    L palabras=0,cerradas=0,llegan=0,excepciones=0,pruebas=0,alternas=0,atascos=0,afectadas=0;
    Cuenta desde(const Cuenta &a)const{
        return {palabras-a.palabras,cerradas-a.cerradas,llegan-a.llegan,excepciones-a.excepciones,
                pruebas-a.pruebas,alternas-a.alternas,atascos-a.atascos,afectadas-a.afectadas};
    }
    void mostrar()const{
        printf("palabras=%lld cerradas_orientadas=%lld llegan=%lld excepciones=%lld pruebas=%lld alternas=%lld atascos=%lld palabras_con_excepcion=%lld CPU=%.3f\n",
            palabras,cerradas,llegan,excepciones,pruebas,alternas,atascos,afectadas,double(clock())/CLOCKS_PER_SEC);fflush(stdout);
    }
} cuenta;
L buenasEnGrupos=0,refinadas=0,ambas=0,retomadas=0,quinto=0,cadenas=0,uniones=0;
Orden creciente;
void cadenaExplicita(){
    for(int i=0;i<8;i++)creciente.agregar(b(i));
    Orden d={{5,2,8,16,96,128,256},7};
    Orden c={{1,6,24,32,64,384,512},7};
    assert(literal(creciente,d,8)&&literal(d,c,9)&&abierta(c));
    swap(c.f[5],c.f[6]);
    assert(literal(d,c,9)&&abierta(c));
    Cortes s(creciente);
    for(U p=0;p<128;p++)assert(s.sirve(p,7));
    puts("cadena creciente y variante con 9 antes de [7,8] verificadas");
    Orden f={{1,2,32,8,64,16,4,128},8};
    Orden d1={{5,128,8,256,16,2,96},7};
    Orden c1={{24,512,1,6,32,64,384},7};
    assert(literal(f,d1,8)&&literal(d1,c1,9)&&!abierta(c1));
    puts("llegada del ejemplo a la cerrada verificada");
}
set<array<U,7>> grupos;
set<array<U,15>> sinSalida;
array<U,7> clave(const Orden &c,const Orden &d){
    array<U,7> v={};
    int j=0;
    for(int i=0;i<c.k;i++)if(n(c.f[i])==2)v[j++]=c.f[i];
    for(int i=0;i<d.k;i++)if(n(d.f[i])==2)v[j++]=d.f[i];
    sort(v.begin()+3,v.end());return v;
}
// Para D fija recorremos los D' de refinamiento máximo. Los órdenes
// de W9 que ya dieron una abierta se reutilizan si sirven al nuevo D'.
struct Cobertura{
    const Orden &d;
    U sirve[256];
    Orden e,otro;
    struct Alternativa{
        bool sirve[256];
        explicit Alternativa(const Orden &a){
            Cortes s(a);
            for(U i=0;i<256;i++)sirve[i]=s.sirve(i,8);
        }
    };
    vector<Alternativa> soluciones;
    bool reemplazar(U r,U pendientes,const Cortes &c){
        if(!pendientes){
            int j=buenas.alguna(otro);
            if(j<0)return false;
            assert(literal(e,otro,8) && literal(otro,buenas.lista[j],9));
            soluciones.emplace_back(otro);
            cuenta.alternas++;return true;
        }
        for(U z=pendientes;z;z-=bajo(z)){
            U u=d.f[letra(z)];
            if(!c.avanzar(r,r|u,8))continue;
            otro.agregar(u);
            bool ok=reemplazar(r|u,pendientes^bajo(z),c);
            otro.k--;
            if(ok)return true;
        }
        return false;
    }
    // Al fallar cuatro pasos, se consideran todos los D'' de siete
    // letras, aun sin compatibilidad, y todos los órdenes del mismo W8.
    Orden previo, alternativa;
    vector<Cortes> cinco;
    bool buscarCinco(U r,U pendientes,const Cortes &viejo){
        if(!pendientes){
            if(!reemplazar(0,T(d.k),Cortes(e)))return false;
            assert(literal(previo,e,7));
            cinco.emplace_back(e);cadenas++;return true;
        }
        for(U i=pendientes;i;i-=bajo(i)){
            U u=alternativa.f[letra(i)];
            if(!viejo.avanzar(r,r|u,7))continue;
            e.agregar(u);
            bool ok=buscarCinco(r|u,pendientes^bajo(i),viejo);
            e.k--;
            if(ok)return true;
        }
        return false;
    }
    bool predecesores(U r,const Cortes &s){
        if(r==127){
            quinto++;
            for(const auto &a:cinco){
                U p=0;bool vale=true;
                for(int i=0;i+1<previo.k;i++){
                    p|=previo.f[i];
                    if(!a.sirve(p,7)){vale=false;break;}
                }
                if(vale)return true;
            }
            assert(literal(previo,alternativa,7));
            if(buscarCinco(0,T(alternativa.k),Cortes(previo)))return true;
            printf("falla de cinco pasos D''=");previo.imprimir();puts("");
            return false;
        }
        for(U i=127^r;i;i-=bajo(i)){
            U x=bajo(i);
            for(U j=i^x;;j-=bajo(j)){
                U u=x|bajo(j);
                if(s.sirve(r|u,7)){
                    previo.agregar(u);
                    if(!predecesores(r|u,s))return false;
                    previo.k--;
                }
                if(!j)break;
            }
        }
        return true;
    }
    bool completo=false,hayFalla=false;
    array<U,7> grupo;
    bool cubrir(U r){
        if(r==255){
            if(completo)retomadas++;else cuenta.pruebas++;
            for(auto &s:soluciones){
                bool ok=true;U p=0;
                for(int i=0;i+1<e.k;i++){p|=e.f[i];if(!s.sirve[p]){ok=false;break;}}
                if(ok)return true;
            }
            assert(literal(e,d,8));
            if(reemplazar(0,T(d.k),Cortes(e)))return true;
            if(!completo){hayFalla=true;refinadas++;return true;}
            cuenta.atascos++;
            const array<U,7> esperado={6,24,384,0,0,5,96};
            assert(e.k==8 && grupo==esperado);
            // Al borrar un solo corte ya hay salida.
            Orden lista=e;
            for(int k=0;k<7;k++){
                e.k=0;
                for(int i=0;i<8;i++){
                    if(i==k){e.agregar(lista.f[i]|lista.f[i+1]);i++;}
                    else e.agregar(lista.f[i]);
                }
                assert(reemplazar(0,T(d.k),Cortes(e)));
                uniones++;
            }
            e=lista;
            array<U,15> llave={};
            copy(grupo.begin(),grupo.end(),llave.begin());
            copy(e.f,e.f+e.k,llave.begin()+7);
            if(!sinSalida.insert(llave).second)return true;
            printf("sin salida D'=");e.imprimir();printf(" D=");d.imprimir();puts("");
            alternativa=e;
            e.k=0;
            cinco.clear();
            bool res=predecesores(0,Cortes(alternativa));
            e=alternativa;
            return res;
        }
        U rem=255^r;
        for(U i=rem;i;i-=bajo(i)){
            U x=bajo(i);
            if(sirve[r|x]){
                e.agregar(x);
                if(!cubrir(r|x))return false;
                e.k--;
            }
            if(completo||!sirve[r|x])for(U j=i^x;j;j-=bajo(j)){
                // x no puede ir sola. Si y puede, se sigue esa partición
                // y no hace falta recorrer la pareja sin partir.
                U y=bajo(j);
                if((!completo&&sirve[r|y]) || !sirve[r|x|y])continue;
                e.agregar(x|y);
                if(!cubrir(r|x|y))return false;
                e.k--;
            }
        }
        return true;
    }
    bool ejecutar(const Orden &c){
        grupo=clave(c,d);
        if(grupos.insert(grupo).second){
            // Cifra complementaria. Para esta pareja de palabras
            // se cuentan todos los órdenes de W9 que dan una abierta.
            Orden v=d;
            sort(v.f,v.f+v.k);
            do{buenasEnGrupos+=buenas.alguna(v)>=0;}
            while(next_permutation(v.f,v.f+v.k));
        }
        if(!cubrir(0))return false;
        if(!hayFalla)return true;
        ambas++;
        completo=true;
        return cubrir(0);
    }
    explicit Cobertura(const Orden &a):d(a){Cortes s(a);for(U p=0;p<256;p++)sirve[p]=s.sirve(p,8);}
};
// Solo se exploran los prefijos de D servidos simultáneamente por
// alguna cerrada orientada. Al completar D se buscan todas las abiertas.
struct Caso{
    Orden c,d;
    bool prohibido[512]={};
    Bits mascaras[10][columnas];
    int limite;
    bool explorar(U p){
        if(p==511){
            cuenta.llegan++;
            if(buenas.alguna(d)>=0)return true;
            cuenta.excepciones++;
            int j=malas.alguna(d);
            assert(j>=0&&literal(d,malas.lista[j],9));
            return Cobertura(d).ejecutar(c);
        }
        U resto=511^p;
        for(U i=resto;i;i-=bajo(i)){
            U x=bajo(i);
            for(U j=i^x;;j-=bajo(j)){
                U u=x|bajo(j);
                if(!prohibido[u]){
                    U s=p|u;
                    Bits queda=0;
                    for(int h=0;h<limite;h++){
                        Bits z=mascaras[d.k][h]&malas.admite[s][h];
                        mascaras[d.k+1][h]=z;queda|=z;
                    }
                    if(queda){
                        d.agregar(u);
                        if(!explorar(s))return false;
                        d.k--;
                    }
                }
                if(!j)break;
            }
        }
        return true;
    }
    bool evaluar(){
        buenas.limpiar();malas.limpiar();
        for(int i=0;i<c.k;i++)if(n(c.f[i])==2)prohibido[c.f[i]]=true;
        sort(c.f,c.f+c.k);
        do{
            if(abierta(c))buenas.agregar(c);
            else if(c.f[c.k-1]&b(8))malas.agregar(c);
        }while(next_permutation(c.f,c.f+c.k));
        assert(buenas.k+2*malas.k==5040);
        limite=(malas.k+63)/64;
        for(int i=0;i<limite;i++)mascaras[0][i]=~Bits(0);
        cuenta.palabras++;cuenta.cerradas+=malas.k;
        L previo=cuenta.excepciones;
        bool ok=explorar(0);
        cuenta.afectadas+=cuenta.excepciones>previo;
        if(!ok){printf("W10=");c.imprimir();puts("");}
        return ok;
    }
};
int main(int argc,char **argv){
    comprobar();cadenaExplicita();
    const int maximo=argc>1?atoi(argv[1]):180;
    for(int h=7;h>=0 && cuenta.palabras<maximo;h--){
        Cuenta antes=cuenta;
        U a=b(8)|b(h);
        for(U x=1;x<64;x++)if(n(x)==2&&!(x&a))
        for(U y=x+1;y<64;y++)if(n(y)==2&&!(y&(a|x))&&cuenta.palabras<maximo){
            Caso caso;
            for(U j:{x,y,a})caso.c.agregar(j);
            for(U z=T(10)^(x|y|a);z;z-=bajo(z))caso.c.agregar(bajo(z));
            if(!caso.evaluar()){cuenta.mostrar();return 1;}
        }
        printf("pareja=[%d,8] ",h);
        cuenta.desde(antes).mostrar();
    }
    printf("total ");cuenta.mostrar();
    printf("grupos=%zu ordenes_con_abierta=%lld fallas_refinadas=%lld D_retomadas=%lld predecesoras_retomadas=%lld distintas_sin_salida=%zu quinto=%lld nuevas_cadenas=%lld uniones_con_salida=%lld\n",
           grupos.size(),buenasEnGrupos,refinadas,ambas,retomadas,sinSalida.size(),quinto,cadenas,uniones);
    if(argc==1)assert(cuenta.palabras==180);
}
