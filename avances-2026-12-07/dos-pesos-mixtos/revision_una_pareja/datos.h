// Busqueda de un dato de un esquema, con la definicion de §4 (sin separar rangos y sin topes).
#pragma once
#include "base.h"
// corte de S: 1 letra, 2 pareja, 0 nada. corte de Y: 'P' pareja, '-' nada, 'x' letra, 'X' pareja y letra.
struct Esq{ int K; int cs[4]; char cy[4]; int fi[4]; int ps[4]; }; // signos: +1 (>=0), -1 (<=0), 0 nada
static Esq esquema(int e){
  if(e==1) return {3,{2,1,0},{'P','P','-'},{1,1,0},{1,-1,0}};
  if(e==3) return {4,{1,1,2,0},{'P','-','P','x'},{1,-1,1,0},{-1,1,1,0}};
  if(e==5) return {4,{2,1,1,0},{'X','-','P','-'},{1,-1,1,0},{-1,1,-1,0}};
  if(e==7) return {4,{1,2,1,0},{'P','x','P','-'},{1,-1,1,0},{-1,1,-1,0}};
  return {4,{1,1,1,0},{'P','-','P','-'},{1,-1,1,0},{-1,1,-1,0}}; }
static inline bool sg(int s,u64 a,u64 b){ return s==0||(s>0?ge(a,b):ge(b,a)); } // a-b con signo s
static const u64 PP[2]={UN[1]+UN[3],UN[5]+UN[7]};
struct Busca{ const W&w; Esq E; int j,N; u64 LS[17]; int c[6]; int ord; int H1,H2; // H1,H2: huecos pedidos (0: libres)
  Busca(const W&w_,int e):w(w_),E(esquema(e)),H1(0),H2(0){ N=w.n; LS[0]=0; for(int i=0;i<6;i++)c[i]=0; c[5]=1; for(int i=0;i<N;i++){LS[i+1]=LS[i]+UN[(int)w.s[i]]; if(!esp(w.s[i]))c[w.s[i]/2]++; if(w.par>>i&1)j=i+1;} }
  static int rk(int i){return i<5?2*i:9;}
  // junta k; pos: letras de S ya usadas; ly: cuentas de Y; ny: letras de Y; np: parejas usadas
  bool seg(int k,int pos,u64 ly,int np,int ny){
    int resto=0; for(int i=k;i<E.K;i++)resto+=E.cs[i];
    for(int b=0;pos+b+resto<=N;b++){ if(k==E.K-1&&pos+b+E.cs[k]!=N)continue;
      int q=pos+b; if(E.cs[k]==2&&q!=j-1)continue; if(E.cs[k]==1&&(q==j-1||q==j))continue; if(q==j&&E.cs[k]==0)continue;
      if(E.cy[k]=='P'){int h=ny+b+1; int H=np?H2:H1; if(H&&h!=H)continue;}
      if(E.cy[k]=='X'&&H1&&H1!=ny+b+1&&H1!=ny+b+2)continue;
      if(elige(k,pos,q,ly,np,ny+b,b,0))return true; }
    return false; }
  bool elige(int k,int pos,int q,u64 ly,int np,int ny,int falta,int i){
    if(i==6||falta==0){ if(falta)return false; return junta(k,q,ly,np,ny); }
    int m=std::min(c[i],falta); for(int z=0;z<=m;z++){ c[i]-=z; bool r=elige(k,pos,q,ly+z*UN[rk(i)],np,ny,falta-z,i+1); c[i]+=z; if(r)return true; } return false; }
  bool junta(int k,int q,u64 ly,int np,int ny){
    if(!sg(E.fi[k],LS[q],ly))return false; int q2=q+E.cs[k]; char y=E.cy[k]; u64 l2=ly;
    if(y=='P'||y=='X'){l2+=PP[np^ord];np++;ny+=2;}
    if(y=='x'||y=='X'){ for(int i=0;i<6;i++)if(c[i]){c[i]--; u64 l3=l2+UN[rk(i)]; bool r=sg(E.ps[k],LS[q2],l3)&&sig(k,q2,l3,np,ny+1); c[i]++; if(r)return true;} return false; }
    return sg(E.ps[k],LS[q2],l2)&&sig(k,q2,l2,np,ny); }
  bool sig(int k,int q,u64 ly,int np,int ny){ if(k==E.K-1){ for(int i=0;i<6;i++)if(c[i])return false; return q==N; } return seg(k+1,q,ly,np,ny); }
  bool hay(){ for(ord=0;ord<2;ord++) if(seg(0,0,0,0,0))return true; return false; }
};
static bool dato(const W&w,int e){ Busca b(w,e); return b.hay(); }
