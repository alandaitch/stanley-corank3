// PAREJAS_IMPARES. Incluye la verificación de COEFICIENTES_DE_CORTES con W=9,11. C++17 con aserciones activas.
#ifdef NDEBUG
#error Ejecutar sin -DNDEBUG
#endif
#include <algorithm>
#include <cassert>
#include <iostream>
#include <fstream>
#include <string>
#include <numeric>
#include <vector>
using namespace std;
using Lista=vector<int>;

long long casos=0, pruebas=0;
int triangular(int x) {return x*(x+1)/2;}

// Lista de CFCT, §2. Solo se usan anchos impares.
Lista ordenar(const Lista &c,int W,int delta) {
    Lista P,pares,impares;
    for(int x:c) (x%2?impares:pares).push_back(x);
    int k=impares.size(),r=c[0];
    auto camino=[&](int v,int w) {
        while(v>=w) P.push_back(v--);
    };
    auto caminos_pares=[&](){for(int v:pares) camino(v,1);};
    auto caminos_impares=[&](){for(int v:impares) camino(v,2);};
    auto paquetes=[&](){
        for(int j=0;j<delta/2;++j) {P.push_back(0); P.push_back(-1);}
    };
    if(W%2==0) {
        if(r%2==0) caminos_pares();
        for(int i=0;i+1<k;i+=2) {
            int v=impares[i],w=impares[i+1];
            camino(v,w+1);
            P.push_back(w); P.push_back(w);
            camino(w-1,1); camino(w-1,1);
        }
        if(delta%2) camino(impares.back(),0);
        if(r%2) caminos_pares();
        paquetes();
    } else if(delta%2 && k>0) {
        assert(k>=2);
        if(r%2==0) caminos_pares();
        caminos_impares();
        if(r%2) caminos_pares();
        P.push_back(1); P.push_back(0);
        paquetes();
        P.insert(P.end(),k-1,1);
    } else if(k==0) {
        caminos_pares(); paquetes(); P.push_back(0);
    } else if(!pares.empty()) {
        if(r%2) caminos_impares();
        caminos_pares(); paquetes();
        if(r%2==0) caminos_impares();
        P.insert(P.end(),k,1);
    } else {
        assert(k>=3);
        caminos_impares();
        P.push_back(1); P.push_back(1);
        paquetes();
        P.insert(P.end(),k-2,1);
    }
    return P;
}



