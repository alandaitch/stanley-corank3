// Control independiente para sistemas de 4 a 9 puntos con una recta larga.
// El último punto está fijo. Los otros índices son no decrecientes por peso.
#include <array>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <ctime>
#include <cassert>
using namespace std;
using Mask = unsigned;
static inline Mask bit(int i){return 1u << i;}
static inline int pos(Mask m){return __builtin_ctz(m);}
static inline int cnt(Mask m){return __builtin_popcount(m);}
// 256 bits para los subconjuntos de a lo sumo ocho letras distintas de f.
struct Familia {
    uint64_t a[4]{};
    void poner(Mask m){a[m>>6] |= uint64_t(1)<<(m&63);}
    bool vacia()const{return !(a[0]|a[1]|a[2]|a[3]);}
    Familia operator&(const Familia& t)const {
        Familia f;
        for (int i=0;i<4;i++)f.a[i]=a[i]&t.a[i];
        return f;
    }
    void unir(const Familia& t){for (int i=0;i<4;i++)a[i]|=t.a[i];}
};
// Para conjuntos de letras: subconjuntos, superconjuntos, uniones de rayos
// compatibles con un bloque dado (lo contienen entero o lo evitan).
static Familia abajo[256],arriba[256],compat[256];
struct Compara {
    Familia ge[256],le[256],ventana[8][256];
    unsigned char bien[8][256][256]{};
    static bool domina(Mask x,Mask y,Mask sumax,Mask sumay){
        for (int k=0;k<8;k++)
            if (cnt(x>>k)+cnt(sumax>>k)>cnt(y>>k)+cnt(sumay>>k))
                return false;
        return true;
    }
    // Se usa la desigualdad opcional a lo sumo una vez por comparación.
    void preparar(Mask mayor,Mask menor){
        for (int x=0;x<256;x++)
            for (int y=0;y<256;y++)
                if (domina(x,y,0,0)||domina(x,y,mayor,menor)){
                    ge[x].poner(y);
                    le[y].poner(x);
                }
        for (int p=0;p<8;p++)
            for (int x=0;x<256;x++){
                Familia w=ge[x]&le[x|bit(p)];
                ventana[p][x]=w;
                for (int y=0;y<256;y++)
                    bien[p][x][y]=(w.a[y>>6]>>(y&63))&1;
            }
    }
};
static Compara modo[3];
static void iniciar(){
    for(Mask i=0;i<256;i++)for (Mask j=0;j<256;j++){
        if ((i&j)==i)arriba[i].poner(j);
        if ((i&j)==j)abajo[i].poner(j);
        if ((i&j)==0 || (i&j)==i)compat[i].poner(j);
    }
    modo[0].preparar(0,0);
    modo[1].preparar(3,8); // a3 <= a0+a1
    modo[2].preparar(8,3); // a0+a1 <= a3
}
// Unión de los ideales principales o de los filtros principales.
static Familia clausura(const Familia &c, const Familia *orden){
    Familia r;
    for(int j=0;j<4;j++)
        for (uint64_t v=c.a[j];v;v&=v-1)
            r.unir(orden[64*j+__builtin_ctzll(v)]);
    return r;
}
struct Fila {
    Mask cortes[9]{};
};
struct Control {
    int n,f;
    Mask total,Q,rayo[9][9];
    vector<Mask> sistema;
    long long cuenta=0,giro=0,doble=0;
    const Compara *cmp;
    // Las filas internas se comparan con la fila posterior ya fijada.
    // La fila de f no se ordena de antemano. En la prueba directa libres
    // conserva los superconjuntos de testigos compatibles en esa misma fila.
    // En el giro conserva los subconjuntos compatibles para la fila anterior.
    template<bool girar, bool contra_f>
    bool armar(Mask previo,int p, Mask faltan, Fila &fila,int k,
               const Fila &siguiente, const Familia &libres){
        for(Mask elegir=faltan;elegir;){
            int j=pos(elegir);
            // Los bloques elegibles son disjuntos. Al retirar todas las
            // letras de b se usa una sola vez la elección de ese bloque.
            Mask b=rayo[p][j]&faltan;
            elegir ^= b;
            Mask resto=faltan^b;
            Mask corte=previo^resto;
            if (!resto){
                fila.cortes[k]=0;
                if constexpr(girar){
                    if(k){
                        // Último prefijo propio <= unión de rayos <= previo.
                        Familia opciones=libres & cmp->ge[fila.cortes[k-1]] & cmp->le[previo];
                        if(opciones.vacia())continue;
                        Familia reducir=libres & clausura(opciones,abajo);
                        if (buscar<true,false>(previo,fila,reducir))return true;
                        continue;
                    }
                }
                if(buscar<girar,false>(previo,fila,libres))return true;
                continue;
            }
            fila.cortes[k]=corte;
            if constexpr(contra_f){
                Familia opciones=libres & cmp->ventana[p][corte];
                if(opciones.vacia())continue;
                Familia reducir=libres & clausura(opciones,arriba);
                if(armar<false,true>(previo,p,resto,fila,k+1,siguiente,reducir))return true;
            }else{
                // En el giro la última fila de Q no se compara con f.
                if (!girar || (previo | bit(p)) != Q){
                    bool ok=false;
                    const auto &buenos=cmp->bien[p][corte];
                    for(int i=0;siguiente.cortes[i];i++)
                        if(buenos[siguiente.cortes[i]]){ok=true;break;}
                    if(!ok)continue;
                }
                if(armar<girar,false>(previo,p,resto,fila,k+1,siguiente,libres))return true;
            }
        }
        return false;
    }
    template<bool girar,bool contra_f>
    bool buscar(Mask puestos,const Fila &siguiente, const Familia &libres){
        if(cnt(puestos)<=2)return true;
        for (Mask quedan=puestos;quedan;){
            int p=31-__builtin_clz(quedan);
            quedan ^= bit(p);
            Fila fila;
            Mask previo=puestos^bit(p);
            if(armar<girar,contra_f>(previo,p,previo,fila,0,siguiente,libres))return true;
        }
        return false;
    }
    void evaluar(const Familia &libres){
        ++cuenta;
        Fila vacia;
        cmp=&modo[0];
        if (buscar<false,true>(Q,vacia,libres))return;
        if (buscar<true,false>(Q,vacia,libres)){++giro;return;}
        ++doble;
        printf("caso %d",n);
        for(Mask l:sistema)printf(" %u",l);
        for(int caso=1;caso<=2;caso++){
            cmp=&modo[caso];
            bool directo=buscar<false,true>(Q,vacia,libres);
            bool rotado=!directo&&buscar<true,false>(Q,vacia,libres);
            printf(" %c",directo?'D':rotado?'G':'!');
            if(!directo&&!rotado){puts(" fallo");fflush(stdout);abort();}
        }
        puts("");fflush(stdout);
    }
    void recorrer(const vector<Mask>& futuras,const Familia &libres){
        evaluar(libres);
        vector<Mask> resto;
        for(int k=0;k<(int)futuras.size();k++){
            Mask l=futuras[k];
            resto.clear();
            for(int i=k+1;i<(int)futuras.size();i++)
                if(cnt(l&futuras[i])<2)resto.push_back(futuras[i]);
            bajar(l,resto,libres);
        }
    }
    void bajar(Mask l,const vector<Mask>& resto,const Familia &libres){
        sistema.push_back(l);
        for(Mask i=l;i;i&=i-1)for(Mask j=l;j;j&=j-1)
            rayo[pos(i)][pos(j)] = l ^ bit(pos(i));
        if(l&bit(f))recorrer(resto,libres&compat[l&Q]);
        else recorrer(resto,libres);
        for(Mask i=l;i;i&=i-1)for(Mask j=l;j;j&=j-1)
            rayo[pos(i)][pos(j)]=bit(pos(j));
        sistema.pop_back();
    }
    void ejecutar(int puntos,int residuo,int modulo){
        n=puntos;f=n-1;total=bit(n)-1;Q=bit(f)-1;
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)rayo[i][j]=bit(j);
        // Tamaño decreciente, luego máscara creciente. Omitimos la recta
        // de n puntos, pues tendría rango dos. La primera tiene tamaño >= 4.
        vector<Mask> lineas;
        for(int tam=n-1;tam>=3;tam--)for(Mask l=1;l<total;l++)
            if(cnt(l)==tam)lineas.push_back(l);
        clock_t inicio=clock();
        for(int k=residuo;k<(int)lineas.size()&&cnt(lineas[k])>=4;k+=modulo){
            vector<Mask> resto;
            for(int i=k+1;i<(int)lineas.size();i++)
                if(cnt(lineas[k]&lineas[i])<2)resto.push_back(lineas[i]);
            bajar(lineas[k],resto,abajo[Q]);
        }
        printf("n=%d parte=%d/%d total=%lld directo=%lld giro=%lld particion=%lld segundos=%.3f\n",
               n,residuo,modulo,cuenta,cuenta-giro-doble,giro,doble,
               (clock()-inicio)/double(CLOCKS_PER_SEC));fflush(stdout);
    }
};
int main(int argc,char **argv){
    int a=argc>1?atoi(argv[1]):4,b=argc>2?atoi(argv[2]):9;
    int k=argc>3?atoi(argv[3]):0,t=argc>4?atoi(argv[4]):1;
    if (a<4||b>9||a>b||k<0||k>=t)return 1;
    iniciar();
    for(int n=a;n<=b;n++)Control{}.ejecutar(n,k,t);
}
