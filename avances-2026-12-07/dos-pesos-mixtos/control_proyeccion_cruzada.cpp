// Proyeccion cruzada. 25 de diciembre de 2026. Codex (OpenAI).
// Ningun humano reviso este programa. No hay prueba general.
// Compilar con C++17. Usamos el motor publicado del caso A.
#define main principal_del_24
#include "control_caso_a.cpp"
#undef main
#include <iostream>
#include <unordered_set>

u32 bit(int z){return 1u<<z;}
int pop(u32 b){return __builtin_popcount(b);}
int bot(u32 b){return __builtin_ctz(b);}
int top(u32 b){return 31-__builtin_clz(b);}
u32 marcas(Q q){return bit(q.p)|bit(q.w)|bit(q.x)|bit(q.y);}
void exigir(bool v){if(!v){cerr<<"Fallo de control"<<endl;exit(1);}}

// El sello comienza por 1. Luego van cuatro digitos y dos por bloque.
// Cada digito pertenece a 0..7. Se conservan las dos parejas.
unordered_set<u64> cerradas;
u64 clave(const Disp& u,Q q,u32 f){
 auto g=[f](int i){return pop(f&(bit(i)-1));};
 u64 z=1;
 for(int i:{q.p,q.w,q.x,q.y})z=z*8+g(i);
 for(u32 b:u)if(b&f){z=z*8+g(bot(b));z=z*8+g(top(b));}
 return z;
}

// Insertar una generica de rango k. Mantener el orden de las demas.
void ampliar(Disp u,Q q,int n,int k,int e,int f){
 auto t=[k](int i){return i+(i>=k);};
 Pal U,V; palabras({t(q.p),t(q.w),t(q.x),t(q.y)},n+3,U,V);
 for(auto &b:u)b=sube(b,k);
 if(k==n){
   for(int i=0;i<=(int)u.size();i++){
     auto v=u; v.insert(v.begin()+i,bit(k));
     exigir(abierta(v,U,V));
   }
 }else{
   u32 H=bit(t(e))|bit(t(f));
   if(u.front()==H)u.insert(u.begin(),bit(k));
   else {exigir(u.back()==H);u.push_back(bit(k));}
   exigir(abierta(u,U,V));
 }
}

void tabla(){
 for(int n=6;n<=8;n++){
  long total=0,h=0,ext=0,conH=0;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)
  for(int e=b+1;e<n;e++)for(int f=e+1;f<n;f++){
   Pal W;W.n=n;W.par(a,b);W.par(e,f);
   auto u=bloques(W);
   for(auto q:cuadruplas(W,n+2)){
    if(6+(W.m[q.w]<0)+(W.m[q.y]<0)!=n)continue;
    Pal U,V;palabras(q,n+2,U,V);
    do{
     total++;
     if(abierta(u,U,V))continue;
     h++;exigir(cerradas.insert(clave(u,q,bit(n)-1)).second);
     exigir(max(q.p,q.w)==n-1 && min({q.p,q.w,q.x,q.y})>b);
     ampliar(u,q,n,n,e,f);
     ext+=u.size()+1;
     if(q.w<q.p)continue;
     if(q.w!=f){exigir(f<min(q.x,q.y));continue;}
     exigir(e<min(q.x,q.y));
     exigir(u.front()==(bit(e)|bit(f))||u.back()==(bit(e)|bit(f)));
     for(int k=0;k<n;k++)ampliar(u,q,n,k,e,f);
     conH++;
    }while(next_permutation(u.begin(),u.end()));
   }
  }
  cout<<"tamano="<<n<<" casos="<<total<<" cerradas="<<h
      <<" maxima_agregada="<<ext<<" w_en_H="<<conH<<" fuera_de_H="<<n*conH<<endl;
 }
 exigir(malverif==0);
}

// Una pareja partible permite reducir, cualquiera sea la ventana.
// Las sueltas borrables deben estar en q, salvo las cuatro letras de las parejas.
constexpr u32 partir=1u<<20;
u32 reducciones(const Disp&D, const Disp&V, int m, u32 F){
 u32 r=0;
 for(int i=0;i<(int)D.size();i++){
    u32 t=D[i];
    if(pop(t)==2){
        Disp v=D;v[i]=bit(bot(t));v.insert(v.begin()+i+1,bit(top(t)));
        if(PS.hay(v,V,m))return partir;
        swap(v[i],v[i+1]); if(PS.hay(v,V,m))return partir;
    }else if(!(t&F)){
        Disp v,w;
        for(auto j:D)if(j!=t)v.push_back(baja(j,bot(t)));
        for(auto j:V)if(j!=t)w.push_back(baja(j,bot(t)));
        if(PS.hay(v,w,m-1))r|=t;
    }
 }
 return r;
}

