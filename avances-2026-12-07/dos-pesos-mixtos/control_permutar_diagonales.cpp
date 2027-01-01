// Barrido del §7 de PERMUTAR_DIAGONALES. C++17 sin -DNDEBUG.
#ifdef NDEBUG
#error Se requieren las aserciones activas
#endif
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using Lista = vector<int>;

int suma(const Lista &g) { return accumulate(g.begin(),g.end(),0); }
int pares(int x) { return x*(x-1)/2; }
set<Lista> certificados, pedidos;
long long masas=0, tableros=0, examenes=0, ajustes=0, tipos=0, celdas=0;

Lista clave(const Lista &g, int al, int be, int J, int M) {
    Lista t{al,be,J,M};
    t.insert(t.end(),g.begin(),g.end());
    return t;
}

void verificar_tabla() {
    ifstream f("marcas_permutar_diagonales.txt");
    assert(f);
    int al,be,J,M,l;
    while(f>>al) {
        f>>be>>J>>M>>l;
        assert(f && l>=3 && M>=0 && 2*M<=J);
        Lista g(l);
        for(int &v:g) f>>v;
        string cadena;
        f>>cadena;
        assert(f && *max_element(g.begin(),g.end())==g[0]);
        int G=suma(g), restante=G, A=0;
        Lista H;
        for(int v:g) {
            assert(v>0);
            restante-=v;
            H.insert(H.end(),v,restante);
            A+=v*restante;
        }
        assert(A==(int)cadena.size());
        // Propagación inversa de las edades. La cadena se lee desde el final.
        Lista edad(G+1,100), cuenta(5,0);
        int pos=A;
        for(int x=G-1;x>=0;--x) {
            for(int y=H[x]-1;y>=0;--y) {
                char bit=cadena[--pos];
                assert(bit=='0'||bit=='1');
                if(!x && y%3==0 && y/3<min(G/3,M)) assert(bit=='0');
                edad[y]=bit=='1' ? 0 : 1+min(edad[y],edad[y+1]);
                assert(edad[y]<=4);
                ++cuenta[edad[y]];
            }
        }
        int gamma=(A-12*al-8*be-J)/4;
        assert(pos==0 && gamma>=0 && A==12*al+8*be+4*gamma+J);
        Lista q{J-M+2*be+gamma+2*al, M+3*be+2*gamma+4*al,
                gamma+3*al+2*be, be+2*al, al};
        assert(cuenta==q);
        celdas+=A;
        sort(g.rbegin(),g.rend());
        assert(certificados.insert(clave(g,al,be,J,M)).second);
    }
    assert(f.eof());
}

// Paso 3. Para cada reparto de pesos calculamos disponibilidades de pares.
struct Margen {
    int U=0, V=0, W=0, sinU, sinV, sinW, rayosU=0, rayosD=0;
    Margen(const Lista &g,const Lista &d) {
        int b=suma(d),a=suma(g)-2*b;
        for(int i=0;i<(int)g.size();++i) {
            int v=g[i]-2*d[i],w=d[i];
            U+=v*(a-v); V+=v*(b-w); W+=w*(b-w);
            rayosU+=(v>0); rayosD+=(w>0);
        }
        U/=2; W/=2;
        sinU=U; sinV=V; sinW=W;
        for(int i=0;i<(int)g.size();++i) {
            int v=g[i]-2*d[i],w=d[i];
            sinU=min(sinU,U-v*(a-v));
            sinV=min(sinV,V-v*(b-w)-w*(a-v));
            sinW=min(sinW,W-w*(b-w));
        }
    }
};

void repartir(const Lista &g,Lista &d,vector<Margen> &todos) {
    if(g.size()==d.size()) {
        if(suma(g)-2*suma(d)>=2) todos.emplace_back(g,d);
        return;
    }
    for(int w=0;w<=g[d.size()]/2;++w) {
        d.push_back(w); repartir(g,d,todos); d.pop_back();
    }
}

// Tipos (dobles,unitarios) agrupados por masa, de seis a dos.
const int dobles[]={3,2,1,0,2,1,0,2,1,0,1,0,0};
const int unidades[]={0,2,4,6,1,3,5,0,2,4,1,3,2};

