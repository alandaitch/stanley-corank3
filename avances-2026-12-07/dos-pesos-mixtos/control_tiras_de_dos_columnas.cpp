// Tiras de dos columnas, control de la parte finita del teorema.
// 29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
// Ningún humano revisó este texto. Compilar con aserciones.
#ifdef NDEBUG
#error Se necesitan las aserciones
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Lista = vector<int>;
using Cuatro = array<int,4>;
int pares(int x) { return x*(x-1)/2; }
int techo(int x,int b) { return x/b + (x%b > 0); }

struct Cuenta {
    long long particiones=0, primeros=0, pasan1=0, colores=0, pasan2=0, residuales=0, pedidos=0;
    void mostrar() const {
        cout << ' ' << particiones << ' ' << primeros << ' ' << pasan1 << ' ' << colores
             << ' ' << pasan2 << ' ' << residuales << ' ' << pedidos << endl;
    }
} cuenta;

// Clave de un testigo: (histograma, masa inicial, masas de mayor a menor).
using Clave = pair<Cuatro,Lista>;
struct Testigo { int ultimo,usos; };
map<Clave,Testigo> tabla;
Clave clave(Cuatro hist,int primero,Lista g) {
    sort(g.rbegin(),g.rend());
    g.insert(g.begin(),primero);
    return {hist,g};
}
void leer() {
    ifstream archivo("marcas_tiras_de_dos_columnas.txt");
    assert(archivo);
    string linea;
    while(getline(archivo,linea)) {
        istringstream fila(linea);
        Cuatro hist;
        for(int &x:hist) { fila>>x; assert(fila && x>=0); }
        char c;
        fila>>c; assert(fila && c=='|');
        Lista g;
        while((fila>>ws).peek()!='|') {
            int a; fila>>a; assert(fila && a>0);
            g.push_back(a);
        }
        fila>>c; assert(fila && c=='|' && g.size()>=3);
        int resto=accumulate(g.begin(),g.end(),0);
        vector<Lista> edad;
        for(int a:g) {
            resto-=a;
            edad.insert(edad.end(),a,Lista(resto,-1));
        }
        while((fila>>ws).peek()!=EOF) {
            int x,y; fila>>x>>c>>y;
            assert(fila && c==',' && x>=0 && x<int(edad.size()));
            assert(y>=0 && y<int(edad[x].size()) && edad[x][y]<0);
            edad[x][y]=0;
        }
        Cuatro real{};
        for(int x=int(edad.size())-1;x>=0;x--) for(int y=int(edad[x].size())-1;y>=0;y--) {
            int &e=edad[x][y];
            if(e<0) {
                int r=4;
                if(y+1<int(edad[x].size()))r=min(r,edad[x][y+1]);
                if(x+1<int(edad.size()) && y<int(edad[x+1].size()))r=min(r,edad[x+1][y]);
                e=1+r;
            }
            assert(0<=e && e<4);
            real[e]++;
        }
        assert(real==hist);
        bool nuevo=tabla.emplace(clave(hist,g[0],g),Testigo{g.back(),0}).second;
        assert(nuevo);
    }
    assert(archivo.eof());
}

// §2. Si una franja de ancho x empieza tras z columnas, su altura aparece
// (x+z%2)/2 veces como b_j, truncando. El último b_j se liquida al conocer
// la altura de la franja que contiene la siguiente columna derecha.
Cuatro capacidad(const Lista &g,int G) {
    int q=0,Z=0,X=0,O=0;
    auto bloque=[&](int b,int siguiente,int veces) {
        const int t=min(b/3,techo(siguiente,3));
        q+=veces*(b/2);
        Z+=veces*((b+t)/4);
        X+=veces*((t+b%2)/2);
        if(t && b%2) O+=veces;
    };
    int previo=0,z=0;
    for(int x:g) {
        const int veces=(x+z%2)/2;
        z+=x;
        if(veces==0)continue;
        const int b=G-z;
        if(previo)bloque(previo,b,1);
        if(veces>1)bloque(b,b,veces-1);
        previo=b;
    }
    if(previo)bloque(previo,0,1);
    assert(z==G);
    return {Z,4*(q+X),4*q+2*O,4*q};
}
bool cubre(Cuatro a,Cuatro b) {
    for(int i=0;i<4;i++)if(a[i]<b[i])return false;
    return true;
}

