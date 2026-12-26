// 25 de diciembre de 2026. Codex (OpenAI).
// Candidato asistido por computo. No hay prueba general.
// Ningun humano reviso este programa.
#include <algorithm>
#include <set>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>

using namespace std;
using U=uint64_t;
using W=vector<int>;
int cant(int a){return __builtin_popcount(a);}
int bit(int j){return 1<<j;}
int alto(int a){return 31-__builtin_clz(a);}
int bajo(int a){return __builtin_ctz(a);}
void mostrar(const W &w){
 for(int a:w){
   if(cant(a)==1)cout<<" "<<bajo(a);
   else cout<<" ["<<bajo(a)<<","<<alto(a)<<"]";
 }
 cout<<endl;
}

bool gale[1024][1024];
// El orden de Gale compara las letras de menor a mayor.
void inicializar(){
 for(int p=0;p<1024;p++)for(int q=0;q<1024;q++){
   int a=p,b=q;
   while(a&&b&&bajo(a)<=bajo(b)){a&=a-1;b&=b-1;}
   gale[p][q]=!a&&!b;
 }
}
// Indice de los prefijos de un destino por su tamano.
struct Servicio{
 int a[11];
 Servicio(const W &v){fill(a,a+11,-1);int b=0;a[0]=0;
   for(int x:v){b|=x;a[cant(b)]=b;}}
 bool satisface(int p,int nueva)const{
   int i=cant(p),x=a[i],y=a[i+1];
   return (x>=0&&gale[p][x])||(y>=0&&gale[y][p|nueva]);
 }
};
bool pasoLiteral(const W &d,const W &c,int nueva){
 Servicio s(c);int p=0;
 for(int b:d){p|=b;if(!s.satisface(p,nueva))return false;}
 return true;
}
// Los bits de 448 son 6,7,8. El bit 512 es la letra 9.
bool cerrada(W a){
 if(find(a.begin(),a.end(),512)>find_if(a.begin(),a.end(),[](int b){return b&448;}))
   reverse(a.begin(),a.end());
 bool m=false,grande=false;
 for(int i=0;i<(int)a.size();i++){
   int b=a[i];if(b==512)m=true;
   if(b&448){if(!m)return false;grande=true;}
   if(cant(b)==2&&((!m&&i>0)||(grande&&i+1<(int)a.size())))return false;
 }
 return true;
}

constexpr int LONG=80, CORTO=4;
struct Bits{
 U z[LONG]={};
 void agregar(int i){z[i/64]|=U(1)<<(i%64);}
};
Bits destinos[512];
struct Parte{
 Bits v;
 W bloques;
};
vector<Parte> iz,der;
int hasta, nc;
W paso[512];
// Prefijos y sufijos de D que conservan alguna cerrada orientada.
void partes(vector<Parte>&lista,int p,int fin,W &d,const Bits &v){
 if(p==fin){lista.push_back({v,d});return;}
 for(int b:paso[fin^p]){
   int q=p|b;
   Bits w;
   U ok=0;
   for(int j=0;j<nc;j++)ok|=w.z[j]=v.z[j]&destinos[q].z[j];
   if(!ok)continue;
   for(int j=nc;j<hasta;j++)w.z[j]=v.z[j]&destinos[q].z[j];
   d.push_back(b);partes(lista,q,fin,d,w);d.pop_back();
 }
}
long pares,malas;
map<W,vector<W>> porV;
bool inter(const Bits &x,const Bits &y,int a,int b){
 for(int j=a;j<b;j++)if(x.z[j]&y.z[j])return true;
 return false;
}
// Fijar el corte de tamano cuatro o la pareja que lo suprime.
void combinar(int p,int q){
 if(!inter(destinos[p],destinos[q],0,nc))return;
 W d;
 iz.clear();der.clear();
 partes(iz,0,p,d,destinos[0]);
 partes(der,q,511,d,destinos[q]);
 for(auto &a:iz)for(auto &b:der){
   if(!inter(a.v,b.v,0,nc))continue;
   pares++;
   if(inter(a.v,b.v,nc,hasta))continue;
   malas++;
   W x=a.bloques;if(q!=p)x.push_back(q^p);
   x.insert(x.end(),b.bloques.begin(),b.bloques.end());
   W v=x;sort(v.begin(),v.end());porV[v].push_back(x);
 }
}
// Separamos las cerradas orientadas de todas las abiertas.
void buscar(W c){
 W u=c;
 vector<W> buenas,rojas;
 do{
   if(cerrada(u)){
     if(u.back()&256)rojas.push_back(u);
   }else buenas.push_back(u);
 }while(next_permutation(u.begin(),u.end()));
 nc=(rojas.size()+63)/64;assert(nc<=CORTO);
 hasta=nc+(buenas.size()+63)/64;assert(hasta<=LONG);
 for(auto &v:destinos)v=Bits();
 for(int j=0;j<2;j++){
   int i=j*64*nc;
   for(const W &w:(j?buenas:rojas)){
     Servicio s(w);
     for(int p=0;p<=511;p++)if(s.satisface(p,512))destinos[p].agregar(i);
     i++;
   }
 }
 for(int p=1;p<512;p++)for(int b=1;b<512;b++)if((b&p)==b&&cant(b)<=2&&(cant(b)==1||!binary_search(c.begin(),c.end(),b)))
   paso[p].push_back(b);
 for(int p=0;p<512;p++){
   if(cant(p)==4)combinar(p,p);
   if(cant(p)==3)for(int b:paso[511^p])if(cant(b)==2)combinar(p,p|b);
 }
 for(auto &v:paso)v.clear();
}
vector<W> catalogo;
// Solo la pareja de 8 puede contener 6,7,8.
void construir(int a,int r,W &v){
 if(!a){
   if(!r){W c=v;c.push_back(512);sort(c.begin(),c.end());catalogo.push_back(c);}
   return;
 }
 int i=bajo(a),b=a^bit(i);
 if(i!=8){v.push_back(bit(i));construir(b,r,v);v.pop_back();}
 if(r)for(int j=i+1;j<9;j++)if((b&bit(j))&&(i<6||j==8)&&(j<6||j==8)){
   v.push_back(bit(i)|bit(j));construir(b^bit(j),r-1,v);v.pop_back();
 }
}
constexpr int NM=5670;
U opcion[256][NM];
int total;
long conSalida,verif,fallas;
set<W> bloqueadas,criticas;
long borrados=0;
W especial{2,5,8,16,96,128,256}, caso{1,6,24,32,64,384,512};
// Columnas de las D que llegan a una abierta. Cada fila representa un corte de D prima.
void cubrir(W v){
 total=0;
 do{
   int p=0;U z[LONG];copy(destinos[0].z+nc,destinos[0].z+hasta,z+nc);
   bool ok=true;
   for(int b:v){
     p|=b;U f=0;
     for(int j=nc;j<hasta;j++)f|=(z[j]&=destinos[p].z[j]);
     if(!f){ok=false;break;}
   }
   if(!ok)continue;
   Servicio s(v);
   int h=total/64;
   assert(h<NM);
   U agregar=U(1)<<(total%64);
   if(total%64==0)for(auto &p:opcion)p[h]=0;
   for(int p=0;p<256;p++)if(s.satisface(p,256))opcion[p][h]|=agregar;
   total++;
 }while(next_permutation(v.begin(),v.end()));
 conSalida+=total;
}
int caminos[9],lim[256][37];