struct Nucleo{Disp D; int a,b,e,f;};
vector<Nucleo> nucleos[9];
void minimos(int r){
 for(int a=0;a<r;a++)for(int b=a+1;b<r;b++)
 for(int e=b+1;e<r;e++)for(int f=e+1;f<r;f++){
  Pal W;W.n=r+1;W.par(a,b);W.par(e,f);
  auto V=bloques(W);u32 F=bit(a)|bit(b)|bit(e)|bit(f);
  Pal P;
  for(int t=0;t<=r/2;t++)emparejar(r,t,0,P,[&](Pal&O){
   if(O.m[a]==b||O.m[e]==f)return;
   auto D=bloques(O);
   do{
     int i=0;while(!(D[i]&(bit(a)|bit(b))))++i;if(!(D[i]&bit(a)))continue;
     if(!enExcepcion(D,W))continue;
     if(PS.hay(D,V,r) && !reducciones(D,V,r,F))nucleos[r].push_back({D,a,b,e,f});
   }while(next_permutation(D.begin(),D.end()));
  });
 }
 cout<<"letras="<<r<<" minimos="<<nucleos[r].size()<<endl;
}

// Probar una proyeccion que conserva una suelta mas.
bool adicional(const Disp&C,Q q,u32 G,int m){
 for(int j=0;j<m;j++)if(!(G&bit(j))){
   u32 H=G|bit(j);
   auto t=[H](int i){return pop(H&(bit(i)-1));};
   Disp v;
   for(auto b:C)if(b&H)v.push_back(bit(t(bot(b)))|bit(t(top(b))));
   Pal U,V;palabras({t(q.p),t(q.w),t(q.x),t(q.y)},pop(H)+2,U,V);
   if(abierta(v,U,V))return true;
 }
 return false;
}

struct Cuenta{long origen=0,vent=0,base=0,mas=0,completa=0;};
void examinar(int m, int r, const Nucleo& L, Cuenta& st){
 // h marca los rangos agregados. Todos superan a b.
 for(u32 h=0;h<bit(m);h++)if(pop(h)==m-r && !(h&(bit(L.b+1)-1))){
   int id[16],l=0;Disp Y;
   for(int i=0;i<m;i++)if(h&bit(i))Y.push_back(bit(i));else id[l++]=i;
   int a=id[L.a],b=id[L.b],e=id[L.e],f=id[L.f];
   Pal W;W.n=m+1;W.par(a,b);W.par(e,f);
   auto V=bloques(W);
   Disp U;
   for(auto t:L.D)U.push_back(bit(id[bot(t)])|bit(id[top(t)]));
   u32 F=bit(a)|bit(b)|bit(e)|bit(f);
   vector<Q> filt;
   for(auto q:cuadruplas(W,m+3)){
    int p=q.p,w=q.w,x=q.x,y=q.y;
    if(max(p,w)!=m||min({p,w,x,y})<=b)continue;
    if(h&~marcas(q))continue;
    if(w>p && f>=min(x,y))continue;
    bool ok=true;
    for(auto t:U)if(pop(t)==2&&(t&bit(min(p,w))))ok=false;
    if(ok)filt.push_back(q);
   }
   if(filt.empty())continue;
   int len=U.size()+Y.size();
   // Todos los lugares y todos los ordenes de las letras agregadas.
   for(u32 mask=0;mask<bit(len);mask++)if(pop(mask)==m-r){
     do{
       Disp D;int i=0,j=0;
       for(int k=0;k<len;k++)D.push_back(mask&bit(k)?Y[j++]:U[i++]);
       if(!enExcepcion(D,W))continue;
       st.origen++;
       u32 obligadas=reducciones(D,V,m,F|h);
       vector<Q> v;
       for(auto q:filt)if(!(obligadas&~marcas(q)))v.push_back(q);
       st.vent+=v.size();
       if(v.empty())continue;
       Cont T;T.pon(D,m+3);T.bl=V;
       T.recorre([&](){
         for(int i=(int)v.size()-1;i>=0;i--){
           auto q=v[i]; u32 G=F|marcas(q);
           if(!cerradas.count(clave(T.C,q,G))){
             exigir(paso(D,T.C,bit(m)));
             st.base++;v[i]=v.back();v.pop_back();
           }
         }
         return v.empty();
       });
       for(auto q:v){
         u32 G=F|marcas(q);
         bool ok=T.recorre([&](){
           if(!adicional(T.C,q,G,m))return false;
           exigir(paso(D,T.C,bit(m)));return true;
         });
         if(ok){st.mas++;continue;}
         Pal U1,V1;palabras(q,m+3,U1,V1);
         bool fin=T.recorre([&](){
           if(!abierta(T.C,U1,V1))return false;
           exigir(paso(D,T.C,bit(m)));return true;
         });
         if(!fin)cerr<<"Sin cadena "<<m<<" "<<W.s()<<" "<<ds(D)<<" "<<q.p<<","<<q.w<<","<<q.x<<","<<q.y<<endl;
         exigir(fin);st.completa++;
       }
     }while(next_permutation(Y.begin(),Y.end()));
   }
 }
}
int main(){
 initCnt(15);tabla();
 for(int r=7;r<=8;r++)minimos(r);
 for(int m=10;m<=11;m++){
   Cuenta s;
   for(int r=m-3;r<=8;r++)for(auto &L:nucleos[r])examinar(m,r,L,s);
   exigir(s.vent==s.base+s.mas+s.completa);
   cout<<"c="<<m+3<<" origenes="<<s.origen<<" ventanas="<<s.vent
       <<" base="<<s.base<<" adicional="<<s.mas<<" completa="<<s.completa<<endl;
 }
 cout<<"cadenas_del_motor="<<verificadas<<" errores="<<malverif<<endl;
 exigir(malverif==0);
}