int G,s,A,k,primero,ultimo;
Lista masas,u,d,exteriores;
vector<Cuatro> opciones;

// §5. Se fija el primer rayo y, cuando hace falta, el último. Si todas
// las pruebas fallan se conservan las capacidades para refinar el perfil.
bool intentar(Lista g,int indice,Cuatro meta) {
    opciones.clear();
    primero=g[indice];
    ultimo=(G>=s*s+2 && indice!=0)?g[0]:0;
    g.erase(g.begin()+indice);
    if(ultimo)g.erase(g.begin());
    auto ver=[&](Lista v) {
        v.insert(v.begin(),primero);
        if(ultimo)v.push_back(ultimo);
        Cuatro c=capacidad(v,G);
        opciones.push_back(c);
        return cubre(c,meta);
    };
    Lista imp,par,alternada;
    for(auto x:g)(x%2?imp:par).push_back(x);
    sort(imp.begin(),imp.end());
    sort(par.begin(),par.end());
    size_t i=0,t=imp.size();
    while(i<t) {
        if(k%2 && (alternada.size()+primero)%2)alternada.push_back(imp[i++]);
        else alternada.push_back(imp[--t]);
    }
    for(int j=0;j<2;j++) {
        if(j)reverse(par.begin(),par.end());
        Lista v=alternada;v.insert(v.end(),par.begin(),par.end());
        if(ver(v))return true;
        v=par;v.insert(v.end(),alternada.begin(),alternada.end());
        if(ver(v))return true;
        reverse(g.begin(),g.end());
        if(ver(g))return true;
        if(alternada.size()>=2) {
            v=alternada;v.insert(v.begin()+1,par.begin(),par.end());
            if(ver(v))return true;
        }
    }
    return false;
}
bool alguna(Cuatro meta) {
    for(auto x:opciones)if(cubre(x,meta))return true;
    return false;
}

// §5.1. Se memoriza por masa total, masa exterior y número de masas impares.
pair<int,int> minimos[850][39][40];
pair<int,int> cotas() {
    auto &par=minimos[G][s][k];
    if(par.first)return par;
    int B=G+max(0,(k-2)/2),K=B;
    for(int z=max(2,k-1);z<=8;z++)for(int m=1;m+z<=G;m++) {
        if((G-m-z)%2)continue;
        if(z==2 && m==1 && k!=3)continue;
        if(z==2 && m==2 && k!=2)continue;
        int y=max(0,techo(s-z,2)),dobles=(G-m-z)/2;
        if(dobles<y)continue;
        int v=z*dobles+max(0,m+1-z)*y;
        int Umin=max({m*z+z-1,techo(z*(m+z),2),pares(k)});
        int Umax=m*z+pares(z);
        int b=max({techo(v+Umin,3),techo(v,2),v-Umax});
        B=min(B,b);
        K=min(K,max(b,2*v-3*Umax));
    }
    par={B,K};
    return par;
}