bool cubierto(int l){
 for(int j=0;j<(total+63)/64;j++){
   U u=opcion[caminos[0]][j];
   for(int i=1;i<l&&u;i++)u&=opcion[caminos[i]][j];
   if(u)return true;
 }
 return false;
}
void recorrer(int p,int l){
 if(p==255){
   verif++;
   if(!cubierto(l)){
     fallas++;
     // Borrar un solo corte debe permitir salida en cada lista hallada.
     assert(l==8);
     W lista;int a=0;
     for(int i=0;i<8;i++){
       lista.push_back(caminos[i]^a);a=caminos[i];
       if(i==7)break;
       caminos[i]=255;assert(cubierto(l));borrados++;caminos[i]=a;
     }
     bloqueadas.insert(lista);
   }
   return;
 }
 for(int j=0;j<lim[p][0];j++){
   int q=lim[p][j+1];caminos[l]=q;recorrer(q,l+1);
 }
}
void fase(){
 for(auto &e:porV){

   cubrir(e.first);
   for(auto &d:e.second){
     Servicio s(d);
     bool vale[256];
     for(int i=0;i<256;i++)vale[i]=s.satisface(i,256);
     for(int p=0;p<255;p++)if(vale[p]){
       int &n=lim[p][0];n=0;
       for(int b:paso[255^p])if(vale[p|b]){
         // Omitir solo una pareja que se pueda partir conservando el servicio.
         if(cant(b)==2&&(vale[p|bit(bajo(b))]||vale[p|bit(alto(b))]))continue;
         lim[p][++n]=p|b;
       }
     }
     long antes=fallas;
     recorrer(0,0);
     if(fallas>antes){
       assert(e.first==especial);criticas.insert(d);
     }
   }
 }
}

int main(){
 inicializar();
 W v;construir(511,3,v);assert(catalogo.size()==180);
 assert(set<W>(catalogo.begin(),catalogo.end()).size()==180);
 long sumas[6]={};int conProblema=0;
 cout<<"i  candidatas  excepciones  palabras_V  salidas_D  maximas  sin_salida"<<endl;
 for(int i=0;i<180;i++){
   porV.clear();pares=malas=0;
   buscar(catalogo[i]);
   for(int p=1;p<256;p++)for(int b=1;b<256;b++)if((b&p)==b&&cant(b)<=2)paso[p].push_back(b);
   conSalida=verif=fallas=0;
   fase();
   for(auto &w:paso)w.clear();
   cout<<i;int j=0;
   for(long x:{pares,malas,(long)porV.size(),conSalida,verif,fallas}){
     cout<<" "<<x;sumas[j++]+=x;
   }
   cout<<endl;
   if(fallas){assert(catalogo[i]==caso);conProblema++;}
 }
 cout<<"Suma";for(long x:sumas)cout<<" "<<x;cout<<endl;
 cout<<"Palabras con atascos "<<conProblema<<endl;
 cout<<"W10";mostrar(caso);cout<<"W9";mostrar(especial);
 cout<<"D distintas "<<criticas.size()<<" y D primas distintas "<<bloqueadas.size()<<endl;
 cout<<"Borrados con salida "<<borrados<<endl;
 for(const W &a:bloqueadas){cout<<"D prima";mostrar(a);}
 W a{1,2,32,8,64,16,4,128},d{5,128,8,256,16,2,96};
 assert(bloqueadas.count(a)&&criticas.count(d)&&pasoLiteral(a,d,256));
 W c=caso;
 do{
   if(pasoLiteral(d,c,512)&&cerrada(c)){cout<<"Ejemplo de C";mostrar(c);break;}
 }while(next_permutation(c.begin(),c.end()));
 assert(cerrada(c)&&pasoLiteral(d,c,512));
 W via{1,2,4,8,16,32,64,128},medio{5,2,8,16,96,128,256};
 assert(pasoLiteral(via,medio,256)&&pasoLiteral(medio,caso,512)&&!cerrada(caso));
 cout<<"Cadena desde la lista creciente comprobada"<<endl;
}
