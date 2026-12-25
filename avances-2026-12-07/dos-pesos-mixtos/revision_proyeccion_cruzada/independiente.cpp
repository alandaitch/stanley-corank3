// Control independiente para la proyección de los casos A y B. C++17, Clang o GCC.
#ifdef NDEBUG
#error Este programa requiere comprobaciones activas
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <set>
#include <vector>
using namespace std;
using U = unsigned;
using T = unsigned __int128;
using L = long long;
using Lista = vector<U>;
U bit(int i){return 1u<<i;}
int cuenta(U v){return __builtin_popcount(v);}
int primero(U v){return __builtin_ctz(v);}
U bajo(U v){return v & -v;}
U juntar(U i,U j){return bit(i)|bit(j);}
U total(int n){return bit(n)-1;}
const int N=14;

// Un dígito de cinco bits por umbral. El quinto bit sirve para la resta.
T gale[1<<N], marcas;
void preparar(){
    for(int i=0;i<N;i++) marcas |= T(16)<<(5*i);
    for(U x=1;x<bit(N);x++)
        for(int i=0;i<N;i++) gale[x] |= T(cuenta(x>>i))<<(5*i);
}
inline bool menor(U x,U y){
    return ((marcas+gale[y]-gale[x])&marcas)==marcas;
}
struct Cortes{
    U pref[N+1];
    explicit Cortes(const Lista &s):pref{}{
        U v=0;
        for(U u:s){ v|=u; pref[cuenta(v)]=v; }
    }
    // Al pasar de un prefijo r al prefijo s se deciden los tamaños
    // j en [|r|,|s|). Los demás ya se decidieron o pueden esperar.
    inline bool paso(U r,U s,U nueva)const{
        int j=cuenta(r);
        if(pref[j] && !menor(pref[j],r)) {
            if(cuenta(s)!=j+1 || !menor(s,pref[j]|nueva)) return false;
        }
        return cuenta(s)==j+1 || !pref[j+1] || menor(s,pref[j+1]|nueva);
    }
};
// Segunda comprobación sin gale[] ni paso(). Compara las listas ordenadas.
bool directo(U r,U s){
    while(r && s){
        if(bajo(r)>bajo(s))return false;
        r-=bajo(r);s-=bajo(s);
    }
    return r==s;
}
bool transicion(const Lista &a,const Lista &b,U nueva){
    U p=0;
    for(U x:a){
        p|=x;
        U v=0; bool ok=false;
        for(U y:b){
            v|=y;
            if((cuenta(v)==cuenta(p) && directo(p,v))
               || (cuenta(v)==cuenta(p)+1 && directo(v,p|nueva))) {ok=true;break;}
        }
        if(!ok)return false;
    }
    return true;
}
struct Q{
    int p,w,x,y;
    U conjunto()const{return juntar(p,w)|juntar(x,y);}
    Q llevar(const int *f)const{return {f[p],f[w],f[x],f[y]};}
};
struct Destino{
    U fichas[N]={};
    Destino(int n,Lista parejas){
        for(int i=0;i<n;i++) fichas[i]=bit(i);
        for(U b:parejas)
            for(U r=b;r;r-=bajo(r)) fichas[primero(r)]=b;
    }
    U sacar(U r)const{return fichas[primero(r)];}
};
// Recorrido sincronizado. Elegida la siguiente ficha de B, se extiende E
// hasta el primer servidor para ese nuevo prefijo de B. Un servidor más
// largo en el mismo orden de E no aporta nada al resto de la cadena.
U estados[1<<21], epoca=0;
struct Dos{
    const int n;
    Cortes c;
    Destino b,e;
    Lista B,E;
    Dos(const Lista &s,int d,Q q):n(d),c(s),b(n+1,{juntar(q.p,n)}),
        e(n+2,{juntar(q.x,n),juntar(q.y,n+1),juntar(q.p,q.w)}){}
    bool ampliarE(U r,U s){
        int j=cuenta(s)-cuenta(r);
        if(j==1)return menor(s,r|bit(n+1)) && ampliarB(r,s);
        if(j>1)return false;
        if(!j && menor(r,s))return ampliarB(r,s);
        for(U u=total(n+2)^s;u;){
            U v=e.sacar(u); u^=v; E.push_back(v);
            if(ampliarE(r,s|v)) return true;
            E.pop_back();
        }
        return false;
    }
    bool ampliarB(U r,U s){
        U &marca=estados[(r<<11)|s];
        if(marca==epoca)return false;
        marca=epoca;
        if(r==total(n+1)){
            for(U u=total(n+2)^s;u;){
                U v=e.sacar(u); u^=v; E.push_back(v);
            }
            return true;
        }
        for(U u=total(n+1)^r;u;){
            U v=b.sacar(u);u^=v;
            if(!c.paso(r,r|v,bit(n)))continue;
            B.push_back(v);
            if(ampliarE(r|v,s))return true;
            B.pop_back();
        }
        return false;
    }
};
bool abierta(const Lista &s,int n,Q q){
    assert(n<=9 && ++epoca);
    Dos d(s,n,q);
    if(!d.ampliarB(0,0))return false;
    assert(transicion(s,d.B,bit(n)) && transicion(d.B,d.E,bit(n+1)));
    return true;
}
struct Pares{
    int a,b,e,f;
    U A()const{return juntar(a,b);}
    U H()const{return juntar(e,f);}
    U conjunto()const{return A()|H();}
    Pares llevar(const int *t)const{return {t[a],t[b],t[e],t[f]};}
};
template<class F> void pares(int n,F usar){
    for(int f=3;f<n;f++)
    for(int e=2;e<f;e++)
    for(int b=1;b<e;b++)
    for(int a=0;a<b;a++) usar(Pares{a,b,e,f});
}
template<class F> void ventanas(int n,Pares t,F usar){
    for(int p=2;p<n;p++) if(!(t.conjunto()&bit(p)))
    for(int x=0;x<p;x++) if(!(t.conjunto()&bit(x)))
    for(int y=0;y<p;y++) if(x!=y)
    for(int w=0;w<n;w++) if(w!=x && w!=p && w!=y)usar(Q{p,w,x,y});
}
Lista mover(Lista s,const int *t){
    for(U &u:s){
        U v=0;
        for(;u;u-=bajo(u))v|=bit(t[primero(u)]);
        u=v;
    }
    return s;
}
int lugar(const Lista &s,int i){
    for(int j=0;j<int(s.size());j++)if(s[j]&bit(i))return j;
    return -1;
}
using Clave=array<int,14>; // cuatro extremos, cuatro datos de ventana y hasta seis bloques
Clave codificar(const Lista &s,Pares t,Q q){
    Clave k{t.a,t.b,t.e,t.f,q.p,q.w,q.x,q.y};
    assert(s.size()<=6);
    copy(s.begin(),s.end(),k.begin()+8);
    return k;
}
set<Clave> cerradas;
bool forma(const Lista &s,Q q){
    int p=lugar(s,q.p), w=lugar(s,q.w), x=lugar(s,q.x), y=lugar(s,q.y);
    if(q.p>q.w)return p<min({w,x,y}) || p>max({w,x,y});
    return min(p,w)<min(x,y) && max(x,y)<max(p,w);
}
void proyeccion(){
    // Comprueba la base de F6, con las cuatro letras solas.
    int base=0, sinPaso=0, altas=0;
    for(int p=2;p<4;p++)
    for(int x=0;x<p;x++)
    for(int y=0;y<p;y++)if(y!=x){
        Q q{p,6-p-x-y,x,y};
        Lista s={1,2,4,8};
        do{
            bool falla=!abierta(s,4,q);
            assert(forma(s,q)==falla);
            base++;
            if(!falla)continue;
            sinPaso++;
            for(int j=0;j<=4;j++){
                Lista v=s;v.insert(v.begin()+j,bit(4));
                assert(abierta(v,5,q));altas++;
            }
        }
        while(next_permutation(s.begin(),s.end()));
    }
    printf("base de F6 comprobada=%d cerradas=%d inserciones_maxima_abiertas=%d\n",base,sinPaso,altas);
    for(int n=6;n<=8;n++){
        int maximas=0, otros=0, todas=0, conForma=0, cierre=0, mp=0, mw=0, mf=0,extraH=0;
        pares(n,[&](Pares t){
            ventanas(n,t,[&](Q q){
                if((t.conjunto()|q.conjunto())!=total(n))return;
                Lista s={t.A(),t.H()};
                for(int i=0;i<n;i++)if(!(t.conjunto()&bit(i)))s.push_back(bit(i));
                sort(s.begin(),s.end());
                do{
                    todas++;
                    conForma+=forma(s,q);
                    if(abierta(s,n,q))continue;
                    cierre++;
                    assert(cerradas.insert(codificar(s,t,q)).second);
                    assert(min({q.w,q.y,q.x,q.p})>t.b);
                    int m=n-1;
                    for(int j=0;j<=int(s.size());j++){
                        Lista v=s;v.insert(v.begin()+j,bit(n));
                        assert(abierta(v,n+1,q));maximas++;
                    }
                    if(m==q.p && q.w==t.f)otros++;
                    if(m==q.p)mp++;
                    else if(m==q.w && m!=t.f){
                        mw++;
                        assert(t.f<min(q.x,q.y));
                    }else{
                        mf++;
                        assert(m==q.w && m==t.f && t.e<min(q.x,q.y));
                        Lista u=s;
                        if(u.front()==t.H())reverse(u.begin(),u.end());
                        assert(u.size()==5 && u.front()==t.A() && u[1]==bit(q.p)
                            && (u[2]|u[3])==juntar(q.x,q.y) && u.back()==t.H());
                        // Una genérica antes o después de H, del lado exterior.
                        for(int z=0;z<m+1;z++){
                            int mapa[N];
                            for(int i=0;i<n;i++)mapa[i]=i+(i>=z);
                            Lista v=mover(s,mapa);
                            v.insert(s.front()==t.H()?v.begin():v.end(),bit(z));
                            assert(abierta(v,n+1,q.llevar(mapa)));
                            extraH++;
                        }
                    }
                }while(next_permutation(s.begin(),s.end()));
            });
        });
        printf("n=%d total=%d F6=%d cerradas=%d m=p:%d m=w_suelta:%d m=f=w:%d w=f<m:%d maximas_abiertas=%d exterior_H_abiertas=%d CPU_acum=%.3f\n",
          n,todas,conForma,cierre,mp,mw,mf,otros,maximas,extraH,double(clock())/CLOCKS_PER_SEC);
        fflush(stdout);
    }
}