int g(int i,int w) {
    int c=max(0,w-6);
    return i/2+2*(w==3 || w==5)+(c%2)*(c-1);
}
void inc() {
    int cuenta=0;
    for(int i=0;i<=7;++i){
        int x=0,y=0;
        for(int j=0;j<=8;++j) if(i+j>=2) {
            int w=i+2*j,c=max(0,w-6);
            int u=9*g(i,w)-triangular(i-1)-2*i*j+6*c;
            int v=29*g(i,w)-5*triangular(i-1)-6*i*j+22*c;
            assert(u>=0 && v>=0);
            if(w==3 || w==5) assert(v>26);
            if(j==8) assert(u>=x && v>=y);
            x=u; y=v; ++cuenta;
        }
    }
    cout<<"Pares para (2) "<<cuenta<<endl;
    ifstream f("racionales_parejas_impares.txt"); assert(f);
    int filas=0,comp=0;
    auto cert=[&](int u,int t,int k,int lim) {
        int a,b,c;
        long long m,A,B,C,D,F,G,H,I,J;
        f>>a>>b>>c>>m>>A>>B>>C>>D>>F>>G>>H>>I>>J;
        assert(f && u==a && t==b && k==c);
        assert(m>0 && F>=0 && H>=0 && I>=0 && J>=0 && (k>0 || J==0));
        int z=u-t;
        for(int a=0;a<=2;++a) for(int i=0;i<=z;++i) {
            int l=i+(a==1),e=l%2;
            if(l>t) continue;
            long long prev=0;
            for(int j=0;j<=8;++j) if(i+j+(a>0)>=2) {
                int w=a+i+2*j,c=max(0,w-6);
                long long v=m*g(l,w)-(a==1)*(A*i+B*j)-C*triangular(i-1)
                    -D*i*j+F*c-(a==2)*(G*i+H*e)-I*j*e+J*(c%2);
                assert(v>=0);
                if(j==8) assert(v>=prev);
                ++comp;
                prev=v;
            }
        }
        long long U=A*t*z+C*triangular(z-1)-F*z-J*(k-(t%2 && t>=7));
        long long V=B*t+D*z-2*F+I;
        assert(V>=2*m && G*z+H*(z%2)>=2*m*(z%2));
        int p=z%2?u-7+z/2:z+z/2;
        assert(U+(V-2*m)*max(0,(9-z)/2)>(p+lim)*m);
        ++filas;
    };
    cert(15,6,5,0);
    for(int t=2;t<=10;++t) cert(15,t,7,t==6?-4:-2);
    for(int t=2;t<=10;++t) cert(15,t,10,t==6?-6:t==5?-4:0);
    for(int t=8;t<=10;++t) cert(15,t,22,-4);
    for(int t=8;t<=15;++t) cert(15,t,0,t==8?-16:t==9?-6:t==10?-12:0);
    for(int t=8;t<=17;++t) cert(17,t,0,-2);
    string s;
    assert(!(f>>s));
    cout<<"Certificados "<<filas<<", comparaciones de (3) "<<comp<<endl;
}
void piezas() {
    auto pieza=[](const vector<string>&p,const Lista&q){
        int a[10][9];
        for(int y=0;y<10;++y) for(int x=0;x<9;++x) a[y][x]=100;
        Lista h(q.size());
        for(int y=8;y>=0;--y) for(int x=7;x>=0;--x) {
            int j=p[y].find('0'+x)==string::npos?1+min(a[y+1][x],a[y][x+1]):0;
            a[y][x]=j;
            assert(j<(int)h.size());
            ++h[j];
            if(x==0) assert(j>0);
            if(y==8 || x==7) assert(j<=1+(x==7 && y==2));
        }
        assert(h==q);
    };
    pieza({"","7","5","136","47","","7","","1357"},{12,24,18,12,6});
    pieza({"","147","25","36","147","","1357","","1357"},{18,36,18});
    cout<<"Piezas 2, celdas 144"<<endl;
}
void breve(const Lista &c,int W,int delta,int A,int h) {
    ++casos;
    int r=c[0],s=W-r;
    Lista P=ordenar(c,W,delta);
    assert((int)P.size()==W && P[0]==r && P.back()<=1);
    Lista a,b;
    int area=0, saltos=0, L=0, prev=s;
    for(int x=0;x<W;++x) {
        int H=W-x-P[x];
        assert(H>=0 && H<=prev);
        prev=H; area+=H;
        (x%2?b:a).push_back(H);
    }
    if(W%2) b.push_back(0);
    int n=a.size();
    for(int i=0;i<n;++i) {
        int d=a[i]-b[i];
        assert(d==0 || d==1);
        saltos+=d;
        L+=d+2*(b[i]%2);
    }
    assert(area==A && saltos==h);
    a.push_back(0); b.push_back(0);

    Lista m(n,0);
    int X=0,Z=0;
    auto aportar=[&](int i,int signo) {
        int libres=b[i]-m[i], j=b[i+1]-m[i], t=libres/3;
        if(a[i+1]>b[i+1] && libres%3==0 && j>=0 &&
           j%3==0 && j<libres) --t;
        assert(t>=0);
        X+=signo*((t+b[i]%2)/2);
        Z+=signo*t;
    };
    auto fijar=[&](int i,int y) {
        assert(i<n && m[i]<=y && y<=b[i]);
        aportar(i,-1); m[i]=y; aportar(i,1);
    };
    for(int i=0;i<n;++i) aportar(i,1);

    int D=triangular(s-1);
    int J=h+(W%2 && W<=24 ? 8 : W%2==0 && W<=18 ? 6 : 0);
    if(A<J) return;
    int tope=min((A-J)/12,D/4);
    int alfa=0;
    auto probar=[&]() {
        int beta=min((A-J-12*alfa)/8,(D-4*alfa)/2);
        int minimo=J;
        if(W%2==0 && W>=20 && W<=24 && beta<8) {
            minimo=h+6;
            if(A<12*alfa+minimo) return;
            beta=min((A-minimo-12*alfa)/8,(D-4*alfa)/2);
        }
        int x=min(max(0,(L-minimo)/4),beta/2);
        assert(Z>=beta && X>=x);
        ++pruebas;
    };
    probar();
    for(int y=0;y+4<=s && alfa<tope;y+=4) {
        for(int i=0;i<n && b[i]>=y+4 && alfa<tope;++i) {
            if(b[i+1]<y+2 && a[i+1]>y) continue;
            fijar(i,y+4);
            if(a[i+1]>y) fijar(i+1,y+2);
            ++alfa;
            probar();
        }
    }
    assert(alfa==tope);
}

// Se fija s y se recorren las particiones no vacías de suma
// a lo sumo s. La diferencia entre s y la suma elegida es delta.
void partes(int s,int delta,int maximo,Lista &c) {
    if(c.size()>=2) {
        int D=triangular(s)+delta/2, impares=0;
        for(int i=1;i<(int)c.size();++i) {
            D-=triangular(c[i]);
            impares+=c[i]%2;
        }
        for(int r=c[1];r+s<=11;++r) {
            int k=impares+r%2,W=r+s,h=k/2;
            if(W%2==0) continue;
            if(W%2 && delta%2) h=k ? k/2-1 : 1;
            int A=r*s+D;
            if(A>=12*W+6*s+13*h) continue;
            c[0]=r;
            breve(c,W,delta,A,h);
        }
    }
    for(int v=min(delta,maximo);v>0;--v) {
        c.push_back(v);
        partes(s,delta-v,v,c);
        c.pop_back();
    }
}


long long cuenta[3],reps[3],faltas=0, cambios=0;