// §§5.2–5.3. Cada coloración ya está ordenada por masa y por dobles.
void perfil() {
    const int a=accumulate(u.begin(),u.end(),0),b=accumulate(d.begin(),d.end(),0);
    const int r=int(u.size());
    int U=pares(a),D=pares(b),V=a*b,P0=0,conU=0;
    for(int i=0;i<r;i++) {
        U-=pares(u[i]);D-=pares(d[i]);V-=u[i]*d[i];
        int maximo=0;
        for(int j=0;j<r;j++)if(j!=i)maximo=max(maximo,d[j]);
        P0+=u[i]*min((b-d[i])/2,b-d[i]-maximo);
        conU+=(u[i]>0);
    }
    if(conU<3)return;
    ++cuenta.colores;
    assert(A==U+2*V+4*D);
    P0=min(P0,D);
    int n0=min({P0+U/3,(3*U+7*V+16*P0)/30,(U+5*V)/10});
    int J=max(techo(U,5),2*V-4*P0-3*U);
    int B=max({techo(V+U,3),V-U,2*V-2*P0-3*U});
    int K=max(B,2*V-3*U);
    auto fuera=[&](int i) -> Cuatro {
        int ue=U-u[i]*(a-u[i]),de=D-d[i]*(b-d[i]);
        int ve=V-u[i]*(b-d[i])-d[i]*(a-u[i]);
        return {ue,ve,de,ue+ve+de};
    };
    for(int i=0;i<r;i++) {
        auto [ue,ve,de,F]=fuera(i);
        n0=min({n0,F,P0+ue});
        int lim=U+2*V-4*F;
        J=max(J,lim);B=max(B,lim);K=max(K,lim);
    }
    if(alguna({n0,A-J,A-B,A-K}))return;
    ++cuenta.pasan2;
    for(int E=0;E<=(r>=5?U/10:0);E++)
    for(int H=0;H<=(r>=4?min((U-10*E)/3,V/3):0);H++)
    for(int Q=0;Q<=(r>=4?(U-10*E-3*H)/6:0);Q++)
    for(int R=0;R<=min(U-10*E-3*H-6*Q,(V-3*H)/2);R++)
    for(int P=0;P<=min(P0,(V-2*R-3*H)/2);P++) {
        int C=D+R+Q+P+2*H+2*E,n=P+H+E;
        if(alguna({n,4*C,4*C-2*n,4*C-4*n}))continue;
        bool valido=true;
        for(int i=0;i<r;i++) {
            auto [ue,ve,de,F]=fuera(i);
            if(6*E+H+3*Q>ue || 6*E+3*H+3*Q+R+P>F ||
               6*E+3*H+3*Q+R>ue+ve || P>ve+de)valido=false;
        }
        if(!valido)continue;
        ++cuenta.residuales;
        for(int T=0;3*T<=U-10*E-3*H-6*Q-R;T++) {
            int M=V-2*P-2*R-3*H+T,S=U-4*Q-2*T-2*H-8*E;
            assert(A==4*C+2*M+S && S>=0 && M>=0 && C>=2*n);
            Cuatro hist={C+M+S,2*C+M-n,C,n};
            auto it=tabla.find(clave(hist,primero,masas));
            assert(it!=tabla.end());
            assert(!ultimo || it->second.ultimo==ultimo);
            it->second.usos++;
            ++cuenta.pedidos;
        }
    }
}
void colorear(int i) {
    if(i==int(masas.size()))return perfil();
    int tope=(i && masas[i]==masas[i-1])?d[i-1]:masas[i]/2;
    for(int j=tope;j>=0;j--) {
        d[i]=j;u[i]=masas[i]-2*j;
        colorear(i+1);
    }
}
void evaluar() {
    k=0;A=0;
    int z=0;
    for(int a:masas) { k+=a%2;A+=a*z;z+=a; }
    assert(z==G && G<850 && k<40);
    ++cuenta.particiones;
    int U0=max(pares(k),3),J0=techo(U0,5);
    auto [B,K]=cotas();
    B=max({B,techo(U0,3),techo(G,3),techo((k-1)*G,6)});
    K=max(K,B);
    Cuatro meta={(A-J0)/8,A-J0,A-B,A-K};
    for(int i=0;i<int(masas.size());i++) {
        if(i && masas[i]==masas[i-1])continue;
        ++cuenta.primeros;
        if(intentar(masas,i,meta))continue;
        ++cuenta.pasan1;
        d.resize(masas.size());
        u.resize(masas.size());
        colorear(0);
    }
}
void particiones(int resto,int cota) {
    if(!resto) {
        if(exteriores.size()<2)return;
        int limite=(s<=29?s*s+3:39);
        for(G=s+exteriores[0];G<=limite;G++) {
            masas=exteriores;
            masas.insert(masas.begin(),G-s);
            evaluar();
        }
        return;
    }
    for(int a=min(resto,cota);a>=1;a--) {
        exteriores.push_back(a);
        particiones(resto-a,a);
        exteriores.pop_back();
    }
}
int main() {
    leer();
    cout<<"s particiones primeros pasan1 colores pasan2 residuales pedidos (acumulados)"<<endl;
    for(s=2;s<=38;s++) {
        particiones(s,s);
        cout<<s;
        cuenta.mostrar();
    }
    for(const auto &t:tabla)assert(t.second.usos>0);
    cout<<"certificados distintos verificados y usados "<<tabla.size()<<endl;
}