// Decisión de un paso por subconjuntos alcanzables. Se permiten huecos
// en los rótulos para quitar letras sin cambiar la letra nueva m.
U vistos[1<<N], sello=0;
U siguiente[1<<N];
struct Vida{
    U conjunto, nueva;
    Cortes cortes;
    const Destino &c;
    Vida(const Lista &d,U todo,int m,const Destino &dest):
        conjunto(todo),nueva(bit(m)),cortes(d),c(dest){ assert(++sello); }
    bool comprobar(const Lista &d){
        if(!busca(0))return false;
        Lista s;
        for(U x=0;x!=conjunto;x|=siguiente[x]){
            assert(vistos[x]==sello && siguiente[x] && !(siguiente[x]&x));
            s.push_back(siguiente[x]);
        }
        assert(transicion(d,s,nueva));
        return true;
    }
    bool busca(U x){
        if(x==conjunto)return true;
        if(vistos[x]==sello)return siguiente[x]!=0;
        vistos[x]=sello;
        for(U r=conjunto^x;r;){
            U u=c.sacar(r);r^=u;
            if(cortes.paso(x,x|u,nueva) && busca(x|u)){siguiente[x]=u; return true;}
        }
        siguiente[x]=0;return false;
    }
};
// Si una reducción lleva a una viva, puede excluir al origen.
// "fijas" contiene las letras que no se pueden quitar.
bool admite(const Lista &d,int m,const Destino &c,U fijas){
    for(int i=0;i<int(d.size());i++)if(!(d[i]&fijas) && cuenta(d[i])==1){
        Lista v=d;v.erase(v.begin()+i);
        if(Vida(v,total(m+1)^d[i],m,c).comprobar(v))return true;
    }
    for(int i=0;i<int(d.size());i++)if(cuenta(d[i])==2){
        Lista v=d;v[i]=bajo(d[i]);v.insert(v.begin()+i+1,d[i]^v[i]);
        if(Vida(v,total(m+1),m,c).comprobar(v))return true;
        swap(v[i],v[i+1]);
        if(Vida(v,total(m+1),m,c).comprobar(v))return true;
    }
    return false;
}
struct Nucleo{Pares t;Lista d;};
vector<Nucleo> minimos[9];
struct Generar{
    int k;
    Pares t;
    Destino c;
    U intervalo;
    Lista d;
    L *n;
    Generar(int k_,Pares t_,L *n_): k(k_),t(t_),c(k+1,{t.A(),t.H()}),
        intervalo(total(t.f+1)^total(t.e)),n(n_){}
    void origen(U r){
        if(!r){
            n[0]++;
            if(admite(d,k,c,t.conjunto()))return;
            if(!Vida(d,total(k+1),k,c).comprobar(d))return;
            n[1+k-d.size()]++;
            minimos[k].push_back({t,d});
            return;
        }
        for(U i=r;i;i-=bajo(i)){
            U x=bajo(i);
            // Pareja con una letra mayor, luego suelta.
            for(U z=i^x;;z-=bajo(z)){
                U y=x|bajo(z);
                bool valido=y!=t.A() && y!=t.H();
                if((r&bit(t.a)) && (y&(intervalo|bit(t.b))))valido=false;
                if((y&bit(t.b)) && (r&intervalo))valido=false;
                if(valido){
                    d.push_back(y);origen(r^y);d.pop_back();
                }
                if(!z)break;
            }
        }
    }
};
void nucleos(){
    for(int k=7;k<=8;k++){
        L n[6]={};
        pares(k,[&](Pares t){Generar(k,t,n).origen(total(k));});
        printf("tamano=%d excepcion_orientada=%lld minimos_por_parejas_0_a_4=%lld,%lld,%lld,%lld,%lld total_minimos=%zu CPU_acum=%.3f\n",
            k,n[0],n[1],n[2],n[3],n[4],n[5],minimos[k].size(),double(clock())/CLOCKS_PER_SEC);
        fflush(stdout);
    }
}

