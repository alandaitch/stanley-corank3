// C++17. Compilar sin -DNDEBUG. Los perfiles no presuponen realizabilidad.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using V = vector<int>;
using Dos = array<V,2>;
int n;
long long totales[3];

int C(int a) { return a*(a-1)/2; }

V demandas(const V& lista) {
    V d;
    for (int l:lista) {
        if (int(d.size())<l-2) d.resize(l-2);
        for (int i=0;i<l-2;++i) d[i]+=l-2-i;
    }
    return d;
}

int probar(const Dos& listas,int primero) {
    Dos inicial={demandas(listas[0]),demandas(listas[1])}, d=inicial;
    array<vector<V>,2> cadenas;
    V libres(n-1);
    iota(libres.begin(),libres.end(),1);
    int compartido=-1;
    for (int r=0;!d[0].empty() || !d[1].empty();++r) {
        if (d[0].size()==1 && d[1].size()==1 && libres.size()<4) {
            int h=d[0][0]+d[1][0]+1;
            if (libres.size()>=2 && libres[libres.size()-2]>=h) {
                for (int e=0;e<2;++e)
                    if (listas[e].size()>=cadenas[e].size()+2) compartido=e;
                if (compartido>=0) {
                    for (int e=0;e<2;++e) cadenas[e].push_back(d[e]);
                    break;
                }
            }
        }
        auto prioridad=[&](int e) {
            return make_pair(d[e].size(),accumulate(d[e].begin(),d[e].end(),0));
        };
        int e=r<2 ? primero^r : int(prioridad(0)<prioridad(1));
        V& t=d[e];
        int p=t.size();
        if (int(libres.size())<=p) return 0;
        int u=libres[libres.size()-p-1]+p-1;
        int q=0;
        V pagos=t;
        while (q<p && t[q]>=u-q) {
            pagos[q]=u-q;
            t[q]-=pagos[q];
            ++q;
        }
        cadenas[e].push_back(pagos);
        if (q>0) libres.resize(libres.size()-q-1);
        for (int i=p-1;i>=q;--i)
            for (int j=0;j<=int(i==0);++j) {
                auto k=lower_bound(libres.begin(),libres.end(),t[i]);
                if (k==libres.end()) return 0;
                libres.erase(k);
            }
        t.resize(q);
        while (!t.empty() && t.back()==0) t.pop_back();
    }

    // Verificador independiente de la asignación de capacidades del algoritmo.
    V pedidos;
    int h=1;
    for (int e=0;e<2;++e) {
        assert(cadenas[e].size()+int(compartido==e)<=listas[e].size());
        V sumas(inicial[e].size());
        for (int k=0;k<int(cadenas[e].size());++k) {
            const V& fila=cadenas[e][k];
            assert(!fila.empty() && fila.size()<=sumas.size());
            for (int i=0;i<int(fila.size());++i) {
                assert(fila[i]>0 && (i==0 || fila[i]<fila[i-1]));
                sumas[i]+=fila[i];
            }
            if (compartido>=0 && k+1==int(cadenas[e].size())) {
                assert(fila.size()==1);
                h+=fila[0];
            } else {
                pedidos.push_back(fila[0]);
                pedidos.insert(pedidos.end(),fila.begin(),fila.end());
            }
        }
        assert(sumas==inicial[e]);
    }
    if (compartido>=0) {
        assert(!pedidos.empty());
        pedidos.insert(pedidos.end(),2,h);
    }
    sort(pedidos.rbegin(),pedidos.rend());
    for (int j=0;j<int(pedidos.size());++j) assert(pedidos[j]<=n-1-j);
    return compartido<0 ? 1 : 2;
}

void repartir(const V& l,int i,Dos& a) {
    if (i==int(l.size())) {
        if (a[0].empty() || a[1].empty() || a[0][0]<a[1][0]) return;
        int tipo=probar(a,0);
        if (!tipo && a[0][0]==a[1][0]) {
            tipo=probar(a,1);
            if (tipo) ++totales[0];
        }
        if (!tipo) {
            cerr<<n<<" falla";
            for (auto v:a) { cerr<<" |";for (int j:v) cerr<<" "<<j; }
            cerr<<endl;
            exit(1);
        }
        ++totales[tipo];
        return;
    }
    int j=i;
    while (j<int(l.size()) && l[j]==l[i]) ++j;
    for (int k=i;k<=j;++k) {
        a[0].insert(a[0].end(),k-i,l[i]);
        a[1].insert(a[1].end(),j-k,l[i]);
        repartir(l,j,a);
        a[0].resize(a[0].size()-(k-i));
        a[1].resize(a[1].size()-(j-k));
    }
}

void visitar(int resto,V& l,int tope) {
    if (l.size()>=2) {
        int K=l[0],M=l[1], b=int(l.size())+resto;
        if (b>=n && b>=(K-1)*(M-1)+2) {
            int fuera=0;
            for (int i=1;i<int(l.size());++i) fuera+=C(l[i]-1);
            if (fuera<=C(n-K)) {
                Dos a;
                repartir(l,0,a);
            }
        }
    }
    for (int i=3;i<=tope && C(i)<=resto;++i) {
        l.push_back(i);
        visitar(resto-C(i),l,min(i,n+1-l[0]));
        l.pop_back();
    }
}

int main() {
#ifdef NDEBUG
#error Se requieren aserciones
#endif
    int fin=18;
    long long total=0;
    cout<<"n ordinarias compartidas segundo_orden"<<endl;
    for (n=5;n<=fin;++n) {
        V l;
        fill(totales,totales+3,0);
        visitar(C(n),l,n-1);
        total+=totales[1]+totales[2];
        cout<<n<<" "<<totales[1]<<" "<<totales[2]<<" "<<totales[0]<<endl;
    }
    cout<<"total "<<total<<endl;
}