bool admisible(const Lista &g,const vector<Margen> &todos,Lista &mult,
              int S,int i,int falta,const Lista &cantidades) {
    if(i==12) {
        mult[12]=S;
        int U=0,V=0,W=0,minU=0,minV=0,minW=0,rU=0,rD=0;
        for(int j=0;j<=12;++j) if(mult[j]) {
            int n=mult[j],v=unidades[j],w=dobles[j];
            if(v+w>(int)g.size()) return false;
            U+=n*pares(v); V+=n*v*w; W+=n*pares(w);
            minU+=n*pares(max(0,v-1));
            minV+=n*max(0,v*w-max(w,v));
            minW+=n*pares(max(0,w-1));
            rU=max(rU,v); rD=max(rD,w);
        }
        for(const Margen &m:todos)
            if(m.U==U && m.V==V && m.W==W &&
               m.sinU>=minU && m.sinV>=minV && m.sinW>=minW &&
               m.rayosU>=rU && m.rayosD>=rD) return true;
        return false;
    }
    int peso=2*dobles[i]+unidades[i];
    bool fin=peso!=2*dobles[i+1]+unidades[i+1];
    for(int n=fin?falta:0;n<=falta;++n) {
        int resto=S-n*(unidades[i]/2);
        if(resto<0) break;
        mult[i]=n;
        int siguiente=fin?cantidades[peso-1]:falta-n;
        if(admisible(g,todos,mult,resto,i+1,siguiente,cantidades)) return true;
    }
    return false;
}

void pedir(const Lista &g,int al,int be,int gamma,int J) {
    ++tipos;
    vector<Margen> todos;
    Lista d;
    repartir(g,d,todos);
    for(int M=0;2*M<=J;++M) {
        Lista mult(13),cuentas{0,0,0,M,gamma,be,al};
        if(!admisible(g,todos,mult,J-2*M,0,al,cuentas)) continue;
        Lista t=clave(g,al,be,J,M);
        assert(certificados.count(t));
        pedidos.insert(t);
    }
}

// Capacidad después de colocar al piezas de altura cuatro.
struct Capacidad {
    int X=0, Z=0, O=0;
    bool sirve(int beta,int x,int o) const {
        return Z>=beta && X>=x && O>=o;
    }
};

struct Tablero {
    Lista a,b;
    int G,s,E=0,Q=0,L=0;
    Tablero(const Lista &g,int k,int A,bool variante):G(suma(g)),s(G-g[0]) {
        Lista P,par,impar;
        for(int v:g) {
            if(v%2) impar.push_back(v);
            else {par.push_back(v); E+=v;}
        }
        auto camino=[&](int v,int w=1) {
            while(v>=w) P.push_back(v--);
        };
        auto pares_completos=[&](){for(int v:par) camino(v);};
        if(G%2==0) {
            if(g[0]%2==0) pares_completos();
            for(int j=0;j<k;j+=2) {
                int v=impar[j],w=impar[j+1];
                if(j==0 && variante) {
                    assert(v==w && w==g[0] && w>=3);
                    camino(v,v-1); camino(w,w-1);
                    v-=2; w-=2;
                }
                camino(v,w+1);
                P.push_back(w); P.push_back(w);
                camino(w-1); camino(w-1);
            }
            if(g[0]%2) pares_completos();
        } else {
            int eta=(k==3 && E>0)+2*(k==5);
            Q=(E/2+eta+1)/2;
            if(g[0]%2) camino(g[0],2);
            pares_completos();
            for(int j=g[0]%2;j<k;++j) camino(impar[j],2);
            P.insert(P.end(),k,1);
        }
        assert((int)P.size()==G && P[0]==g[0]);
        int prev=s, area=0, saltos=0;
        for(int i=0;i<G;++i) {
            int z=G-i-P[i];
            assert(z>=0 && z<=prev);
            area+=z; prev=z;
            if(i%2) {
                int delta=a.back()-z;
                assert(delta<=1);
                b.push_back(z);
                L+=delta+2*(z%2);
                saltos+=delta;
            } else a.push_back(z);
        }
        assert(area==A && saltos==k/2 && !prev);
        if(G%2==0) a.push_back(0);
        b.push_back(0);
    }