void comprobar(const Lista &c,int W,int delta,int A,int h,int k,int g) {
    ++cuenta[g];
    int s=W-c[0];
    Lista P=ordenar(c,W,delta);
    assert((int)P.size()==W && P[0]==c[0] && P.back()<=1);
    Lista a,b;
    int area=0, saltos=0, N=0, prev=s;
    for(int x=0;x<W;++x) {
        int H=W-x-P[x];
        assert(H>=0 && H<=prev);
        prev=H; area+=H;
        (x%2?b:a).push_back(H);
    }
    if(W%2) b.push_back(0);
    int n=a.size();
    for(int i=0;i<n;++i) {
        int d=a[i]-b[i];
        assert(d==0 || d==1);
        saltos+=d;
        N+=2*(b[i]%2);
    }
    assert(area==A && saltos==h);
    int z=g==2?28:20;
    int bm=g==0?(N-z-2)/2:min((18-g*8)/2,(N-z-8*g+4)/4);
    if(g>0 && N<z+8*g-4) return;
    if(g==0 && N<z+4) return;
    Lista e(n);
    int q=-1;
    if(g) {
        for(int i=0;i+4*g<=n;++i) {
            bool ok=true;
            for(int j=i;j<i+4*g;++j)
                if(b[j]<9 || b[j]%2==0) {ok=false;break;}
            if(ok) {q=i+4*g;fill(e.begin()+i,e.begin()+q,9);break;}
        }
        assert(q>=0 && q+1<n && b[q]>=7 && b[q+1]>=5);
    }
    int U=A-h-72*g;
    Lista cap=b;
    for(int i=0;i<n;++i) cap[i]-=e[i];
    int r=0;
    for(int beta=0;beta<=bm;++beta) {
        if(beta) {
            while(r<n && (e[r] || b[r]%2==0 || b[r]<3)) ++r;
            assert(r<n); cap[r++]-=3;
        }
        if(g==0 && beta==0) continue;
        int T=0;
        for(int i=0;i+1<n;++i)
            if(e[i]==e[i+1])
                T+=min(cap[i],cap[i+1]+2)/4;
        if(g) assert(cap[q]>=4 && cap[q+1]>=2);
        int C=min((U-z-8*beta)/12,(triangular(s-1)-2*beta)/4-(g==2?12:0));
        ++reps[g];
        if(T<C) {
            bool otro=false;
            if(g) for(int l=0;l+4*g+1<n;++l) {
                bool ok=true;
                for(int t=l;t<l+4*g;++t) if(b[t]<9 || b[t]%2==0) ok=false;
                if(!ok || b[l+4*g]<7 || b[l+4*g+1]<5) continue;
                Lista ey(n),cy=b;
                fill(ey.begin()+l,ey.begin()+l+4*g,9);
                for(int t=0;t<n;++t) cy[t]-=ey[t];
                for(int t=0,r=0;t<beta;++t) {
                    while(r<n&&(ey[r] || b[r]%2==0 || b[r]<3)) ++r;
                    assert(r<n);cy[r++]-=3;
                }
                int ty=0;
                for(int t=0;t+1<n;++t) if(ey[t]==ey[t+1]) ty+=min(cy[t],cy[t+1]+2)/4;
                if(ty>=C) {otro=true;break;}
            }
            if(otro) {++cambios; continue;}
            assert(false);
        }
    }
}
void recorrer(int s,int delta,int maximo,Lista &c,int impares,int d) {
    if(c.size()>=2 && impares>=6) {
        int D=d+delta/2;
        for(int r=c[1]+((c[1]+s+1)%2);r+s<=99;r+=2) {
            int k=impares+r%2,W=r+s,h=k/2-(delta%2);
            if(k<7 || W<25) continue;
            int A=r*s+D;
            c[0]=r;
            for(int g=0;g<=2;++g) {
                if(g && k<(g==1?9:23)) continue;
                if(W<(g==2?41:25)) continue;
                int z=g==2?28:20;
                if(A-h-72*g>=10*W+(g?18:6)*s+12-2*z) continue;
                comprobar(c,W,delta,A,h,k,g);
            }
        }
    }
    for(int v=min(delta,maximo);v>0;--v) {
        c.push_back(v);
        recorrer(s,delta-v,v,c,impares+v%2,d-triangular(v));
        c.pop_back();
    }
}

int main() {
    inc();
    piezas();
    for(int s=8;s<=10;++s) {
        Lista c{0};
        partes(s,s,s-4,c);
    }
    cout<<"CFCT, W=9,11 listas "<<casos<<", valores de alfa "<<pruebas<<endl;
    cout<<"Acumulados"<<endl;
    cout<<"s listas_g0 listas_g1 listas_g2 betas_g0 betas_g1 betas_g2 cambios"<<endl;
    for(int s=8;s<=61;++s) {
        Lista c{0};
        recorrer(s,s,s-4,c,0,triangular(s));
        cout<<s<<' '<<cuenta[0]<<' '<<cuenta[1]<<' '<<cuenta[2]<<' '
            <<reps[0]<<' '<<reps[1]<<' '<<reps[2]<<' '<<cambios<<endl;
    }
    cout<<"Sin discrepancias."<<endl;
}
