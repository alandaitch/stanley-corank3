// 25 de diciembre de 2026. Codex (OpenAI).
// No hay prueba general. Ningun humano reviso este programa.
// Compara los criterios a mano con las busquedas publicadas.
#define main principal_del_24
#include "control_caso_a.cpp"
#undef main
#include <iostream>

using Lista=vector<int>;
int mayor(u32 b){return 31-__builtin_clz(b);}
int menor(u32 b){return __builtin_ctz(b);}
u32 letra(int j){return 1u<<j;}
void exigir(bool v){if(!v){cerr<<"Fallo"<<endl;exit(1);}}
int maximo(const Lista&v){return v.empty()?-1:*max_element(v.begin(),v.end());}

bool ultimo(Lista L, Lista R, int t, int s){
 if(find(L.begin(),L.end(),t)!=L.end()){
   swap(L,R); reverse(R.begin(),R.end());
 }
 return maximo(L)>=s||(maximo(L)>=t&&
         any_of(find(R.begin(),R.end(),t)+1,R.end(),[s](int x){return x>=s;}));
}

long casos[3];
void formulas(Lista L, Lista R,int m,const Pal&V,int t,int s,int h){
 auto es=[&](int i){return i==t||i==s||i==h;};
 auto par=[&](int i){return letra(i)|letra(V.m[i]);};
 int k=count_if(L.begin(),L.end(),es);
 if(k>=2){swap(L,R);reverse(L.begin(),L.end());reverse(R.begin(),R.end());k=3-k;}
 Lista der;for(auto i:R)if(es(i))der.push_back(i);
 u32 M=letra(m)|letra(m+1);
 Disp B,E;
 if(k==1){
   casos[0]++;
   int a=*find_if(L.begin(),L.end(),es),b=der[0],d=der[1];
   B={letra(a),M,letra(b),letra(d)};E={par(a),par(b),par(d)};
 }else{
   int z=maximo(L),a=der[0],b=der[1],d=der[2];
   exigir(z>=0);
   if(z>=min(a,b)){
     casos[1]++;
     B={letra(z),M,letra(a),letra(b),letra(d)};
     E={par(min(a,b)),par(max(a,b)),letra(z),par(d)};
   }else{
     casos[2]++;
     auto it=find_if(find(R.begin(),R.end(),t)+1,R.end(),[s](int v){return v>=s;});
     exigir(it!=R.end()&&d==t);
     int j=*it;
     B={letra(z),M,letra(a),letra(b),letra(t),letra(j)};
     E={par(t),par(h),letra(z),letra(j),par(s)};
   }
 }
 exigir(paso(B,E,letra(m+2)));
}

void partir(const Disp&C,int i,int j,Lista&v){
 for(;i<j;i++){
   v.push_back(menor(C[i]));
   if(menor(C[i])!=mayor(C[i]))v.push_back(mayor(C[i]));
 }
}

bool dos(Disp C,int m,int t,int s){
 for(int lado=0;lado<2;lado++,reverse(C.begin(),C.end())){
   int p=find(C.begin(),C.end(),letra(m))-C.begin();
   int k=C.size();
   for(int j=p;j<k;j++){
     if(j>p&&(menor(C[j])==mayor(C[j])||j==k-1))continue;
     Lista L,R;
     if(j==p){
       partir(C,0,p,L);partir(C,p+1,k,R);
       if(min(maximo(L),maximo(R))<t)continue;
       sort(L.rbegin(),L.rend());
     }else{
       L.push_back(menor(C[j]));partir(C,0,p,L);
       L.push_back(mayor(C[j]));partir(C,p+1,j,L);
       if(maximo(L)<t)continue;
       partir(C,j+1,k,R);
       if(maximo(R)<s){
         auto v=find_if(L.begin(),L.end(),[s](int x){return x>=s;});
         exigir(v!=L.end());swap(*v,R[0]);
       }
     }
     sort(R.begin(),R.end());
     Disp B;
     for(auto i:L)B.push_back(letra(i));
     B.push_back(letra(m)|letra(m+1));
     for(auto i:R)B.push_back(letra(i));
     exigir(paso(C,B,letra(m+1))&&ultimo(L,R,t,s));
     return true;
   }
 }
 return false;
}

int main(){
 initCnt(10);
 for(int m=3;m<=7;m++){
   long nb=0,vivas=0,nc=0,ab=0;
   for(int w=0;w<m;w++)for(int x=0;x<m;x++)for(int y=0;y<m;y++){
     if(x==w||y==w||x==y)continue;
     int t=min({w,x,y}),h=max({w,x,y}),s=w+x+y-t-h;
     Pal U,V;palabras({m,w,x,y},m+3,U,V);
     auto B=bloques(U),E=bloques(V);
     do{
       Lista L,R;int i=find(B.begin(),B.end(),letra(m)|letra(m+1))-B.begin();
       partir(B,0,i,L);partir(B,i+1,B.size(),R);
       bool v=ultimo(L,R,t,s);
       exigir(v==PS.hay(B,E,m+2));
       nb++;vivas+=v;
       if(v)formulas(L,R,m,V,t,s,h);
     }while(next_permutation(B.begin(),B.end()));
     if(m>6)continue;
     Pal W;
     for(int r=0;r<=m/2;r++)emparejar(m,r,0,W,[&](Pal&A){
       Pal P=A;P.n=m+1;
       auto C=bloques(P);
       do{
         bool a=dos(C,m,t,s);
         exigir(a==abierta(C,U,V));
         nc++;ab+=a;
       }while(next_permutation(C.begin(),C.end()));
     });
   }
   cout<<"c="<<m+3<<" B="<<nb<<" vivas="<<vivas;
   if(nc)cout<<" C="<<nc<<" abiertas="<<ab;
   cout<<endl;
 }
 cout<<"Formulas "<<casos[0]<<" "<<casos[1]<<" "<<casos[2]<<endl;
 cout<<"Errores del motor "<<malverif<<endl;
 exigir(!malverif);
}
