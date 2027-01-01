// palabras.h - Palabras de clases. Papeles: 0..4 clase de una letra de mas; 5 a; 6 b; 7 e; 8 f.
// Una palabra es una lista de bloques. Un bloque suelto es el papel x; una pareja es 100+10*x+y con x<=y.
#ifndef PALABRAS_H
#define PALABRAS_H
#include "decide.h"
#include <string>
typedef std::vector<int> Word;
static const char* NOM = "01234abef";
static std::string texto(const Word& w) { std::string s; for (int t : w) { if (!s.empty()) s+=' '; if (t<100) s+=NOM[t]; else { s+='['; s+=NOM[(t-100)/10]; s+=' '; s+=NOM[(t-100)%10]; s+=']'; } } return s; }
static Word lee(const std::string& s) { Word w; auto pap=[&](char c){ return (int)(strchr(NOM,c)-NOM); };
  for (size_t i=0;i<s.size();i++) { if (s[i]==' ') continue; if (s[i]=='[') { int x=pap(s[i+1]), y=pap(s[i+3]); if (x>y) std::swap(x,y); w.push_back(100+10*x+y); i+=4; } else w.push_back(pap(s[i])); } return w; }
#endif