    vector<Capacidad> capacidades(bool segunda,int max_al) const {
        int l=(int)b.size()-1;
        Lista c=b,m(l+1,0);
        if(segunda) for(int &v:c) if(v%2) v=max(0,v-3);
        assert(is_sorted(c.rbegin(),c.rend()));
        Capacidad C;
        // Al actualizar m en una pareja solo cambia su sumando.
        auto aportar=[&](int i,int signo) {
            int n=b[i]-m[i],t=n/3;
            int d=b[i+1]-m[i];
            if(a[i+1]>b[i+1] && n%3==0 && d>=0 && d%3==0 && d<3*t) --t;
            C.X+=signo*((t+b[i]%2)/2);
            C.Z+=signo*t;
            C.O+=signo*(t>0 && b[i]%2);
        };
        auto fijar=[&](int i,int z) {
            assert(m[i]<=z && z<=c[i]);
            aportar(i,-1); m[i]=z; aportar(i,1);
        };
        for(int i=0;i<l;++i) aportar(i,1);
        vector<Capacidad> lista;
        lista.reserve(max_al+1);
        lista.push_back(C);
        for(int y=0;y+4<=s;y+=4) {
            for(int i=0;i<l && c[i]>=y+4;++i) {
                if((int)lista.size()>max_al) return lista;
                if(c[i+1]<y+2 && a[i+1]>y) continue;
                fijar(i,y+4);
                if(a[i+1]>y) fijar(i+1,y+2);
                lista.push_back(C);
            }
        }
        return lista;
    }
};

void recorrer(const Lista &g,int k,int A,int D,bool permite,bool variante) {
    ++tableros;
    Tablero t(g,k,A,variante);
    int h=k/2, max_al=min((A-h)/12,D/4);
    auto base=t.capacidades(false,max_al);
    vector<Capacidad> segunda;
    if(t.G%2) segunda=t.capacidades(true,max_al);
    for(int al=0;al<=max_al;++al) {
        ++examenes;
        auto sirve=[&](int beta,int x,int o) {
            return (al<(int)base.size() && base[al].sirve(beta,x,o)) ||
                   (al<(int)segunda.size() && segunda[al].sirve(beta,x,o));
        };
        int tope=min((A-12*al-h)/8,(D-4*al)/2);
        int x_max=min((t.L-h)/4,t.G%2?tope:tope/2);
        if(sirve(tope,x_max,min(t.Q,x_max))) continue;
        ++ajustes;
        int J_min=max(h,(k*(k-1)+9)/10);
        for(int be=0;be<=tope;++be) {
            for(int J=A-12*al-8*be;J>=J_min;J-=4) {
                int B=J+2*be,K=J+4*be;
                if(permite && !variante && B>=t.L+4) continue;
                if(K<t.L || B<t.L-2*t.Q) continue;
                assert((t.L-J)%4==0);
                int x=max(0,(t.L-J)/4);
                if(!sirve(be,x,2*x-be))
                    pedir(g,al,be,(A-12*al-8*be-J)/4,J);
            }
        }
    }
}

void particion(const Lista &e,int s) {
    if(e.size()<2) return;
    int D=s*s, impares=0;
    for(int v:e) {D-=v*v; impares+=v%2;}
    D/=2;
    Lista g{0};
    g.insert(g.end(),e.begin(),e.end());
    for(int r=e[0];r<s*s+s+40;++r) {
        int k=impares+r%2,A=r*s+D,G=r+s;
        if(G>=13 && A>=15*G+6*s+k/2) {
            if(s>15) break;
            continue;
        }
        ++masas;
        g[0]=r;
        bool permite=G%2==0 && r>=3 && r%2 && r==g[1];
        recorrer(g,k,A,D,permite,false);
        if(permite) recorrer(g,k,A,D,true,true);
    }
}

void generar(Lista &e,int resta,int maximo,int s) {
    if(!resta) {
        particion(e,s);
        return;
    }
    for(int i=min(resta,maximo);i>=1;--i) {
        e.push_back(i);
        generar(e,resta-i,i,s);
        e.pop_back();
    }
}

int main() {
    verificar_tabla();
    Lista e;
    cout<<"Acumulados\n";
    cout<<"s masas tableros alfa pasos2 pasos3 certificados\n";
    for(int s=2;s<=42;++s) {
        generar(e,s,s,s);
        cout<<s<<" "<<masas<<" "<<tableros<<" "<<examenes<<" "
            <<ajustes<<" "<<tipos<<" "<<pedidos.size()<<endl;
    }
    assert(pedidos==certificados);
    cout<<"Celdas verificadas en la tabla "<<celdas<<endl;
    cout<<"Sin discrepancias."<<endl;
}