void tresParejas(){
    for(int n=6;n<=8;n++){
        int todas=0,conForma=0,cierre=0;
        pares(n,[&](Pares t){
            ventanas(n,t,[&](Q q){
                if(q.w!=n-1 || (t.conjunto()|q.conjunto())!=total(n))return;
                for(int j:{t.b,t.e,t.f}){
                    U r=juntar(t.a,j), v=t.conjunto()^r;
                    Lista s={r,v};
                    for(int i=0;i<n;i++)if(!(t.conjunto()&bit(i)))s.push_back(bit(i));
                    sort(s.begin(),s.end());
                    do{
                        todas++;
                        conForma+=forma(s,q);
                        if(abierta(s,n,q))continue;
                        cierre++;
                        int a=lugar(s,t.a), b=lugar(s,primero(v)), x=lugar(s,q.x);
                        assert(min(a,b)<x && x<max(a,b));
                    }while(next_permutation(s.begin(),s.end()));
                }
            });
        });
        printf("caso B n=%d total=%d F6=%d cerradas_con_x_interior=%d CPU_acum=%.3f\n",
            n,todas,conForma,cierre,double(clock())/CLOCKS_PER_SEC);
        fflush(stdout);
    }
}

struct Conteos{
    L origenes=0, antes=0, casos=0, chicas=0, grandes=0, faltas=0;
};
// Para cada ventana, buscamos C con proyección abierta. Si todas las
// proyecciones sin genéricas fallan, ensayamos una genérica cada vez.
struct Salida{
    int m;
    Pares t;
    const Lista &d;
    const Destino &c;
    Vida camino;
    Lista s;
    Q q;
    U mantener;
    int mapa[N];
    bool unaMas;
    Salida(int a,Pares b,const Lista &l,const Destino &z):
        m(a),t(b),d(l),c(z),camino(d,total(m+1),m,c){}
    bool sirve(){
        if(!unaMas){
            Clave k=codificar({},t.llevar(mapa),q.llevar(mapa));
            int j=8;
            for(U u:s)if(u&mantener){
                U v=0;
                for(;u;u-=bajo(u))v|=bit(mapa[primero(u)]);
                k[j++]=v;
            }
            return !cerradas.count(k);
        }
        for(U z=total(m+1)^mantener;z;z-=bajo(z)){
            U u=mantener|bajo(z);
            Lista v;
            for(U a:s)if(a&u)v.push_back(a);
            int f[N];
            for(int i=0;i<=m;i++)f[i]=cuenta(u&total(i));
            if(abierta(mover(v,f),cuenta(u),q.llevar(f)))return true;
        }
        return false;
    }
    bool buscar(U r){
        if(!r){
            if(!sirve())return false;
            assert(transicion(d,s,bit(m)));return true;
        }
        U x=total(m+1)^r;
        for(U y=r;y;){
            U v=c.sacar(y);y^=v;
            if(!camino.cortes.paso(x,x|v,bit(m)) || !camino.busca(x|v))continue;
            s.push_back(v);
            bool vale=buscar(r^v);
            s.pop_back();
            if(vale)return true;
        }
        return false;
    }
    void revisar(Q w,Conteos &n){
        n.casos++;
        q=w;
        mantener=t.conjunto()|q.conjunto();
        for(int i=0;i<=m;i++)mapa[i]=cuenta(mantener&total(i));
        unaMas=false;
        if(buscar(total(m+1))){n.chicas++;return;}
        unaMas=true;
        if(buscar(total(m+1))){n.grandes++;return;}
        n.faltas++;
    }
};
struct Grupo{
    U fijas;
    vector<Q> qs;
};
struct Aumento{
    const int m;
    const U nuevas;
    const Nucleo &base;
    Pares t;
    Lista nativa,d;
    vector<Grupo> ventanasPorConjunto;
    Conteos &n;
    Destino c;
    Aumento(int tam,U u,const Nucleo &l,Conteos &con):
        m(tam),nuevas(u),base(l),n(con),c(m+1,{}){
        int h[N],j=0;
        for(int i=0;i<m;i++)if(!(u&bit(i)))h[j++]=i;
        t=base.t.llevar(h);
        nativa=mover(base.d,h);
        c=Destino(m+1,{t.A(),t.H()});
        U pareja=0;
        for(U b:nativa)if(cuenta(b)==2)pareja|=b;
        ventanas(m+1,t,[&](Q q){
            U conjunto=q.conjunto();
            if(!(conjunto&bit(m)) || (nuevas&~conjunto))return;
            if(conjunto&total(t.b+1))return;
            if(pareja&juntar(q.p,q.w))return;
            if(q.w==m && t.f>=min(q.x,q.y))return;
            U fijas=t.conjunto()|conjunto;
            for(Grupo &g:ventanasPorConjunto)if(g.fijas==fijas){g.qs.push_back(q);return;}
            ventanasPorConjunto.push_back({fijas,{q}});
        });
        if(!ventanasPorConjunto.empty())intercalar(0,nuevas);
    }
    void intercalar(int j,U z){
        if(!z && j==int(nativa.size())){
            n.origenes++;
            for(const Grupo &g:ventanasPorConjunto){
                n.antes+=g.qs.size();
                if(admite(d,m,c,g.fijas))continue;
                Salida salida(m,t,d,c);
                for(Q q:g.qs)salida.revisar(q,n);
            }
            return;
        }
        if(j<int(nativa.size())){
            d.push_back(nativa[j]);intercalar(j+1,z);d.pop_back();
        }
        for(U r=z;r;r-=bajo(r)){
            U u=bajo(r);
            if((u&(total(t.f+1)^total(t.e)))
                && (j<=lugar(nativa,t.a) || j>lugar(nativa,t.b)))continue;
            d.push_back(u);intercalar(j,z^u);d.pop_back();
        }
    }
};
void aumentos(){
    for(int m=10;m<=11;m++){
        Conteos n;
        for(int k=m-3;k<=8;k++){
            for(const Nucleo &l:minimos[k]){
                for(U u=0;u<bit(m);u++)
                    if(cuenta(u)==m-k && !(u&total(l.t.b+1)))Aumento(m,u,l,n);
            }
        }
        printf("m=%d origenes=%lld ventanas_iniciales=%lld ventanas_restantes=%lld simples=%lld con_una_mas=%lld pendientes=%lld CPU_acum=%.3f\n",
            m,n.origenes,n.antes,n.casos,n.chicas,n.grandes,n.faltas,double(clock())/CLOCKS_PER_SEC);
        fflush(stdout);
        assert(n.faltas==0);
    }
}
// El ejemplo que exige distinguir w=f de m=w=f. Se prueba también
// sin poda, recorriendo las dos permutaciones por la definición literal.
void ejemplo(){
    Lista s={3,32,16,12}, b={1,2,4,8,16,96}, e={1,2,40,80,132};
    int pasan=0, cadenas=0;
    do{
        if(!transicion(s,b,64))continue;
        pasan++;
        do{cadenas+=transicion(b,e,128);}while(next_permutation(e.begin(),e.end()));
    }while(next_permutation(b.begin(),b.end()));
    assert(cadenas==0 && cerradas.count(codificar(s,{0,1,2,3},{5,3,4,2})));
    printf("ejemplo w=f<m q=(5,3,4,2) C=[0,1] 5 4 [2,3] continuaciones=%d cadenas=%d\n",pasan,cadenas);
}
int main(){preparar();proyeccion();ejemplo();tresParejas();nucleos();aumentos();}
